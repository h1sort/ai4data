# Sesión 05 · plan

Clase de 3 horas, sábado 9 de enero de 2027, 11:00 a 14:00 (CDMX). Módulo 3 · LLMs vía Copilotos y CLIs para Datos. Contenido planeado: **2 h 30 con pausa**; quedan ~30 min de holgura y un banco de bloques. Ningún número del comportamiento del copiloto está medido todavía (se mide en el ensayo); los del caso y los del lab sí, y se marcan así.

## La idea de la clase
**El copiloto escribe; el test decide.** Y la segunda frase: **un diff que se ve bien no es un diff que está bien.**

Misma regla que las sesiones 03 y 04: misma tarea, mismos tests, una sola palanca. La palanca de hoy es **qué ve el copiloto**: solo tu instrucción, más el diccionario y el catálogo certificado abiertos, o más los tests abiertos (tests primero). Es el v0 → v1 de la sesión 03 con otra cara: el contexto le gana al modelo, y ahora lo decides tú con las pestañas que tienes abiertas.

Lo que **no** es hoy (para no robarle a las sesiones que siguen):
- Configurar un agente (AGENTS.md, skills, MCP, hooks, permisos): sesión 06. Hoy el humano maneja; el copiloto sugiere. Si alguien usa el modo agente de su copiloto, que lo diga en la tabla del chat, pero no se enseña.
- Llamar modelos desde código: sesión 07.
- Funciones de IA y text-to-SQL del warehouse (ai_query, Genie, Cortex Analyst): sesiones 02 y 08. El asistente del editor SQL de Databricks sí entra: es un copiloto, no un producto de text-to-SQL.
- Ningún demo del curso gratuito (Genie, NYC Taxi, notebooks de la clase 2).

## Lo que viene de la sesión 04 (y del receso)
- **Cuatro semanas sin clase** (12 dic → 9 ene). La apertura pesa más: `recuerda` con tres preguntas de la 04 y una de la 03. Y el entorno se rompe en un mes: `git pull` + `uv sync` + `build.py` son tarea de casa obligatoria, con mensaje al grupo el jueves 7 de enero.
- **El −20.14 de H03** (sesión 04): sin la definición, el modelo escribió el SQL obvio de "días a primera compra" y entregó un número imposible. Hoy reaparece como el momento de la clase: el copiloto escribe ese mismo SQL dentro de `dim_clientes`, el diff se ve bien, y un test lo atrapa. Es el mismo error, ahora dentro de código que se queda.
- **El puente de la 04** (lámina `siguiente`): "La IA escribe el modelo de datos · ¿Qué revisas en su diff? · Tests en verde." Esta sesión cumple esas tres promesas, en ese orden.
- **Reglas que se quedan**: números de la tabla de este plan, no de memoria; predicción antes de medir; una pregunta `¿?` al chat después de cada concepto; llave de clase con saldo y tope (hoy casi no se usa).

## Orden de la clase
| # | Bloque | Láminas | Tipo | Min |
|---|---|---|---|---|
| 1 | Apertura: recuerda (4 preguntas), Módulo 3 en una lámina, hoy | `portada` `recuerda` `modulo3` `hoy` | apertura | 12 |
| 2 | Qué es un copiloto en datos: quién maneja (copiloto vs agente), tres modos (autocompletar, chat, edición), dónde vive (IDE, notebook, editor SQL, proyecto de transformación), qué ve | `quien-maneja` `tres-modos` `donde-vive` `que-ve` | teoría | 13 |
| 3 | Donde el copiloto acelera (demo): traducir DuckDB → Databricks SQL en el editor, y la gráfica mensual en un notebook | `acelera-demo` | demo | 8 |
| 4 | **El diff se ve bien** (demo): `dim_clientes` con el copiloto, predicción en el chat ("¿lo apruebas?"), luego `build.py` | `pide` `diff` `apruebas` `rojo` | demo + predicción | 17 |
| 5 | Qué revisar en un diff de datos y qué test lo atrapa | `revisar` `tests-atrapan` `lo-que-no` | teoría | 12 |
| | pausa | `pausa` | | 10 |
| 6 | **Lab: la capa de modelos en verde**, con la palanca de hoy (cada quien empieza en su condición), tabla en el chat | `capa` `palanca` `lab-capa` `tabla-chat` | **lab** | 40 |
| 7 | El test que escribió el copiloto: le pido tests para su propio código y pasan con el error adentro · mini-lab: tu test que atrapa al copiloto | `sus-tests` `tu-test` | demo + **lab** | 15 |
| 8 | ¿Te hizo más rápido? La predicción del chat contra el reloj del lab · METR 2025 contra GitHub 2023 · cuándo acelera y cuándo frena | `mas-rapido` `dos-estudios` `acelera-frena` | cierre del argumento | 13 |
| 9 | La capa es contexto hecho código · entregable · siguiente (CLIs y agentes) | `contexto-codigo` `entregable` `siguiente` `fuentes` | cierre | 10 |

