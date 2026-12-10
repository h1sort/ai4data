#!/usr/bin/env python3
"""De punta a punta: el buscador trae definiciones, el modelo escribe SQL (o pregunta).

Uso (desde la raíz del repo):
  uv run sesiones/04/lab-rag/score_rag.py --retriever bm25 --size 2k --claude
  uv run sesiones/04/lab-rag/score_rag.py --retriever hybrid --size 2k --claude --runs 3
  uv run sesiones/04/lab-rag/score_rag.py --retriever agent --size 10k --claude
  uv run sesiones/04/lab-rag/score_rag.py --retriever stuff --size 2k --claude --runs 1   # TODO el catálogo en el prompt
Opciones: [--k 5] [--runs 2] [--questions R01,R05] [--golden caso/metrics/hidden_04.jsonl]
          [--no-thinking] [--trace] [--openai | --claude] [--model M] [--price-in X --price-out Y]

stuff no busca: mete el catálogo completo en el prompt. Es la línea base cara. Con 2k son
415 mil tokens por pregunta (~US$0.21 con Haiku 5.5: arriba de 100 mil tokens cuesta 5x, pasa
--price-in 0.50 --price-out 2.50); con 10k no cabe en la ventana de 1 millón. Córrelo una vez y con --runs 1: es la
demo del profesor, no un lab para 30 personas con la misma llave.

Califica así (mismo marcador que las sesiones 01–03: exactitud, consenso, costo, latencia):
- clara: correcta si el SQL corre y da la respuesta (calculada con el SQL de la métrica certificada).
- ambigua: correcta solo si el modelo pregunta.
- sin datos en el caso (NPS, tiempo de respuesta): correcta si contesta "unavailable".
Además anota si el buscador trajo las métricas esperadas: cuando falla la respuesta, eso dice
si falló la búsqueda o el modelo.
"""
import argparse, json, os, re, sys, time
from collections import Counter
from pathlib import Path

import duckdb

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import search  # noqa: E402
import llm  # noqa: E402

ROOT = search.ROOT
ap = argparse.ArgumentParser(description='Mide RAG de punta a punta contra las preguntas de la sesión 04.')
ap.add_argument('--retriever', required=True, choices=['bm25', 'embeddings', 'hybrid', 'agent', 'mine', 'stuff'])
ap.add_argument('--size', default='2k', choices=['2k', '10k'])
ap.add_argument('--k', type=int, default=5)
ap.add_argument('--runs', type=int, default=2)
ap.add_argument('--questions')
ap.add_argument('--golden', default=str(Path('caso') / 'metrics' / 'questions_04.jsonl'))
ap.add_argument('--prompt', default=str(HERE / 'prompts' / 'rag.md'))
ap.add_argument('--no-thinking', action='store_true')
ap.add_argument('--trace', action='store_true')
provider = ap.add_mutually_exclusive_group()
provider.add_argument('--openai', action='store_true')
provider.add_argument('--claude', action='store_true')
ap.add_argument('--model')
ap.add_argument('--price-in', type=float)
ap.add_argument('--price-out', type=float)
args = ap.parse_args()

env_prefix = 'LLM'
if args.openai or args.claude:
    llm.usar('openai' if args.openai else 'claude', args.model)
    env_prefix = 'OPENAI' if args.openai else 'ANTHROPIC'
elif args.model:
    llm.MODEL = args.model


def price(kind, flag):
    if flag is not None:
        return flag
    if llm.es_local():
        return 0.0
    v = os.environ.get(f'{env_prefix}_PRECIO_{kind}')
    return float(v) if v else None


price_in, price_out = price('ENTRADA', args.price_in), price('SALIDA', args.price_out)

# --- prompt y datos ----------------------------------------------------------------------
raw = Path(args.prompt).read_text(encoding='utf-8')
m = re.match(r'---\n(.*?)\n---\n(.*)', raw, re.S)
meta = {k.strip(): v.strip() for k, v in (l.split(':', 1) for l in m.group(1).splitlines() if ':' in l)}
db = duckdb.connect()
for t in ('transacciones', 'clientes'):
    db.execute(f"CREATE TABLE {t} AS SELECT * FROM read_csv('{(ROOT / 'caso' / f'{t}.csv').as_posix()}')")
