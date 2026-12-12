# Sesión 04 · plan

Clase de 3 horas, sábado 12 de diciembre de 2026, 11:00. Contenido planeado: **2 h 40** con pausa; quedan ~20 min de holgura y un banco de bloques preparados (abajo) por si sobra tiempo. Nada se improvisa.

## La idea de la clase
**RAG trae definiciones; SQL trae números.** Y la segunda frase: **si no trajo la definición correcta, el modelo no tuvo oportunidad.**

Misma regla que la sesión 03: mismo modelo (Haiku 5.5), mismas preguntas, una sola palanca. La palanca de hoy es *qué definiciones entran al contexto*. El catálogo de métricas crece de 90 a 2,000 y a 10,000, y cuatro buscadores compiten: BM25 (palabras), embeddings (significado), híbrido (los dos) y un agente con grep (busca, lee y vuelve a buscar).

## Lo que viene de la sesión 03 (de la transcripción y la revisión)
- **Números dichos mal en vivo** (lámina eliminada el 12 dic por tiempo): v0 sacó 56%, no 50%; v1 usa 1,688 tokens de entrada (en vivo se dijo 1,968); v2 sí subió el consenso (94% → 97%) aunque no la exactitud. Regla desde hoy: los números se leen de la tabla de este plan, no de memoria.
- **La llave se quedó sin saldo en vivo** (lab 3, "payment required"). Volvió a pasar el 10 de diciembre midiendo esta sesión (402 en la demo de meter todo el catálogo). Antes de clase: llave de clase con US$15–20 y límite de gasto. Un lab completo de 30 personas con el agente cuesta ~US$1 (28 preguntas × $0.001 × 30).
- **Databricks improvisado al final**: no se repite. Lo que sobra va al banco de bloques.
- **Alumnos perdidos** (Andrés y otro en el chat): una pregunta de comprensión al chat después de cada concepto (`¿?` en las notas) y la sesión de regularización si Carlos la agenda.
- **Tarea de casa obligatoria** (`git pull`, `uv sync`, `build_index.py`): la descarga del modelo de embeddings (~470 MB) no se hace en clase.

## Orden de la clase
| # | Bloque | Láminas | Tipo | Min |
|---|---|---|---|---|
| 1 | Apertura: recuerda (3 preguntas), hoy | `portada` `recuerda` `hoy` | apertura | 10 |
| 2 | El diccionario ya no cabe: 90 → 2k → 10k, meterlo todo (predicción + demo), no busques números | `crece` `meter-todo` `no-numeros` | teoría + demo | 20 |
| 3 | Palabras contra significado: BM25 en 40 líneas, embeddings, cada métrica es un pedazo, predicción, lab, resultado, las preguntas que no escribiste | `bm25` `embeddings` `pedazos` `apuesta` `lab-buscar` `resultado-buscar` `ocultas` | teoría + **lab** | 38 |
| | pausa | `pausa` | | 10 |
| 4 | Gánale al buscador (lab de alumnos, tabla en el chat) · una versión · híbrido | `tu-buscador` `una-version` `hibrido` | **lab** | 30 |
| 5 | Las ambiguas: ninguna búsqueda trae las dos · el agente con grep (demo con `--trace`) · resultado a 10k | `ambiguas` `agente` `agente-demo` `agente-resultado` | teoría + demo | 28 |
| 6 | De punta a punta: −20 días · ¿falló la búsqueda o el modelo? · marcador | `menos-20` `quien-fallo` `marcador` | cierre del argumento | 17 |
| 7 | Bucle abierto y cerrado (una lámina) · entregable · siguiente | `bucle` `entregable` `siguiente` | cierre | 10 |

Nunca cortar: `ocultas`, `tu-buscador`, `agente-resultado`, `quien-fallo`. Si hay que recortar: `pedazos` se dice en una frase y `no-numeros` se queda en una lámina sin discusión.

