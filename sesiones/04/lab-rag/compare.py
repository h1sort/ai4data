#!/usr/bin/env python3
"""Junta los resultados de score_retrieval.py y score_rag.py en dos tablas.

Uso (desde la raíz del repo):
  uv run sesiones/04/lab-rag/compare.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
res = sorted((HERE / 'results').glob('*.json')) if (HERE / 'results').exists() else []
cards = [json.loads(p.read_text(encoding='utf-8')) for p in res]
pct = lambda x: '—' if x is None else f'{x:.0%}'
money = lambda x: '—' if x is None else f'${x:.5f}'
order = {'bm25': 0, 'embeddings': 1, 'hybrid': 2, 'agent': 3, 'mine': 4, 'stuff': 5}

ret = sorted([c for c in cards if 'hit_rate' in c], key=lambda c: (c['golden'], c['size'], order.get(c['retriever'], 9)))
if ret:
    print('RECUPERACIÓN · ¿trajo la métrica correcta?')
    print('| Preguntas | Catálogo | Buscador | Acierto @k | Exactas | Paráfrasis | Ambiguas | Costo por pregunta | Latencia |')
    print('|---|---|---|---|---|---|---|---|---|')
    for c in ret:
        b = c['hit_rate_by_kind']
        print(f"| {c['golden'].replace('.jsonl', '')} | {c['size']} | {c['retriever']} | {pct(c['hit_rate'])} @{c['k']} | {pct(b['exact'])} | "
              f"{pct(b['paraphrase'])} | {pct(b['ambiguous'])} | {money(c['cost_usd_per_question']) if c['retriever'] == 'agent' else '$0'} | "
              f"{c['latency_s_per_question']:.2f} s |")
rag = sorted([c for c in cards if 'accuracy' in c], key=lambda c: (c['golden'], c['size'], order.get(c['retriever'], 9)))
if rag:
    print('\nDE PUNTA A PUNTA · marcador')
    print('| Preguntas | Catálogo | Buscador | Exactitud | Consenso | Costo por respuesta | Latencia | Tokens de entrada | Fallas: búsqueda / modelo |')
    print('|---|---|---|---|---|---|---|---|---|')
    for c in rag:
        print(f"| {c['golden'].replace('.jsonl', '')} | {c['size']} | {c['retriever']} | {pct(c['accuracy'])} | {pct(c['consensus'])} | "
              f"{money(c['cost_usd_per_answer'])} | {c['latency_s_per_answer']:.1f} s | {c['input_tokens_per_answer']:,} | "
              f"{c['failures_from_retrieval']} / {c['failures_from_model']} |")
if not cards:
    print('Todavía no hay resultados: corre score_retrieval.py o score_rag.py primero.')
