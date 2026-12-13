# Sesión 05 · LLMs vía copilotos en entornos de datos

Módulo 3 · LLMs vía Copilotos y CLIs para Datos.

- **Para ti:** este README y `lab-models/`. `PLAN.md`, `demo/` y `PREDICCIONES.md` son material del instructor.
- Todo se corre desde la raíz del repo con `uv run`, después de `git pull`.

## Tarea de casa, antes de clase (obligatoria)
Pasaron cuatro semanas desde la sesión 04: actualiza todo en casa, no en clase.
```
git pull
uv sync
uv run sesiones/05/lab-models/build.py
```
Debes ver la lista de modelos (cuatro dicen "vacío") y los tests casi todos en rojo o sin correr. Eso es lo correcto: en clase los pones en verde. Si en lugar de eso ves un error de Python, escríbelo en el chat del grupo antes del sábado.

Y ten un copiloto instalado y con sesión iniciada en VS Code (GitHub Copilot tiene plan gratuito) o en el editor que uses. Si no tienes ninguno, instala la extensión Continue en VS Code y conéctala a tu llave de OpenRouter de la sesión 03.

## Lab · la capa de modelos en verde
```
uv run sesiones/05/lab-models/build.py
uv run sesiones/05/lab-models/build.py --only dim_clientes
uv run sesiones/05/lab-models/build.py --show 10
```
- `lab-models/models/`: un `SELECT` por archivo. Se corren en orden y cada uno queda como tabla con su nombre sin el número (`04_dim_clientes.sql` → `dim_clientes`). Las tablas del caso ya están cargadas como `transacciones` y `clientes`. `01_stg_transacciones.sql` ya está hecho: es el ejemplo de estilo. Tú escribes, con tu copiloto, `02` a `05`; cada archivo dice qué columnas lleva.
- `lab-models/tests/`: 17 tests. Cada uno es un `SELECT` que devuelve las filas que rompen una regla: 0 filas = verde. Salen del set dorado y del catálogo certificado. **No los toques**: cambiar un test para que pase es ajustar la prueba después de ver el resultado.
- La base queda en `lab-models/out/case.duckdb` para que la explores.

**Tu condición** (por tu mes de nacimiento, para repartirnos sin escoger):

| Condición | Meses | Lo que ve tu copiloto |
|---|---|---|
| A | enero a abril | Solo tu instrucción y el archivo del modelo |
| B | mayo a agosto | A + `caso/diccionario.md` y `caso/metrics/core.md` abiertos o adjuntos |
| C | septiembre a diciembre | B + los tests abiertos: "haz que pasen" |

Anota en `lab-models/log.md` la hora de inicio, cuántos tests pasaron con el primer borrador y la hora del primer verde completo. A los 25 minutos pegas en el chat: condición, copiloto, verdes al primer borrador, minutos al verde.

**El test 17** pide un solo "mejor mes por transacciones". Córrelo y explica en tu `log.md` qué encontró y qué harías.

## Entregable · tu capa en verde
1. `models/02` a `05` con los tests 1 a 16 en verde, y el 17 explicado en `log.md`.
2. `log.md` lleno: condición, copiloto y modelo, minutos al verde, sugerencias aceptadas y rechazadas.
3. Un test tuyo, nuevo, en `tests/`, que atrape un error que tu copiloto metió. Deja el error en un comentario.
4. Tres líneas en `log.md`: dónde te aceleró y dónde te frenó. Commit en tu fork.

## Para llevar
- El copiloto escribe; el test decide.
- Un diff que se ve bien no es un diff que está bien.
- Si el mismo escribe el código y el test, nadie revisó nada.