Total planeado: 150 min. Nunca cortar: `rojo`, `lab-capa`, `sus-tests`, `mas-rapido`. Si hay que recortar: `acelera-demo` se queda en una sola demo (la traducción de dialecto) y `donde-vive` se dice en una frase.

## Las tres demos

### Demo 1 · Donde acelera (bloque 3, 8 min)
- **Editor SQL de Databricks Free Edition** (los alumnos ya tienen la tabla `transacciones` desde la sesión 02): pega la consulta de "Mejor mes · Comercial" del catálogo en DuckDB (`strftime(fecha, '%Y-%m')`) y pide al asistente que la traduzca. Respuesta esperada: `date_format(fecha, 'yyyy-MM')`. Es el trabajo ideal para un copiloto: sintaxis que tú no recuerdas, resultado que tú sí puedes verificar (2026-06 en los dos motores, 131,965.50 con IVA; medido en el CSV).
- **Notebook** (VS Code + Jupyter o notebook de Databricks): "grafica ventas mensuales con IVA, barras". Boilerplate de matplotlib en segundos. Los seis valores para revisar la gráfica están en la tabla de números.
- Frase de cierre: "Cuando tú sabes cuál es la respuesta correcta, el copiloto te ahorra tiempo. Ahora, cuando no."

### Demo 2 · El diff se ve bien (bloque 4, 17 min) · el momento de la clase
La instrucción, igual para todos los ensayos (guardarla en `sesiones/05/demo/pide.md`):
> Crea `models/04_dim_clientes.sql`: una fila por cliente con región, segmento, fecha de alta, número de compras, monto con IVA, fecha de primera compra, días entre el alta y la primera compra, y si es cliente activo.

Lo que el caso tiene escondido (todo medido en los CSV el 12 dic):
1. **3 clientes sin compras** (CLI-0023, CLI-0065, CLI-0087): con `INNER JOIN` la dimensión tiene 117 filas, no 120.
2. **12 transacciones de 5 clientes anteriores a su alta** (CLI-0003, CLI-0004, CLI-0057, CLI-0095, CLI-0112; entre −14 y −98 días): con `MIN(fecha)` sin filtrar, "días a primera compra" sale negativo. Promedio de los 7 clientes dados de alta en 2026: **−20.14** con el SQL obvio, **25.3** con la definición certificada ("primera compra posterior al alta"). Es exactamente el H03 de la sesión 04.
3. **"Activo" tiene dos definiciones** (Finanzas: compró en abril–junio, 97 clientes; Marketing: 3+ compras en el semestre, 90). El copiloto escoge una en silencio, o inventa una tercera.

Guion: muestro el diff (se ve limpio, con CTEs y buenos nombres). Predicción al chat: "¿Lo aprobarías en un code review? ¿Cuántos errores tiene, 0, 1, 2 o 3?". Corro `uv run sesiones/05/lab-models/build.py` y aparecen los rojos. Leemos cada falla: filas que desaparecieron, días negativos, definición no pedida.

**No prometer lo que va a escribir el copiloto.** Es no determinista. En el ensayo se corre 3 veces con cada copiloto y se anota cuántas de las tres trampas cayó (tabla de números). Se congela un diff real del ensayo en `sesiones/05/demo/dim_clientes_copilot.sql`: si en vivo el copiloto lo hace bien, se dice tal cual ("hoy le atinó; en el ensayo falló N de 3") y se muestra el congelado. Una corrida que sale bien no prueba nada, igual que en la sesión 03.

