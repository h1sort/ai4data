# Predicciones · sesión 04

Escritas el 9 de diciembre de 2026, **antes de correr cualquier buscador**, con las 28
preguntas de `caso/metrics/questions_04.jsonl` ya fijas. Si el resultado no coincide, se
reporta tal cual. Ajustar preguntas o catálogo después de ver los números para que gane
alguien sería hacer lo que la sesión 03 llamó cherry picking.

Medida: **acierto de recuperación @5**, la pregunta cuenta si las métricas esperadas
(las dos, si es ambigua) están entre las 5 que trae el buscador.

## Claude (quien construyó el lab)

| Buscador | 2k exactas | 2k paráfrasis | 2k ambiguas | 2k total | 10k total |
|---|---|---|---|---|---|
| BM25 | 85% | 35% | 60% | 60% | 50% |
| Embeddings | 65% | 70% | 40% | 63% | 55% |
| Híbrido | 85% | 70% | 60% | 75% | 65% |
| Agente con grep | 90% | 75% | 80% | 82% | 80% |

Por qué:
- **BM25** gana cuando la pregunta trae la palabra del catálogo (PLD, ARPU, NPS) y pierde
  cuando no ("billetes y monedas" no aparece en ninguna definición).
- **Embeddings** al revés: entienden la paráfrasis, pero confunden vecinos que dicen casi
  lo mismo ("Cliente activo 90 días · Cobranza" contra el certificado).
- **Las ambiguas** son difíciles para todos: hay que traer *dos* definiciones certificadas
  entre decenas de variantes no certificadas que usan la misma palabra.
- **De 2k a 10k** casi todo lo que crece son cortes ("Venta con IVA · Norte · TDC · Mayo"):
  ruido de palabras para BM25 y de vecinos para embeddings.
- **El agente** busca varias veces y lee; apuesto a que gana en acierto y pierde en latencia
  y costo, y que es el que menos cae a 10k.

## Carlos

| Buscador | 2k total | 10k total |
|---|---|---|
| BM25 | | |
| Embeddings | | |
| Híbrido | | |
| Agente con grep | | |

## La sala (el sábado, antes de correr)
Se votan en el chat y se anotan aquí.
