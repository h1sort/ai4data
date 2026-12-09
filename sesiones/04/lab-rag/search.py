"""Los cuatro buscadores de la sesión 04, sobre el catálogo de métricas.

Todos reciben una pregunta y devuelven una lista ordenada de ids de métricas (MET-00042…):
- bm25:       palabras. Puntúa cada métrica por las palabras de la pregunta que contiene,
              premiando las palabras raras del catálogo. Unas 40 líneas, sin librerías.
- embeddings: significado. Convierte pregunta y métricas en vectores y trae las más cercanas.
              Modelo multilingual-e5-small, corre en tu CPU (se descarga una vez: build_index.py).
- hybrid:     los dos, mezclados por posición (reciprocal rank fusion).
- agent:      el modelo busca solo. Tiene grep sobre el catálogo y read para leer métricas;
              busca, lee y vuelve a buscar hasta decidir. Gasta llamadas al modelo.
"""
import json, math, os, re, sys, time, unicodedata
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'herramientas'))
CATALOGS = {'2k': ROOT / 'caso' / 'metrics' / 'metrics_2k.jsonl', '10k': ROOT / 'caso' / 'metrics' / 'metrics_10k.jsonl'}
EMBED_MODEL = os.environ.get('EMBED_MODEL', 'intfloat/multilingual-e5-small')


def load_catalog(size):
    path = CATALOGS[size]
    if not path.exists():
        raise SystemExit(f'No encuentro {path.relative_to(ROOT)}. Genera el catálogo: uv run caso/metrics/generate_metrics.py')
    return [json.loads(l) for l in path.read_text(encoding='utf-8').splitlines() if l.strip()]


def doc_text(m):
    """Lo que ve un buscador de cada métrica: nombre, área, sinónimos, definición y estado."""
    alias = f"\nSinónimos: {', '.join(m['aliases'])}" if m['aliases'] else ''
    return f"{m['name']} · {m['area']}{alias}\n{m['definition']}\nEstado: {m['status']}"


# --- BM25 -------------------------------------------------------------------------------
STOP = set('a al algo algun alguna como con cual cuales cuanta cuantas cuanto cuantos de del el en entre es esta este '
           'hay la las lo los mas me mi nos nuestra nuestro nuestros o para por que se segun ser si sin sobre son su sus '
           'tenemos tiene un una uno y ya fue hubo da dan cada'.split())


def tokens(text):
    text = unicodedata.normalize('NFKD', text.lower())
    text = ''.join(c for c in text if not unicodedata.combining(c))
    return [t for t in re.findall(r'[a-z0-9]+', text) if t not in STOP]


class BM25:
    """Okapi BM25. k1: cuánto premia repetir una palabra. b: cuánto castiga los documentos largos."""

    def __init__(self, docs, k1=1.5, b=0.75):
        self.k1, self.b = k1, b
        self.tfs = [Counter(tokens(d)) for d in docs]
        self.lens = [sum(tf.values()) for tf in self.tfs]
        self.avg = sum(self.lens) / len(self.lens)
        df = Counter(t for tf in self.tfs for t in tf)
        n = len(docs)
        self.idf = {t: math.log(1 + (n - f + 0.5) / (f + 0.5)) for t, f in df.items()}
        self.index = defaultdict(list)
        for i, tf in enumerate(self.tfs):
            for t in tf:
                self.index[t].append(i)

    def search(self, query, k=10):
        scores = defaultdict(float)
        for t in set(tokens(query)):
            for i in self.index.get(t, ()):
                f = self.tfs[i][t]
                scores[i] += self.idf[t] * f * (self.k1 + 1) / (f + self.k1 * (1 - self.b + self.b * self.lens[i] / self.avg))
        return [i for i, _ in sorted(scores.items(), key=lambda x: -x[1])[:k]]


# --- embeddings ---------------------------------------------------------------------------
def index_path(size):
    return HERE / 'index' / f'embeddings_{size}.npy'


