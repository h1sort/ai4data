#!/usr/bin/env python3
"""Corre los buscadores que no llaman al modelo (bm25, embeddings, hybrid) en los dos
catálogos y los dos sets de preguntas, y al final imprime la tabla de compare.py.

Uso (desde la raíz del repo, después de build_index.py):
  uv run sesiones/04/lab-rag/measure_all.py
"""
import subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for size in ('2k', '10k'):
    for golden in ('questions_04.jsonl', 'hidden_04.jsonl'):
        for r in ('bm25', 'embeddings', 'hybrid'):
            print(f'── {r} · {size} · {golden}', flush=True)
            out = subprocess.run([sys.executable, str(HERE / 'score_retrieval.py'), '--retriever', r, '--size', size,
                                  '--golden', str(Path('caso') / 'metrics' / golden)], capture_output=True, text=True)
            lines = (out.stdout + out.stderr).strip().splitlines()
            print('\n'.join(l for l in lines if 'acierto' in l or 'Error' in l or 'SystemExit' in l or 'No hay' in l) or lines[-1])
subprocess.run([sys.executable, str(HERE / 'compare.py')])
