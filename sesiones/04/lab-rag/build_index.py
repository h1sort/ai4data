#!/usr/bin/env python3
"""Tarea de casa antes de la sesión 04: crea los índices de embeddings del catálogo.

Uso (desde la raíz del repo):
  uv run sesiones/04/lab-rag/build_index.py              # los dos catálogos: 2k y 10k
  uv run sesiones/04/lab-rag/build_index.py --size 2k

La primera vez descarga el modelo multilingual-e5-small (~470 MB, una sola vez) y convierte
cada métrica en un vector de 384 números. Con 10,000 métricas, en una laptop sin GPU, tarda
de 2 a 6 minutos. Hazlo en casa: en clase solo lo usamos.
"""
import argparse, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import search  # noqa: E402

ap = argparse.ArgumentParser(description='Crea los índices de embeddings del catálogo de métricas.')
ap.add_argument('--size', choices=['2k', '10k'], help='solo este catálogo (por defecto, los dos)')
args = ap.parse_args()
for size in [args.size] if args.size else ['2k', '10k']:
    catalog = search.load_catalog(size)
    t = time.time()
    print(f'catálogo {size}: {len(catalog):,} métricas → vectores con {search.EMBED_MODEL}')
    p = search.build_embeddings(catalog, size)
    print(f'  listo en {time.time() - t:.0f} s · {p.relative_to(search.ROOT).as_posix()}')
print('Pruébalo: uv run sesiones/04/lab-rag/score_retrieval.py --retriever embeddings --size 2k')