def _encoder():
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError:
        raise SystemExit('Falta sentence-transformers. Corre: uv sync') from None
    return SentenceTransformer(EMBED_MODEL)


class Embeddings:
    def __init__(self, size):
        import numpy as np
        p = index_path(size)
        if not p.exists():
            raise SystemExit(f'No hay índice de embeddings para {size}. Créalo una vez (tarea de casa):\n'
                             f'  uv run sesiones/04/lab-rag/build_index.py --size {size}')
        self.np, self.vectors, self.model = np, np.load(p), _encoder()

    def search(self, query, k=10):
        q = self.model.encode([f'query: {query}'], normalize_embeddings=True)[0]
        sims = self.vectors @ q
        return [int(i) for i in self.np.argsort(-sims)[:k]]


def build_embeddings(catalog, size, batch=64):
    import numpy as np
    model = _encoder()
    vecs = model.encode([f'passage: {doc_text(m)}' for m in catalog], batch_size=batch,
                        normalize_embeddings=True, show_progress_bar=True)
    p = index_path(size)
    p.parent.mkdir(exist_ok=True)
    np.save(p, vecs.astype('float32'))
    return p


def hybrid(rank_lists, k=10, c=60):
    """Reciprocal rank fusion: cada lista vota 1 / (c + posición). Gana quien sale alto en las dos."""
    score = defaultdict(float)
    for ranks in rank_lists:
        for pos, i in enumerate(ranks):
            score[i] += 1 / (c + pos + 1)
    return [i for i, _ in sorted(score.items(), key=lambda x: -x[1])[:k]]


# --- agente con grep ------------------------------------------------------------------------
AGENT_TOOLS = [
    {'type': 'function', 'function': {
        'name': 'grep',
        'description': 'Busca una expresión regular (sin distinguir mayúsculas ni acentos) en el catálogo: nombre, área, '
                       'sinónimos y definición. Devuelve cuántas métricas coinciden y las primeras 25 (id · nombre · área · estado).',
        'parameters': {'type': 'object', 'properties': {'pattern': {'type': 'string', 'description': 'Expresión regular, p. ej. "cliente.*activo" o "churn|abandono"'}},
                       'required': ['pattern']}}},
    {'type': 'function', 'function': {
        'name': 'read',
        'description': 'Lee la definición completa de hasta 10 métricas por id.',
        'parameters': {'type': 'object', 'properties': {'ids': {'type': 'array', 'items': {'type': 'string'}}},
                       'required': ['ids']}}},
    {'type': 'function', 'function': {
        'name': 'answer',
        'description': 'Termina: entrega los ids de las métricas que responden la pregunta, la más útil primero (máximo 5).',
        'parameters': {'type': 'object', 'properties': {'ids': {'type': 'array', 'items': {'type': 'string'}}},
                       'required': ['ids']}}},
]
AGENT_SYSTEM = """Eres un buscador del catálogo de métricas de una empresa. Hay {n:,} métricas.
Tu trabajo: encontrar las métricas cuya definición responde la pregunta del usuario. No calculas nada.
- Usa grep varias veces con patrones distintos (sinónimos, siglas, partes de palabras) y read para confirmar.
- Prefiere métricas con estado "certificada". Ignora las "obsoleta".
- Si la palabra clave tiene más de una definición certificada (una por área) y la pregunta no dice cuál,
  entrega todas las certificadas.
- Termina siempre con answer. Tienes como máximo {steps} turnos."""


def _plain(s):
    s = unicodedata.normalize('NFKD', s.lower())
    return ''.join(c for c in s if not unicodedata.combining(c))