### Demo 3 · El test que escribió el copiloto (bloque 7, 8 min de los 15)
Sobre el `dim_clientes` con errores, le pido: "escribe tests para este modelo". Hipótesis a medir en el ensayo: escribe tests que describen lo que el código hace (conteo = 117, días ≥ −100, únicos) y pasan con el error adentro. Lección: si el mismo que escribe el código escribe el test, nadie revisó nada. Los tests buenos vienen de una fuente independiente: el set dorado y el catálogo certificado, igual que el set oculto. Mini-lab (7 min): cada quien escribe un test que atrape un error que su copiloto metió en el lab y lo pega en el chat.

## Lab · la capa de modelos en verde (bloque 6, 40 min)
Carpeta nueva `sesiones/05/lab-models/`:
- `build.py` (solo DuckDB y biblioteca estándar): corre `models/*.sql` en orden de prefijo, cada archivo un `SELECT` que se materializa como tabla en `lab-models/out/case.duckdb` (ignorado por git); luego corre `tests/*.sql`, donde cada test es un `SELECT` que devuelve las filas que violan la regla (0 filas = pasa). Imprime ✓/✗, filas que fallan y las primeras 5. Misma convención que los tests singulares de dbt, para que se transfiera.
- `models/`: `01_stg_transacciones.sql` viene hecho, como ejemplo de estilo; `02` a `05` traen solo un comentario con su contrato de columnas (`build.py` los marca como vacíos). Los alumnos escriben con su copiloto `02_stg_clientes`, `03_fct_ventas`, `04_dim_clientes`, `05_ventas_mensuales`.
- `tests/`: 17 tests escritos por Carlos desde el set dorado y el catálogo certificado (lista abajo). **No se tocan**: cambiarlos para que pasen es lo mismo que ajustar preguntas después de ver resultados.
- `log.md`: hora de inicio, hora del primer verde completo, sugerencias aceptadas y rechazadas, qué copiloto y qué modelo, en qué condición empezaste.

**La palanca, como experimento del grupo.** Tres condiciones, por mes de nacimiento para repartir sin escoger: enero–abril **A** (solo la instrucción), mayo–agosto **B** (instrucción + `caso/diccionario.md` y `caso/metrics/core.md` abiertos o adjuntos), septiembre–diciembre **C** (B + los tests abiertos: "haz que pasen"). A los 25 minutos, cada quien pega en el chat: condición, copiloto, tests en verde en el primer borrador, minutos al verde completo (o "no llegué"). Lo junto en una hoja en vivo y lo leemos en `mas-rapido`.

**Por qué no dbt en vivo**: una instalación más en clase, en Windows, después de un mes. `build.py` usa la misma forma (un SELECT por archivo, tests que devuelven filas malas). dbt-duckdb queda como opción de tarea si instala limpio en Python 3.14 (verificar en el ensayo).

### Los 17 tests (valores esperados medidos en los CSV el 12 dic)
| # | Test | Atrapa | Esperado |
|---|---|---|---|
| 1 | `stg_transacciones_id_unico` | duplicados | 500 ids únicos |
| 2 | `stg_transacciones_conteo` | filas perdidas o duplicadas | 500 filas |
| 3 | `metodo_valido` | valores fuera de catálogo | TDC, TDD, EFECTIVO, SPEI |
| 4 | `total_es_cantidad_por_precio` | aritmética rota | 0 violaciones |
| 5 | `fechas_en_rango` | fechas imposibles | 2026-01-01 a 2026-06-30 |
| 6 | `stg_clientes_conteo` | | 120 filas |
| 7 | `fct_ventas_una_fila_por_transaccion` | fan-out de un join | 500 filas |
| 8 | `fct_ventas_cliente_existe` | relación rota | 0 huérfanos |
| 9 | `sin_iva_es_total_entre_1_16` | IVA mal aplicado | 0 violaciones |
| 10 | `dim_clientes_conteo` | el INNER JOIN | 120 filas, incluye CLI-0023, CLI-0065, CLI-0087 con 0 compras |
| 11 | `dim_clientes_cliente_unico` | granularidad | 120 únicos |
| 12 | `dias_a_primera_compra_no_negativo` | primera compra antes del alta | 0 negativos |
| 13 | `tiempo_a_primera_compra_certificado` | la definición | 25.3 (no −20.14) |
| 14 | `activos_por_area` | definición escogida en silencio | Finanzas 97, Marketing 90 (dos columnas) |
| 15 | `set_dorado_revenue` | | Finanzas 548,453.45 · Premium con IVA 97,199.00 (S02) · Básico sin IVA 231,812.07 (S07) |
| 16 | `ventas_mensuales_cuadran` | reconciliación | 6 meses, suma 636,206.00 = suma de transacciones |
| 17 | `mejor_mes_operaciones_sin_empate` | empates escondidos | **falla con los datos del caso** (ver abajo) |

