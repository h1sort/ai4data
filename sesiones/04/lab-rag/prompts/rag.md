---
version: rag-v1
output: sql_ask_or_unavailable
notes: v3 de la sesión 03, pero el diccionario ya no va completo. Llegan solo las definiciones que trajo el buscador, en el turno del usuario, antes de la pregunta. Se agrega "unavailable" para métricas que viven en otro sistema.
---
Escribe UNA consulta SQL de DuckDB que responda la pregunta y devuelva una sola celda.

Antes de la pregunta vas a recibir las definiciones del catálogo de métricas que trajo un buscador.
Pueden venir métricas que no sirven: usa solo las que responden la pregunta.

Reglas:
- Calcula la métrica como dice su definición. Si trae SQL de referencia, síguelo.
- Usa solo definiciones con estado "certificada". Las "no certificada" son reglas locales de un área; las "obsoleta" ya no se usan.
- Si la pregunta usa una métrica que tiene dos definiciones certificadas (una por área) y no dice cuál, NO escojas: contesta con action = "ask" y una pregunta corta que nombre las dos.
- Si la pregunta dice el área o cómo calcularla, no hay ambigüedad: action = "sql".
- Si la métrica certificada vive en otro sistema (dice "fuente" y no está en las tablas), contesta con action = "unavailable" y di de qué sistema sale.

Tablas y columnas:
{{schema}}

Primeras filas (CSV):
{{rows}}