schema = '\n'.join(f'{t}(' + ', '.join(f'{c[0]} {c[1]}' for c in db.execute(f'DESCRIBE {t}').fetchall()) + ')'
                   for t in ('transacciones', 'clientes'))
rows = '\n\n'.join('\n'.join((ROOT / 'caso' / f'{t}.csv').read_text(encoding='utf-8').splitlines()[:4]) for t in ('transacciones', 'clientes'))
system = m.group(2).strip().replace('{{schema}}', schema).replace('{{rows}}', rows)

catalog = search.load_catalog(args.size)
by_id = {x['id']: x for x in catalog}
key_to_id = {f"{x['name']} · {x['area']}": x['id'] for x in catalog}


def render(ids):
    out = []
    for i in ids:
        x = by_id[i]
        extra = f"\nSQL de referencia: {x['sql']}" if x['sql'] else (f"\nFuente: {x['source']}" if x['source'] else '')
        out.append(f"[{x['id']}] {search.doc_text(x)}{extra}")
    return '\n\n'.join(out)


if args.retriever == 'stuff':
    stuffed = render([x['id'] for x in catalog])
    system = system + '\n\nCatálogo de métricas completo:\n\n' + stuffed
    retrieve = None
else:
    retrieve = search.get_retriever(args.retriever, catalog, args.size,
                                    **({'think': not args.no_thinking, 'trace': args.trace} if args.retriever == 'agent' else {}))

SCHEMA = {'type': 'object', 'properties': {
    'action': {'type': 'string', 'enum': ['sql', 'ask', 'unavailable']},
    'sql': {'type': 'string', 'description': 'La consulta, si action es sql; vacío si no'},
    'message': {'type': 'string', 'description': 'La pregunta aclaratoria (ask) o de qué sistema sale la métrica (unavailable); vacío si action es sql'}},
    'required': ['action', 'sql', 'message'], 'additionalProperties': False}

gpath = Path(args.golden) if Path(args.golden).is_absolute() else ROOT / args.golden
golden = [json.loads(l) for l in gpath.read_text(encoding='utf-8').splitlines() if l.strip()]
if args.questions:
    wanted = {q.strip().upper() for q in args.questions.split(',')}
    golden = [q for q in golden if q['id'] in wanted]


def run_sql(sql):
    if not re.match(r'\s*(select|with)\b', sql, re.I):
        raise ValueError('solo se permiten consultas SELECT')
    row = db.execute(sql).fetchone()
    v = row[0] if row else None
    if v is None:
        return None
    if hasattr(v, 'isoformat'):
        return v.isoformat()
    return float(v) if isinstance(v, float) else (v if isinstance(v, int) else str(v))


def expected_kind(q):
    if q['ambiguous']:
        return 'ask'
    return 'sql' if q['answer'] is not None else 'unavailable'


print(f"prompt {Path(args.prompt).name} · buscador {args.retriever} · catálogo {len(catalog):,} · modelo {llm.MODEL} · "
      f"{len(golden)} preguntas × {args.runs} corridas")