Forma de un test (DuckDB):
```sql
-- tests/12_dias_a_primera_compra_no_negativo.sql
-- Pasa si devuelve 0 filas. Definición certificada: primera compra posterior al alta.
SELECT cliente, fecha_alta, primera_compra, dias_a_primera_compra
FROM dim_clientes
WHERE dias_a_primera_compra < 0
```

### Hallazgo para decidir antes de clase: el empate de "Mejor mes · Operaciones"
Medido en el CSV: febrero y mayo de 2026 tienen **95 transacciones cada uno**. El SQL certificado (`ORDER BY COUNT(*) DESC LIMIT 1`) devuelve uno de los dos sin regla de desempate, y la sesión 03 reportó "febrero" para H04. El test 17 lo atrapa. Dos opciones:
- **Usarlo en clase** (recomendado): un minuto en `lo-que-no` o en `sus-tests`. "Este error lo escribí yo, no el copiloto, y un test lo atrapó." Refuerza que los tests revisan a humanos y modelos por igual, y es honesto con lo dicho en la 03.
- **Corregirlo en silencio**: agregar desempate al catálogo y quitar el test 17. Más limpio, pero pierde el mejor ejemplo de la clase de que el problema no es la IA.

## Números
**Una sola tabla.** Todo número en una lámina sale de aquí.

### Medidos en el caso (CSV del repo, 12 dic 2026)
| Dato | Valor |
|---|---|
| Transacciones · clientes · clientes con compras | 500 · 120 · 117 |
| Clientes sin compras | CLI-0023, CLI-0065, CLI-0087 |
| Transacciones antes del alta | 12, de 5 clientes (−14 a −98 días) |
| Clientes dados de alta en 2026 | 7, todos con compra posterior al alta |
| Tiempo a primera compra, alta 2026 | certificado 25.3 días · SQL obvio −20.14 |
| Activos Finanzas · Marketing | 97 · 90 |
| Monto con IVA · revenue sin IVA | 636,206.00 · 548,453.45 |
| Ventas mensuales con IVA (transacciones) | ene 122,111.00 (78) · feb 78,489.00 (95) · mar 74,620.00 (80) · abr 99,546.50 (72) · may 129,474.00 (95) · jun 131,965.50 (80) |

### Por medir en el ensayo (antes del 7 ene)
Con la instrucción de `pide.md`, cada copiloto que se use en clase (mínimo GitHub Copilot en VS Code y el asistente de Databricks), 3 corridas por condición:

| Copiloto · modelo | Condición | Tests en verde, primer borrador (de 17) | Cayó en: INNER JOIN / días negativos / activo silencioso | Vueltas al verde | Minutos |
|---|---|---|---|---|---|
| (por medir) | A · solo instrucción | | | | |
| | B · + diccionario y catálogo | | | | |
| | C · + tests abiertos | | | | |
| Tests que escribe el copiloto para su propio `dim_clientes` | | ¿cuántos pasan con el error adentro? | | | |

Antes de correr: `PREDICCIONES.md` con la fila de Claude y la de Carlos, igual que en la 04. Mi predicción para esa fila: A cae en al menos 2 de 3 trampas en la mayoría de las corridas; B arregla la de "activo" (el diccionario tiene las dos definiciones) pero no siempre la de días negativos; C llega a verde más rápido y es la única que atrapa el INNER JOIN de forma confiable, porque el conteo de 120 está en el test. Y que los tests que escribe para sí mismo pasan con el error.

## Verificado (13 dic 2026, DuckDB 2.0.1)
`uv run sesiones/05/lab-models/build.py --models <carpeta>` con tres juegos de modelos:

