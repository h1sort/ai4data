#!/usr/bin/env python3
"""¿Trajo la métrica correcta? Mide un buscador antes de dejar que el modelo conteste.

Uso (desde la raíz del repo):
  uv run sesiones/04/lab-rag/score_retrieval.py --retriever bm25 --size 2k
  uv run sesiones/04/lab-rag/score_retrieval.py --retriever embeddings --size 2k
  uv run sesiones/04/lab-rag/score_retrieval.py --retriever hybrid --size 10k
  uv run sesiones/04/lab-rag/score_retrieval.py --retriever agent --size 2k --claude
  uv run sesiones/04/lab-rag/score_retrieval.py --retriever mine --size 2k        # el tuyo, en mine.py
Opciones: [--k 5] [--questions R01,R05] [--golden caso/metrics/hidden_04.jsonl] [--trace]
          [--no-thinking] [--openai | --claude] [--model M] [--price-in X --price-out Y]

Acierto @k: la pregunta cuenta si TODAS sus métricas esperadas están entre las k que trajo el
buscador. Una ambigua necesita las dos definiciones: con una sola, el modelo escogería en silencio.
Guarda el resultado en results/retrieval__<buscador>__<tamaño>.json. Para comparar:
  uv run sesiones/04/lab-rag/compare.py
"""
import argparse, json, os, re, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import search  # noqa: E402
import llm  # noqa: E402  (search ya agregó herramientas/ al path)

ap = argparse.ArgumentParser(description='Mide si un buscador trae las métricas correctas.')
ap.add_argument('--retriever', required=True, choices=['bm25', 'embeddings', 'hybrid', 'agent', 'mine'])
ap.add_argument('--size', default='2k', choices=['2k', '10k'], help='catálogo de 2,000 o de 10,000 métricas')
ap.add_argument('--k', type=int, default=5, help='cuántas métricas trae')
ap.add_argument('--questions', help='solo estas, p. ej. R01,R05')
ap.add_argument('--golden', default=str(Path('caso') / 'metrics' / 'questions_04.jsonl'))
ap.add_argument('--trace', action='store_true', help='imprime lo que trajo en cada pregunta')
ap.add_argument('--no-thinking', action='store_true', help='agent: que el modelo no razone antes de cada paso')
provider = ap.add_mutually_exclusive_group()
provider.add_argument('--openai', action='store_true')
provider.add_argument('--claude', action='store_true')
ap.add_argument('--model')
ap.add_argument('--price-in', type=float)
ap.add_argument('--price-out', type=float)
args = ap.parse_args()

catalog = search.load_catalog(args.size)
by_id = {m['id']: m for m in catalog}
key_to_id = {f"{m['name']} · {m['area']}": m['id'] for m in catalog}
gpath = Path(args.golden) if Path(args.golden).is_absolute() else search.ROOT / args.golden
golden = [json.loads(l) for l in gpath.read_text(encoding='utf-8').splitlines() if l.strip()]
if args.questions:
    wanted = {q.strip().upper() for q in args.questions.split(',')}
    golden = [q for q in golden if q['id'] in wanted]

env_prefix = 'LLM'
if args.retriever == 'agent':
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
t0 = time.time()
retrieve = search.get_retriever(args.retriever, catalog, args.size,
                                **({'think': not args.no_thinking, 'trace': args.trace} if args.retriever == 'agent' else {}))
setup_s = time.time() - t0
who = f"{args.retriever}{' · ' + llm.MODEL if args.retriever == 'agent' else ''}"
print(f'buscador {who} · catálogo {len(catalog):,} métricas · @{args.k} · {len(golden)} preguntas (índice listo en {setup_s:.1f} s)')

rows, seen = [], set()
for q in golden:
    expected = [key_to_id[e] for e in q['expected']]
    t = time.time()
    got, use = retrieve(q['question'], args.k)
    secs = time.time() - t
    ok = all(e in got for e in expected)
    partial = any(e in got for e in expected)
    cost = None
    if use:
        for w in use['avisos']:
            if w not in seen:
                seen.add(w); print(f'  [aviso] {w}')
        cost = None if price_in is None or price_out is None else (use['entrada'] * price_in + use['salida'] * price_out) / 1e6
    rows.append({'id': q['id'], 'kind': q['kind'], 'hit': ok, 'partial': partial, 'expected': expected, 'got': got,
                 'seconds': round(secs, 3), 'cost_usd': cost,
                 'input_tokens': use['entrada'] if use else 0, 'output_tokens': use['salida'] if use else 0,
                 'tool_calls': use['llamadas'] if use else 0})
    mark = '✓' if ok else ('½' if partial else '✗')
    first = by_id[got[0]]['name'] + ' · ' + by_id[got[0]]['area'] if got else '(nada)'
    print(f"  {q['id']} {q['kind'][:5]:5} {mark}  {first[:58]:58} ({secs:.2f} s)", flush=True)
    if args.trace or not ok:
        for e in q['expected']:
            pos = got.index(key_to_id[e]) + 1 if key_to_id[e] in got else None
            print(f"        esperaba {e}: {'posición ' + str(pos) if pos else 'no la trajo'}")
        if args.trace:
            for i, g in enumerate(got, 1):
                print(f"        {i}. {by_id[g]['name']} · {by_id[g]['area']} [{by_id[g]['status']}]")


def rate(xs):
    return round(sum(r['hit'] for r in xs) / len(xs), 3) if xs else None


n = len(rows)
costs = [r['cost_usd'] for r in rows]
card = {
    'retriever': args.retriever, 'model': llm.MODEL if args.retriever == 'agent' else None, 'size': args.size,
    'catalog_size': len(catalog), 'k': args.k, 'golden': gpath.name, 'date': time.strftime('%Y-%m-%d'),
    'hit_rate': rate(rows),
    'hit_rate_by_kind': {k: rate([r for r in rows if r['kind'] == k]) for k in ('exact', 'paraphrase', 'ambiguous')},
    'cost_usd_per_question': None if None in costs else round(sum(costs) / n, 6),
    'latency_s_per_question': round(sum(r['seconds'] for r in rows) / n, 3),
    'index_setup_s': round(setup_s, 1),
    'input_tokens_per_question': round(sum(r['input_tokens'] for r in rows) / n),
    'tool_calls_per_question': round(sum(r['tool_calls'] for r in rows) / n, 1),
    'rows': rows,
}
out = HERE / 'results'
out.mkdir(exist_ok=True)
tag = '' if gpath.name == 'questions_04.jsonl' else '__' + gpath.stem
f = out / f"retrieval__{args.retriever}__{args.size}__k{args.k}{tag}.json"
f.write_text(json.dumps(card, ensure_ascii=False, indent=1))
pct = lambda x: '—' if x is None else f'{x:.0%}'
c = card['cost_usd_per_question']
print(f"""
RECUPERACIÓN · {who} · {args.size}
  acierto @{args.k}          {pct(card['hit_rate'])}   (exactas {pct(card['hit_rate_by_kind']['exact'])} · paráfrasis {pct(card['hit_rate_by_kind']['paraphrase'])} · ambiguas {pct(card['hit_rate_by_kind']['ambiguous'])})
  costo               {'$0 (no llama al modelo)' if args.retriever != 'agent' else ('sin precio en tu .env' if c is None else f'${c:.5f} por pregunta')}
  latencia            {card['latency_s_per_question']:.2f} s por pregunta
{'  llamadas            ' + str(card['tool_calls_per_question']) + ' herramientas por pregunta' if args.retriever == 'agent' else ''}
Guardado en {f.relative_to(search.ROOT).as_posix()}""")