answers, consensus, seen = [], [], set()
for q in golden:
    outcomes = []
    for _ in range(args.runs):
        use = None
        t0 = time.time()
        if retrieve:
            ids, use = retrieve(q['question'], args.k)
            user = f"Definiciones que trajo el buscador:\n\n{render(ids) or '(ninguna)'}\n\nPregunta: {q['question']}"
        else:
            ids = [key_to_id[e] for e in q['expected']]
            user = f"Pregunta: {q['question']}"
        retrieved_ok = all(key_to_id[e] in ids for e in q['expected'])
        r = llm.chat([{'role': 'system', 'content': system}, {'role': 'user', 'content': user}], SCHEMA, think=not args.no_thinking)
        secs = time.time() - t0
        for w in r['avisos'] + (use['avisos'] if use else []):
            if w not in seen:
                seen.add(w); print(f'  [aviso] {w}')
        try:
            out = json.loads(r['texto'])
        except (ValueError, TypeError):
            out = {'action': 'sql', 'sql': r['texto'], 'message': ''}
        action, value, sql = out.get('action'), None, (out.get('sql') or '').strip()
        if action == 'sql':
            try:
                value = run_sql(sql)
            except Exception as e:
                value = f'ERROR SQL: {str(e).splitlines()[0][:70]}'
        want = expected_kind(q)
        ok = action == want and (want != 'sql' or llm.coincide(value, q['answer']))
        tin = r['entrada'] + (use['entrada'] if use else 0)
        tout = r['salida'] + (use['salida'] if use else 0)
        cost = None if price_in is None or price_out is None else (tin * price_in + tout * price_out) / 1e6
        shown = {'ask': 'PREGUNTA: ', 'unavailable': 'NO DISPONIBLE: '}.get(action, '') + (out.get('message') or '' if action != 'sql' else str(value))
        outcomes.append(action if action != 'sql' else str(value))
        answers.append({'id': q['id'], 'kind': q['kind'], 'action': action, 'value': value, 'message': out.get('message'),
                        'sql': sql, 'correct': ok, 'retrieved_ok': retrieved_ok, 'retrieved': ids,
                        'input_tokens': tin, 'output_tokens': tout, 'seconds': round(secs, 2), 'cost_usd': cost})
        why = '' if ok else ('  ← no trajo la definición' if not retrieved_ok else '  ← la trajo y aun así falló')
        print(f"  {q['id']} {q['kind'][:5]:5} {'✓' if ok else '✗'}  {shown[:58]:58} ({secs:.1f} s){why}", flush=True)
        if args.trace and sql:
            print(f'      {sql}')
    consensus.append(Counter(outcomes).most_common(1)[0][1] / args.runs)

n = len(answers)
costs = [a['cost_usd'] for a in answers]
rate = lambda xs: round(sum(a['correct'] for a in xs) / len(xs), 3) if xs else None
fail = [a for a in answers if not a['correct']]
card = {
    'retriever': args.retriever, 'size': args.size, 'k': args.k, 'model': llm.MODEL, 'prompt': meta.get('version'),
    'golden': gpath.name, 'runs': args.runs, 'date': time.strftime('%Y-%m-%d'), 'no_thinking': args.no_thinking,
    'accuracy': rate(answers),
    'accuracy_by_kind': {k: rate([a for a in answers if a['kind'] == k]) for k in ('exact', 'paraphrase', 'ambiguous')},
    'retrieval_hit_rate': round(sum(a['retrieved_ok'] for a in answers) / n, 3),
    'failures_from_retrieval': sum(not a['retrieved_ok'] for a in fail),
    'failures_from_model': sum(a['retrieved_ok'] for a in fail),
    'consensus': round(sum(consensus) / len(consensus), 3),
    'cost_usd_per_answer': None if None in costs else round(sum(costs) / n, 6),
    'latency_s_per_answer': round(sum(a['seconds'] for a in answers) / n, 2),
    'input_tokens_per_answer': round(sum(a['input_tokens'] for a in answers) / n),
    'answers': answers,
}
outd = HERE / 'results'
outd.mkdir(exist_ok=True)
tag = '' if gpath.name == 'questions_04.jsonl' else '__' + gpath.stem
f = outd / f"rag__{args.retriever}__{args.size}__{re.sub(r'[^A-Za-z0-9._-]+', '-', llm.MODEL)}{tag}.json"
f.write_text(json.dumps(card, ensure_ascii=False, indent=1, default=str))
pct = lambda x: '—' if x is None else f'{x:.0%}'
c = card['cost_usd_per_answer']
print(f"""
MARCADOR · RAG {args.retriever} · {args.size} · {llm.MODEL}
  exactitud        {pct(card['accuracy'])}   (exactas {pct(card['accuracy_by_kind']['exact'])} · paráfrasis {pct(card['accuracy_by_kind']['paraphrase'])} · ambiguas {pct(card['accuracy_by_kind']['ambiguous'])})
  consenso         {pct(card['consensus'])}
  costo            {'sin precio: agrega ' + env_prefix + '_PRECIO_ENTRADA y _SALIDA a tu .env' if c is None else f'${c:.5f} por respuesta'}
  latencia         {card['latency_s_per_answer']:.1f} s por respuesta
  tokens           {card['input_tokens_per_answer']:,} de entrada por respuesta
  recuperación     {pct(card['retrieval_hit_rate'])} trajo lo esperado · fallas: {card['failures_from_retrieval']} por búsqueda, {card['failures_from_model']} del modelo
Guardado en {f.relative_to(ROOT).as_posix()}""")