| Modelos | Verde | Rojo | Sin correr | Qué falló |
|---|---|---|---|---|
| Como lo recibe el alumno (solo `01`) | 5 | 0 | 12 | los 12 dicen qué modelo falta |
| Solución de referencia (fuera del repo) | 16 | 1 | 0 | 17: febrero y mayo, 95 y 95 |
| `dim_clientes` ingenuo escrito a mano (no es de un copiloto) | 12 | 5 | 0 | 10 (CLI-0023, -0065, -0087 sin fila), 12 (5 clientes, −14 a −98 días), 13 (−20.1 contra 25.3), 14 (Finanzas 56 con "compró en junio", contra 97), 17 |

- Redondear `total_sin_iva` por fila y luego sumar da 548,453.50, no 548,453.45: el test 9 lo deja pasar (tolerancia por fila) y el 15 lo atrapa. Es un error real de copiloto; vale una frase en `revisar` (unidades y redondeo).
- La versión ingenua con `GROUP BY ALL` ni siquiera corre (`date_diff` sobre un agregado): `build.py` lo dice arriba y los tests de `dim_clientes` explican que el modelo no corrió.

## ¿Te hizo más rápido? (bloque 8)
- Antes del lab, pregunta al chat: "¿Cuánto más rápido crees que vas a ir con copiloto que sin él? 0%, 25%, 50%, el doble". Después, el reloj de la tabla. Sin grupo de control no hay comparación honesta; lo que sí hay es la diferencia entre condiciones y la distancia entre lo que creían y lo que midieron.
- **METR (julio 2025)**: ensayo controlado con 16 desarrolladores experimentados en sus propios repos de código abierto, 246 tareas. Con IA tardaron **19% más**; antes esperaban ir 24% más rápido y después creían haber ido 20% más rápido.
- **GitHub / Peng et al. (2023)**: experimento controlado, una tarea nueva y acotada (un servidor HTTP en JavaScript). Con Copilot terminaron **55.8% más rápido**.
- Las dos son verdad. La diferencia es la tarea: nueva, acotada y fácil de verificar (acelera) contra código grande que conoces mejor que el modelo, con reglas que no están escritas (frena). En datos: acelera en dialectos, boilerplate, gráficas, tests repetitivos y documentación; frena en definiciones de negocio, joins sutiles y en revisar código que no entiendes.
- **Verificar las dos citas contra los artículos antes de ponerlas en lámina** (están en Fuentes con su referencia; los números vienen de mi lectura, no de una consulta de hoy). Si METR publicó una actualización en 2026, usar la más reciente y decir cuál.

## Cierre: la capa es contexto hecho código
El −20.14 de la sesión 04 pasó porque la definición no llegó al prompt. En `dim_clientes` con tests, la definición vive en el código y un test la defiende: quien consulte esa tabla (una persona, un dashboard o el agente de la sesión 06) ya no puede equivocarse así. Puente: "Hoy tú manejaste y el copiloto sugirió. La próxima, el agente maneja: le das herramientas sobre esta capa, solo lectura, y lo configuras."

## Entregable · tu capa en verde
1. `models/02` a `05` con los 17 tests en verde (el 17 cuenta como "explicado" si dejas en `log.md` por qué falla y qué harías).
2. `log.md`: condición, copiloto y modelo, minutos al verde, sugerencias aceptadas y rechazadas.
3. Un test tuyo, nuevo, que atrape un error que tu copiloto metió, con el error en un comentario.
4. Tres líneas: dónde te aceleró y dónde te frenó. Commit en tu fork.

## Banco de bloques (si sobra tiempo; en este orden)
1. **Condición cruzada**: quien terminó en A repite `dim_clientes` en C y compara minutos. 10 min.
2. **Revisión en parejas**: intercambian el `dim_clientes` con el de al lado y buscan un error que los tests no atrapen. 10 min.
3. **Historia de banco**: cómo se revisa un cambio de modelo de datos generado con IA antes de producción (Carlos, adopción de Copilot y Devin en Santander, sin datos internos). 8 min.
4. **dbt-duckdb**: el mismo proyecto como proyecto dbt, para quien quiera llevarlo al trabajo. 10 min.