## Números
**Una sola tabla.** Todo número en una lámina sale de aquí. Si se vuelve a correr algo y cambia, se cambian juntas la tabla, la lámina y las notas.

Catálogo: `caso/metrics/` · 90 métricas certificadas escritas a mano (`core.md`, SQL verificado) + cortes, variantes no certificadas y versiones obsoletas generadas (`generate_metrics.py`, semilla 20261212). Completo en el prompt, con el SQL de referencia: 2k = **415 mil tokens** (medido); 10k ≈ 2.2 millones y las 90 certificadas ≈ 14 mil (estimados con los 2.03 caracteres por token que dio el 2k). La estimación anterior (124 mil y 636 mil) no contaba el SQL y suponía 3.6 caracteres por token.

Preguntas: 28 visibles (`questions_04.jsonl`: 12 exactas, 11 paráfrasis, 5 ambiguas) y 8 ocultas (`hidden_04.jsonl`: 4 exactas, 4 paráfrasis). Las respuestas salen del SQL de la métrica certificada.

### Recuperación · acierto @5 (¿trajo todas las métricas esperadas entre las 5?)
BM25, embeddings e híbrido: laptop de Carlos, 10 dic. Agente: Haiku 5.5 por OpenRouter, 10 dic, 1 corrida.

| Buscador | 2k visibles | 2k ocultas | 10k visibles | 10k ocultas | Costo por pregunta | Latencia |
|---|---|---|---|---|---|---|
| BM25 | 75% | 38% | 71% | 25% | $0 | < 0.01 s |
| Embeddings | 61% | 62% | 57% | 62% | $0 | 0.03 s |
| Híbrido | 71% | 75% | 71% | 62% | $0 | 0.02 s |
| Agente con grep | 96% | 100% | 100% | 100% | $0.00077 | 3.8 s |

Por tipo, 2k visibles: BM25 exactas 83%, paráfrasis 91%, ambiguas 20% · embeddings 92% / 46% / 20% · híbrido 83% / 82% / 20% · agente 100% / 91% / 100%. El agente hace 4.4 llamadas a herramientas por pregunta.

### mine.py de ejemplo (lámina `una-version`)
Plurales (recorta "es" final si la palabra tiene más de 5 letras, "s" si más de 3) y sin obsoletas (pide 3k, filtra, devuelve k). BM25, determinista, 12 dic.

| Acierto @5 | BM25 base | mine.py |
|---|---|---|
| 2k visibles | 75% | 89% (exactas 100%, paráfrasis 91%, ambiguas 60%) |
| 2k ocultas | 38% | 50% (exactas 75%, paráfrasis 25%) |
| 10k visibles | 71% | 86% |
| 10k ocultas | 25% | 38% (paráfrasis 0%) |

### De punta a punta · marcador (Haiku 5.5, `prompts/rag.md`, 2 corridas por pregunta)
| Preguntas | Catálogo | Buscador | Exactitud | Consenso | Costo por respuesta | Latencia | Tokens de entrada | Fallas: búsqueda / modelo |
|---|---|---|---|---|---|---|---|---|
| visibles | 2k | BM25 | 82% | 98% | $0.00029 | 1.7 s | 1,979 | 10 / 0 |
| visibles | 2k | híbrido | 88% | 98% | $0.00033 | 2.0 s | 2,052 | 7 / 0 |
| visibles | 2k | agente | 100% | 100% | $0.00098 | 5.3 s | 6,734 | 0 / 0 |
| visibles | 10k | BM25 | 79% | 95% | $0.00030 | 1.8 s | 1,962 | 12 / 0 |
| visibles | 10k | híbrido | 82% | 100% | $0.00033 | 2.1 s | 2,059 | 10 / 0 |
| visibles | 10k | agente | 100% | 100% | $0.00097 | 5.3 s | 6,600 | 0 / 0 |
| ocultas | 2k | híbrido | 94% | 94% | $0.00036 | 2.2 s | 2,006 | 1 / 0 |
| ocultas | 2k | agente | 88% | 88% | $0.00114 | 6.1 s | 7,838 | 0 / 2 |
| ocultas | 10k | híbrido | 62% | 94% | $0.00037 | 2.5 s | 1,974 | 4 / 2 |
| ocultas | 10k | agente | 88% | 88% | $0.00115 | 6.0 s | 7,934 | 0 / 2 |
| visibles (18 de 28) | 2k | todo en el prompt | 100% | — (1 corrida) | $0.208 | 7.0 s | 415,075 | 0 / 0 |
| visibles (R01, rechazada) | 10k | todo en el prompt | no cabe | — | $0 (rechazada) | — | > 1 millón | error 400 |

