# Sesión 04 · Introducción a RAG con LLMs para datos

Módulo 2 · LLMs vía Chat y RAG para Datos.

- **Para ti:** este README y `lab-rag/`. `PLAN.md` es material del instructor (y la tabla de números de las láminas).
- Todo se corre desde la raíz del repo con `uv run`, después de `git pull`. La misma `.env` de la sesión 03 (OpenRouter con Haiku 5.5 y sus precios).

## Tarea de casa, antes de clase (obligatoria)
```
git pull
uv sync
uv run sesiones/04/lab-rag/build_index.py
```
`build_index.py` descarga una vez el modelo de embeddings `multilingual-e5-small` (~470 MB) y convierte el catálogo en vectores. En una laptop sin GPU tarda unos minutos. En clase solo lo usamos.

## El caso crece: el catálogo de métricas
- `caso/metrics/core.md`: 90 métricas escritas a mano, **certificadas**, cada una con su SQL verificado. Varias tienen dos definiciones, una por área (cliente activo, valor de vida del cliente, mejor mes…).
- `caso/metrics/metrics_2k.jsonl` y `metrics_10k.jsonl`: el catálogo crecido a 2,000 y 10,000 métricas, como crecen los catálogos reales: cortes ("Ticket mediano · segmento Estándar · Farmacia del Centro · Junio"), variantes **no certificadas** de otras áreas ("Cliente activo 30 días en la app · Operaciones") y versiones **obsoletas**. Los genera `generate_metrics.py`, siempre igual.
- `caso/metrics/questions_04.jsonl`: 28 preguntas (exactas, paráfrasis y ambiguas) con las métricas que el buscador debe traer y la respuesta calculada con su SQL. `hidden_04.jsonl`: 8 que no se usaron para construir nada. Las escribe `build_questions.py`.

## Lab · cuatro buscadores
| Buscador | Cómo busca | Necesita |
|---|---|---|
| `bm25` | Por palabras: las raras pesan más. 40 líneas en `lab-rag/search.py` | nada |
| `embeddings` | Por significado: vectores de 384 números | el índice de `build_index.py` |
| `hybrid` | Los dos votan (reciprocal rank fusion) | el índice |
| `agent` | El modelo busca con `grep`, lee y vuelve a buscar | llave |
| `mine` | El tuyo, en `lab-rag/mine.py` | lo que uses |

**¿Trajo la métrica correcta?** (acierto @5: todas las esperadas entre las 5 que trajo)
```
uv run sesiones/04/lab-rag/score_retrieval.py --retriever bm25 --size 2k
uv run sesiones/04/lab-rag/score_retrieval.py --retriever embeddings --size 10k --trace
uv run sesiones/04/lab-rag/score_retrieval.py --retriever agent --size 10k --questions R05,R21 --trace
```

**De punta a punta:** el buscador trae definiciones, el modelo escribe SQL (o pregunta), DuckDB calcula. Marcador de siempre: exactitud, consenso, costo y latencia, y si cada falla fue de búsqueda o del modelo.
```
uv run sesiones/04/lab-rag/score_rag.py --retriever hybrid --size 2k
uv run sesiones/04/lab-rag/compare.py
```
Opciones comunes: `--size 2k|10k`, `--k 5`, `--questions R01,R05`, `--golden caso/metrics/hidden_04.jsonl`, `--trace`, `--runs 2`, `--no-thinking`, `--model`, `--price-in` / `--price-out`. **No corras `--retriever stuff`.** Mete el catálogo completo en el prompt: 415 mil tokens, US$0.21 por pregunta con 2k (las 28 preguntas costarían ~US$5.83, más que todo el saldo de tu llave); con 10k ni siquiera cabe. Es la demo de la lámina "meter todo" y ya está medida en clase: no hace falta repetirla.

## Entregable · tu buscador, con su acierto
1. Tu mejor versión de `lab-rag/mine.py` (viene igual al BM25 base: gánale sin tocar preguntas ni catálogo).
2. Su acierto en 2k y 10k, visibles y ocultas, como comentario al inicio del archivo.
3. Una pregunta que le gane a tu buscador, en un `.jsonl` propio con su métrica esperada (mismo formato que `questions_04.jsonl`; córrela con `--golden`).
4. Tres líneas: qué cambiaste y qué se movió. Commit en tu fork.

## Para llevar
- RAG trae definiciones; SQL trae números.
- Si no trajo la definición correcta, el modelo no tuvo oportunidad.
- Mide el buscador con preguntas que no escribiste tú.