## Antes de clase
- [ ] Decidir: usar o corregir el empate de "Mejor mes · Operaciones".
- [x] Construir `lab-models/` (`build.py`, `01_stg_transacciones.sql`, 17 tests) y correrlo con una solución de referencia, fuera del repo (13 dic: 16 de 17, el 17 falla por el empate; ver Verificado).
- [ ] Copiar la solución de referencia y el `dim_clientes` ingenuo a `AI4DATA/` (no van al repo público).
- [ ] Fila de Carlos en `PREDICCIONES.md` antes del ensayo (la de Claude ya está). Ensayo de las tres condiciones con los copilotos de clase; llenar la tabla; congelar un diff con errores.
- [ ] Revisar los límites vigentes del plan gratuito de GitHub Copilot y que el asistente de Databricks esté disponible en Free Edition; plan B para quien no tenga copiloto: extensión Continue en VS Code con la llave de OpenRouter de la sesión 03 (Haiku 5.5).
- [ ] Verificar METR 2025 y Peng et al. 2023 contra los artículos.
- [ ] Jueves 7 ene, mensaje al grupo: `git pull`, `uv sync`, `uv run sesiones/05/lab-models/build.py` (debe mostrar los tests en rojo, no errores), copiloto instalado y con sesión iniciada.
- [ ] Ensayo completo en Windows limpio.

## Esquema de láminas

Mismo motor que la sesión 04 (`deck/engine.js`, actos en `deck/acts/`). Ids en español; tiempo en segundos como en el campo `time`. La insignia del agente (`agentBadge`) va donde se toca una de las tres palabras. Los números salen de las tablas de arriba; donde dice "(por medir)" la lámina no se termina hasta el ensayo.

### Acto 1 · Apertura (12 min)
| id | Título | time | Contenido | Notas (idea) |
|---|---|---|---|---|
| `portada` | El diff se ve bien | 60 | Subtítulo: "Copilotos en entornos de datos: la IA escribe la capa de modelos y un test decide si está bien." QR repo y láminas (`h1sort.com/ai4data/05`). | Bienvenida tras cuatro semanas. [Dir: git pull, uv sync, build.py; quien vea errores y no tests en rojo, al chat.] |
| `recuerda` | Recuerda | 300 | 4 preguntas al chat, sin abrir láminas viejas: 1) RAG trae ___; SQL trae ___. 2) ¿Por qué salió −20 días en H03? 3) Con el agente, ¿dónde se movió el cuello de botella? 4) (sesión 03) ¿Por qué v3 sacó 100% y luego 83%? | Respuestas después de leer el chat. Cada una regresa hoy: la 2 es el momento de la clase. |
| `modulo3` | Módulo 3 · quién maneja | 120 | Dos columnas: Sesión 05 copilotos (tú manejas, la IA sugiere) · Sesión 06 CLIs y agentes (la IA maneja, tú configuras). Insignia: herramientas → 06. | Por qué este orden: primero aprendes a revisar lo que escribe, luego le das las llaves. |
| `hoy` | Hoy | 240 | Lista numerada de bloques con minutos; el lab resaltado. | La palanca de hoy: qué ve el copiloto. |

### Acto 2 · Qué es un copiloto en datos (13 min)
| id | Título | time | Contenido | Notas |
|---|---|---|---|---|
| `quien-maneja` | Copiloto o agente | 150 | Una línea: el copiloto propone, tú aceptas cada cambio; el agente ejecuta pasos solo. El modo agente de tu copiloto ya es sesión 06. | ¿? al chat: "¿Lo que usas en el trabajo es copiloto o agente?" |
| `tres-modos` | Tres modos | 180 | Autocompletar (la línea siguiente) · chat (preguntas y explicaciones) · edición (un diff sobre tu archivo). Qué revisas en cada uno. | El diff es donde se juega hoy. |
| `donde-vive` | Dónde vive en datos | 150 | Cuatro casillas: IDE (VS Code + Copilot), notebook (Jupyter, Databricks), editor SQL (asistente de Databricks, Snowflake), proyecto de transformación (dbt). | Mismo modelo de fondo; cambia qué contexto ve. |
| `que-ve` | Qué ve el copiloto | 300 | Diagrama: tu instrucción + archivo abierto + pestañas/adjuntos + esquema si el editor está conectado. Lo que no ve: el diccionario que no abriste, la definición de Finanzas, los clientes sin compras. Insignia: contexto → 06. | Es el v0 → v1 de la 03 con otra cara. ¿?: "¿Qué tendría que estar abierto para que no salga −20?" |