**Todo en el prompt, 2k:** 10 dic, 1 corrida, 18 de 28 preguntas (8 exactas, 7 paráfrasis, 3 ambiguas; escogidas antes de ver resultados, por presupuesto): R01, R02, R03, R05, R06, R07, R08, R10, R11, R12, R13, R17, R18, R20, R21, R23, R24, R25. 18 de 18 correctas, de 2.5 a 13.4 s cada una. Con una corrida no hay consenso que medir, y con 18 preguntas el 100% no se compara directo con las filas de 28. Costo total: $3.75. Las 28 costarían ~$5.83.

**Todo en el prompt, 10k:** no corre. OpenRouter rechazó R01 con error 400, sin cobrar: `this endpoint's maximum context length is 1000000 tokens. however, you requested about 1158447 tokens (1154447 of text input, 4000 in the output)`. El 1.15 millón es la cuenta de OpenRouter; nuestra estimación es 2.2 millones. R05 y R21 no se corrieron: llevan el mismo catálogo.

**Precio real arriba de 100 mil tokens:** $0.50 por millón de entrada y $2.50 de salida, 5× el precio base, sobre todo el prompt. Comprobado con el cobro: R01 costó $0.2088 y, con el precio base del `.env`, el script reportaba $0.0418. Para medir `stuff`: `--price-in 0.50 --price-out 2.50`.

### Lo que cuenta cada número
- **Predicciones fallidas** (`PREDICCIONES.md`, escritas antes de correr): Claude esperaba BM25 fuerte en exactas y débil en paráfrasis, y embeddings al revés. Salió al revés: embeddings 92% en exactas y 46% en paráfrasis. Y esperaba al agente en 82%; sacó 96–100%.
- **Las preguntas que no escribiste** (`ocultas`): BM25 pasa de 75% a 38% (2k) y a 25% (10k). Las paráfrasis visibles compartían palabras con el catálogo sin que nadie lo notara; las ocultas no. Es el 100% → 83% de la sesión 03, más fuerte.
- **Los plurales** son la mayoría de las fallas de BM25: "reactivados" no encuentra "reactivado" (R07), "nuevos" no encuentra "nuevo" (R18), "recurrentes", "comercios activos". Es el lab `tu-buscador`.
- **Ambiguas: 20% para los tres buscadores de una sola pasada.** Traen una de las dos definiciones; con una, el modelo escoge en silencio. R05 "¿Cuál fue el mejor mes?": BM25 e híbrido contestaron 2026-06 sin preguntar. El agente preguntó en 5 de 5 ambiguas.
- **R17 acertó por la razón equivocada** con BM25 e híbrido: "clientes recurrentes" no trajo ninguna de las dos certificadas y el modelo preguntó porque no encontró nada. El marcador lo cuenta bien; la razón está mal. Decirlo en `quien-fallo`.
- **El momento de la clase · H03** "¿Cuántos días tarda un cliente que se registró este año en estrenarse comprando?": sin la definición (híbrido 10k), el modelo escribió el SQL obvio y contestó **−20.14 días**, dos de dos veces. Hay clientes con compras anteriores a su `fecha_alta` en el caso; la definición certificada dice "primera compra posterior al alta". Con la definición (agente): 25.3. Un número imposible entregado con confianza.
- **¿Quién falló?** Con BM25 e híbrido, en las visibles, todas las fallas son de búsqueda (10, 7, 12, 10) y cero del modelo. Con el agente, cero de búsqueda y las fallas son del modelo: en H07 "¿mejor mes para Operaciones?" trajo la certificada y también "Mejor mes · Riesgo" (no certificada, por monto con TDC) y una de dos veces contestó 2026-05, que es la de Riesgo. En H05 una de dos veces contestó 14 clientes inactivos (la certificada da 24; ninguna variante da 14). El cuello de botella se mueve de buscar a escoger.
- **El precio del agente:** 3× el costo y 2.5× la latencia del híbrido. En dinero, $0.001 por respuesta.

