#!/usr/bin/env python3
"""Corre todas las mediciones que llaman al modelo, con el proveedor de tu .env, y empaca
los resultados en results/results.zip. Es para el profesor antes de clase, no para la sala.

Uso (desde la raíz del repo, después de build_index.py):
  uv run sesiones/04/lab-rag/measure_llm.py              # todo, ~US$5 con Haiku 5.5
  uv run sesiones/04/lab-rag/measure_llm.py --skip-stuff-10k   # sin la demo de 640 mil tokens (~US$1)

Orden: primero una prueba de 2 preguntas. Si algo truena ahí, se detiene antes de gastar.
"""
import argparse, os, subprocess, sys, time, zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.path.insert(0, str(ROOT / 'herramientas'))
import llm  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument('--skip-stuff-10k', action='store_true')
args = ap.parse_args()

if llm.es_local():
    raise SystemExit(f'Tu .env apunta a un modelo local ({llm.MODEL}). Para estas mediciones usa el bloque de OpenRouter o Anthropic.')
if not os.environ.get('LLM_PRECIO_ENTRADA') or not os.environ.get('LLM_PRECIO_SALIDA'):
    raise SystemExit('Pon LLM_PRECIO_ENTRADA y LLM_PRECIO_SALIDA en tu .env (Haiku 5.5: 0.10 y 0.50 por millón) para que salga el costo.')
print(f'modelo {llm.MODEL} · {llm.BASE_URL}')

Q = str(Path('caso') / 'metrics' / 'questions_04.jsonl')
H = str(Path('caso') / 'metrics' / 'hidden_04.jsonl')
R, G = str(HERE / 'score_retrieval.py'), str(HERE / 'score_rag.py')
steps = [
    ('prueba: agente', [R, '--retriever', 'agent', '--size', '2k', '--questions', 'R07,R05']),
    ('prueba: RAG', [G, '--retriever', 'bm25', '--size', '2k', '--questions', 'R07,R05', '--runs', '1']),
]
for size in ('2k', '10k'):
    steps += [(f'agente · búsqueda · {size}', [R, '--retriever', 'agent', '--size', size]),
              (f'agente · búsqueda · {size} · ocultas', [R, '--retriever', 'agent', '--size', size, '--golden', H])]
for size in ('2k', '10k'):
    for r in ('bm25', 'hybrid', 'agent'):
        steps.append((f'RAG {r} · {size}', [G, '--retriever', r, '--size', size, '--runs', '2']))
    for r in ('hybrid', 'agent'):
        steps.append((f'RAG {r} · {size} · ocultas', [G, '--retriever', r, '--size', size, '--runs', '2', '--golden', H]))
steps.append(('RAG stuff · 2k (todo el catálogo en el prompt)', [G, '--retriever', 'stuff', '--size', '2k', '--runs', '1']))
if not args.skip_stuff_10k:
    steps.append(('RAG stuff · 10k (todo el catálogo en el prompt)', [G, '--retriever', 'stuff', '--size', '10k', '--runs', '1']))

log = HERE / 'results' / 'measure_llm.log'
log.parent.mkdir(exist_ok=True)
t0 = time.time()
with open(log, 'w', encoding='utf-8') as fh:
    for i, (name, cmd) in enumerate(steps):
        print(f'\n── {name}', flush=True)
        fh.write(f'\n── {name}\n')
        p = subprocess.Popen([sys.executable, *cmd], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, encoding='utf-8')
        for line in p.stdout:
            print(line, end='', flush=True)
            fh.write(line)
        if p.wait() != 0:
            msg = f'\nFalló "{name}". ' + ('Es la prueba: nada caro se corrió. ' if i < 2 else '') + f'Mándame {log.relative_to(ROOT).as_posix()}.'
            fh.write(msg)
            raise SystemExit(msg)
    out = subprocess.run([sys.executable, str(HERE / 'compare.py')], capture_output=True, text=True, encoding='utf-8').stdout
    print(out)
    fh.write(out)

z = HERE / 'results' / 'results.zip'
with zipfile.ZipFile(z, 'w', zipfile.ZIP_DEFLATED) as zf:
    for f in sorted((HERE / 'results').glob('*')):
        if f.name == 'results.zip':
            continue
        zf.write(f, f'results/{f.name}')
print(f'\nListo en {(time.time() - t0) / 60:.0f} min. Adjunta {z.relative_to(ROOT).as_posix()} en el chat.')