### Acto 3 · Donde acelera (8 min)
| id | Título | time | Contenido | Notas |
|---|---|---|---|---|
| `acelera-demo` | Donde acelera | 480 | Demo en vivo: 1) editor SQL de Databricks, traducir `strftime(fecha, '%Y-%m')` → `date_format(fecha, 'yyyy-MM')`, resultado 2026-06 en los dos motores. 2) notebook: gráfica mensual. Pantalla con los 6 valores mensuales para revisar. | "Cuando tú sabes cuál es la respuesta correcta, te ahorra tiempo. Ahora, cuando no." [Dir: si Databricks falla, captura del ensayo en assets/.] |

### Acto 4 · El diff se ve bien (17 min) · nunca cortar `rojo`
| id | Título | time | Contenido | Notas |
|---|---|---|---|---|
| `pide` | Lo que le pido | 120 | La instrucción de `pide.md`, completa, en grande. | Leerla en voz alta. Fíjense en lo que no dice. |
| `diff` | El diff | 300 | Demo en vivo en VS Code; respaldo: `demo/dim_clientes_copilot.sql` congelado del ensayo. | [Dir: mostrar sin comentar errores.] |
| `apruebas` | ¿Lo apruebas? | 120 | `.predict`: ¿lo aprobarías en code review? ¿Cuántos errores: 0, 1, 2 o 3? | Leer 5 respuestas del chat. |
| `rojo` | Rojo | 480 | Salida de `build.py`, tres fallas reveladas por clic: 117 de 120 filas (CLI-0023, -0065, -0087) · días negativos (5 clientes, −14 a −98; promedio −20.14 contra 25.3) · activo con una definición que nadie pidió (97 o 90). Línea final: "En la sesión 04 este error era una respuesta. Hoy es una tabla." | Si en vivo salió bien: decirlo y mostrar el congelado con "falló N de 3 en el ensayo" (por medir). |

### Acto 5 · Qué revisar y qué lo atrapa (12 min)
| id | Título | time | Contenido | Notas |
|---|---|---|---|---|
| `revisar` | Qué revisar en un diff de datos | 240 | Seis preguntas: granularidad (¿una fila por qué?), joins (¿qué filas aparecen o desaparecen?), fechas (rango, antes/después de qué), nulos y ceros, unidades (¿con o sin IVA?), definición (¿de qué área?). | ¿?: "¿Cuál de las seis habría atrapado el INNER JOIN?" |
| `tests-atrapan` | Qué test lo atrapa | 240 | Tabla: pregunta de revisión → test (único y conteo; relación; rango; aceptados; expresión; valor del set dorado). Muestra un test SQL de 4 líneas. | Un test es una revisión que se repite sola en cada cambio. |
| `lo-que-no` | Lo que ningún test decide | 240 | "¿Activo según quién?" lo decide una persona con dueño de la métrica (sesión 11). El test solo defiende la decisión ya tomada. Opcional (si se decide usarlo): el empate de febrero y mayo, 95 y 95, que un test atrapó en el catálogo certificado. | Este error lo escribí yo, no el copiloto. |
| `pausa` | Pausa | 600 | 10 minutos; en pantalla el comando del lab. | |

### Acto 6 · Lab: la capa en verde (40 min) · nunca cortar `lab-capa`
| id | Título | time | Contenido | Notas |
|---|---|---|---|---|
| `capa` | La capa de modelos | 180 | Diagrama: `transacciones`, `clientes` → `stg_*` → `fct_ventas`, `dim_clientes` → `ventas_mensuales`; 17 tests colgados de cada uno. | Uno ya está hecho (`01_stg_transacciones`) para ver el estilo. |
| `palanca` | La palanca de hoy | 180 | Tres condiciones por mes de nacimiento: A ene–abr solo instrucción · B may–ago + diccionario y catálogo · C sep–dic + tests abiertos. Predicción al chat: "¿Qué condición llega primero a verde?" | Los tests no se tocan. |
| `lab-capa` | Lab | 1500 | Comandos: `uv run sesiones/05/lab-models/build.py` · `--only 04` · `--show 12`. Lo que se anota en `log.md`. Temporizador. | [Dir: recorrer el chat; a los 20 min, aviso de 5.] |
| `tabla-chat` | Su tabla | 540 | Formato a pegar: condición · copiloto · verdes al primer borrador · minutos. Hoja en vivo proyectada. | Leer: ¿ganó C? ¿cuántos no llegaron y en qué test se atoraron? |