## Lo que decimos de "grep is all you need"
Lo que los datos de hoy sostienen: con 10,000 métricas, un agente con grep (sin índice, sin vectores) trajo la definición correcta en 36 de 36 preguntas y una búsqueda de una sola pasada, la mejor, en 71%. Lo que no sostienen: que siempre sea así. Son 36 preguntas, un catálogo sintético y un modelo. La lámina `bucle` presenta el artículo de Hatchery como provocación (blog de un proveedor, benchmarks de conversación, no de text-to-SQL), no como prueba.

## Banco de bloques (si sobra tiempo; en este orden)
1. **El agente con las ocultas, en vivo** (`--golden caso/metrics/hidden_04.jsonl --trace`): ver si repite el 2026-05 de H07. 8 min.
2. **Ataquen el buscador del de al lado**: cada quien escribe dos preguntas difíciles en un `.jsonl` propio y las corre con `--golden`. 15 min.
3. **Cómo evaluaríamos text-to-SQL en un banco**: qué entra al set dorado, quién firma los números. Historia de Carlos. 10 min.
4. **Regularización**: los últimos 20 min para quien se siente atrás; los demás, bloque 2.

## Antes de clase
- [x] Correr `todo en el prompt` 2k (18 de 28) y 10k (no cabe), llenar la tabla y la lámina `meter-todo` (10 dic).
- [ ] Llave de clase con US$15–20 y límite de gasto.
- [ ] Ensayo completo en una máquina limpia con Windows: `git pull`, `uv sync`, `build_index.py`, `score_retrieval.py` con los cuatro buscadores.
- [ ] Mensaje al grupo el jueves: la tarea de casa (`uv sync` + `build_index.py`).
- [ ] Carlos llena su fila en `PREDICCIONES.md` antes de ver esta tabla.

## Fuentes
- Números: corridas de `sesiones/04/lab-rag/` del 9 y 10 dic 2026 (arriba).
- Precios: Haiku 5.5, $0.10 por millón de tokens de entrada y $0.50 de salida (platform.claude.com/docs/en/about-claude/pricing, consultado el 5 dic 2026). Prompts de 100 mil tokens o más: $0.50 y $2.50 (openrouter.ai/api/v1/models, `pricing.overrides` de `anthropic/claude-haiku-5.5`, consultado el 10 dic 2026, y cobro real).
- BM25: Robertson y Zaragoza, "The Probabilistic Relevance Framework: BM25 and Beyond", *Foundations and Trends in Information Retrieval* 3(4), 2009.
- Embeddings: `intfloat/multilingual-e5-small` (Wang et al., "Multilingual E5 Text Embeddings: A Technical Report", 2024).
- Fusión: Cormack, Clarke y Büttcher, "Reciprocal Rank Fusion outperforms Condorcet and individual rank learning methods", SIGIR 2009.
- Provocación: Hatchery, "The bitter lesson for agent memory" (hatchery.build/blog/the-bitter-lesson-for-agent-memory).