class Agent:
    def __init__(self, catalog, steps=8, think=True, trace=False):
        import llm
        self.llm, self.catalog, self.steps, self.think, self.trace = llm, catalog, steps, think, trace
        self.texts = [_plain(doc_text(m)) for m in catalog]
        self.by_id = {m['id']: m for m in catalog}

    def _grep(self, pattern):
        try:
            rx = re.compile(_plain(pattern))
        except re.error as e:
            return f'ERROR: expresión inválida ({e})'
        hits = [i for i, t in enumerate(self.texts) if rx.search(t)]
        lines = [f"{self.catalog[i]['id']} · {self.catalog[i]['name']} · {self.catalog[i]['area']} · {self.catalog[i]['status']}" for i in hits[:25]]
        more = f'\n… y {len(hits) - 25:,} más: afina el patrón' if len(hits) > 25 else ''
        return f'{len(hits):,} coincidencias\n' + '\n'.join(lines) + more

    def _read(self, ids):
        return '\n\n'.join(f"{i}\n{doc_text(self.by_id[i])}" if i in self.by_id else f'{i}: no existe' for i in ids[:10])

    def search(self, query, k=5):
        """Devuelve (ids, uso) con uso = tokens de entrada y salida, segundos y llamadas a herramientas."""
        msgs = [{'role': 'system', 'content': AGENT_SYSTEM.format(n=len(self.catalog), steps=self.steps)},
                {'role': 'user', 'content': query}]
        use = {'entrada': 0, 'salida': 0, 'segundos': 0.0, 'llamadas': 0, 'avisos': []}
        for turn in range(self.steps):
            last = turn == self.steps - 1
            r = self.llm.chat(msgs, think=self.think, tools=[AGENT_TOOLS[2]] if last else AGENT_TOOLS)
            for key in ('entrada', 'salida', 'segundos'):
                use[key] += r[key]
            use['avisos'] += r['avisos']
            calls = r['mensaje'].get('tool_calls') or []
            if not calls:
                found = re.findall(r'MET-\d{5}', r['texto'] or '')
                return list(dict.fromkeys(found))[:k], use
            msgs.append({'role': 'assistant', 'content': r['mensaje'].get('content'), 'tool_calls': calls})
            for call in calls:
                name = call['function']['name']
                try:
                    a = json.loads(call['function']['arguments'] or '{}')
                except ValueError:
                    a = {}
                use['llamadas'] += 1
                if name == 'answer':
                    ids = [i for i in a.get('ids', []) if i in self.by_id]
                    if self.trace:
                        print(f'      agente → answer({ids})')
                    return list(dict.fromkeys(ids))[:k], use
                out = self._grep(a.get('pattern', '')) if name == 'grep' else self._read(a.get('ids', []))
                if self.trace:
                    print(f"      agente → {name}({a.get('pattern', a.get('ids'))!r}) · {out.splitlines()[0][:60]}")
                msgs.append({'role': 'tool', 'tool_call_id': call.get('id', ''), 'content': out})
        return [], use


def get_retriever(name, catalog, size, **kw):
    """Devuelve una función query -> (ids ordenados, uso o None)."""
    ids = [m['id'] for m in catalog]
    texts = [doc_text(m) for m in catalog]
    if name == 'bm25':
        bm = BM25(texts)
        return lambda q, k: ([ids[i] for i in bm.search(q, k)], None)
    if name == 'embeddings':
        em = Embeddings(size)
        return lambda q, k: ([ids[i] for i in em.search(q, k)], None)
    if name == 'hybrid':
        bm, em = BM25(texts), Embeddings(size)
        return lambda q, k: ([ids[i] for i in hybrid([bm.search(q, 50), em.search(q, 50)], k)], None)
    if name == 'agent':
        ag = Agent(catalog, **kw)
        return lambda q, k: ag.search(q, k)
    if name == 'mine':
        sys.path.insert(0, str(HERE))
        import mine
        fn = mine.build(catalog, texts)
        return lambda q, k: ([ids[i] for i in fn(q, k)], None)
    raise SystemExit(f'Buscador desconocido: {name}')