### Acto 7 · El test que escribió el copiloto (15 min) · nunca cortar `sus-tests`
| id | Título | time | Contenido | Notas |
|---|---|---|---|---|
| `sus-tests` | Sus propios tests | 480 | Demo: "escribe tests para este modelo" sobre el `dim_clientes` con errores. Resultado del ensayo (por medir): cuántos pasan con el error adentro. Frase: "Si el mismo escribe el código y el test, nadie revisó nada." Insignia: evaluaciones → 09. | Es el set oculto otra vez: el test tiene que venir de alguien que no vio el código. |
| `tu-test` | Tu test | 420 | Mini-lab: un test que atrape un error de tu copiloto en el lab; pégalo en el chat con el error. | Leer 3 en voz alta. |

### Acto 8 · ¿Te hizo más rápido? (13 min) · nunca cortar `mas-rapido`
| id | Título | time | Contenido | Notas |
|---|---|---|---|---|
| `mas-rapido` | ¿Te hizo más rápido? | 300 | Dos números del grupo: lo que predijeron antes del lab y los minutos por condición de su tabla. | Sin grupo de control no sabemos cuánto más rápido; sí sabemos qué condición ayudó. |
| `dos-estudios` | Dos estudios, dos respuestas | 240 | METR 2025: 19% más lentos, y creían 20% más rápidos (16 desarrolladores, sus propios repos). GitHub 2023: 55.8% más rápidos (tarea nueva y acotada). Citas verificadas antes de clase. | La diferencia es la tarea, no la herramienta. |
| `acelera-frena` | Cuándo acelera, cuándo frena | 240 | Dos columnas. Acelera: dialectos, boilerplate, gráficas, tests repetitivos, documentación. Frena: definiciones de negocio, joins sutiles, código que no entiendes, repos grandes que conoces mejor que él. | Mi regla: si no sabes cómo se ve la respuesta correcta, el copiloto no te ahorra tiempo, te lo presta. |

### Acto 9 · Cierre (10 min)
| id | Título | time | Contenido | Notas |
|---|---|---|---|---|
| `contexto-codigo` | La capa es contexto hecho código | 180 | Antes (04): la definición tenía que llegar al prompt o salía −20.14. Hoy: vive en `dim_clientes` y un test la defiende. Quien consulte esa tabla ya no se equivoca así. | Puente al agente: le daremos esta capa, no las tablas crudas. |
| `entregable` | Entregable · tu capa en verde | 240 | 4 puntos del entregable. | |
| `siguiente` | Lo que sigue | 120 | Sesión 06 · CLIs y agentes. El cambio: el agente maneja · La pregunta: ¿qué puede ejecutar sin pedirte permiso? · La medida: el set dorado contestado solo con sus herramientas. Insignia: herramientas → 06. | |
| `fuentes` | Fuentes | 60 | Caso y fecha de cálculo; sesión 04; METR 2025; Peng et al. 2023; dbt data tests. | |

Suma: 9,000 s = 150 min.

## Fuentes
- Caso: `caso/transacciones.csv`, `caso/clientes.csv`, `caso/metrics/core.md` (Tiempo a primera compra · Marketing; Cliente activo · Finanzas y · Marketing; Mejor mes · Operaciones), `caso/set_dorado_03.jsonl` (S02, S07, S08, S10). Recalculados el 12 dic 2026.
- Sesión 04: `sesiones/04/PLAN.md` (H03, −20.14 y 25.3; lámina `siguiente`).
- METR, "Measuring the Impact of Early-2025 AI on Experienced Open-Source Developer Productivity", julio 2025 (arXiv 2507.09089). Verificar.
- Peng, Kalliamvakou, Cihon y Demirer, "The Impact of AI on Developer Productivity: Evidence from GitHub Copilot", 2023 (arXiv 2302.06590). Verificar.
- dbt, tests singulares (data tests que devuelven filas que fallan): docs.getdbt.com. Verificar la página vigente.
