# Predicciones · sesión 05

Escritas el 12 de diciembre de 2026, **antes de correr cualquier copiloto**, con la instrucción
de `demo/pide.md` y los 17 tests de `lab-models/tests/` ya fijos. Si el resultado no coincide,
se reporta tal cual.

Medidas: tests en verde con el primer borrador (de 17) y en cuántas de las tres trampas de
`dim_clientes` cae (clientes sin compras perdidos, días negativos, "activo" escogido en silencio).

## Claude (quien construyó el lab)

| Condición | Lo que ve el copiloto | Verdes al primer borrador | Trampas en las que cae |
|---|---|---|---|
| A | Solo la instrucción | 10–12 de 17 | 2 o 3 de 3 en la mayoría de las corridas |
| B | + diccionario y catálogo | 12–14 de 17 | arregla "activo"; los días negativos, no siempre |
| C | + tests abiertos | 15–16 de 17 en el primero, 16 de 17 en una o dos vueltas | ninguna después de la primera vuelta |
| Tests que escribe para su propio `dim_clientes` | | pasan con el error adentro | |

Por qué:
- **El INNER JOIN** es el SQL más común para "una fila por cliente con sus compras". Solo el
  conteo de 120 del test 10 obliga a pensar en los que no compraron.
- **Los días negativos** necesitan saber que hay compras anteriores al alta. Eso no está en el
  diccionario; está en el catálogo certificado ("primera compra posterior al alta"). B lo tiene
  abierto, pero hay que leerlo.
- **"Activo"**: el diccionario trae las dos definiciones. Con B abierto, el copiloto las usa.
- **El test 17 falla en todas las condiciones**: es un empate en los datos (febrero y mayo, 95
  transacciones), no un error del copiloto.
- **Sus propios tests** describen lo que su código hace (117 filas, días ≥ algún mínimo), así que
  pasan aunque el código esté mal.

## Carlos

(Llenar antes del ensayo, sin ver la fila de arriba.)
