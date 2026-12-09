"""Tu buscador. Gánale al BM25 base sin tocar las preguntas ni el catálogo.

Corre:  uv run sesiones/04/lab-rag/score_retrieval.py --retriever mine --size 2k --trace
y compáralo con:  ... --retriever bm25 --size 2k

Viene igual al BM25 base. Ideas para mejorarlo (una a la vez, y mide cada una):
1. Plurales: "reactivados" no encuentra "reactivado". Recorta la s o el es final de cada palabra.
2. Estado: las "obsoleta" nunca son la respuesta. ¿Y si las bajas o las quitas?
3. Sinónimos: "billetes y monedas" no aparece en ningún lado. Agrega palabras a la pregunta
   ("efectivo") antes de buscar. Cuidado: si escribes justo las que el set necesita, eso es
   ajustarse a la prueba. Que sean sinónimos que pondrías para cualquier pregunta.
4. Mezcla: si ya tienes el índice de embeddings, combínalo con search.hybrid.
Al final, córrelo también con --golden caso/metrics/hidden_04.jsonl (preguntas que no viste).
"""
import search


def build(catalog, texts):
    """Recibe el catálogo y el texto de cada métrica. Devuelve una función (pregunta, k) -> índices."""
    bm = search.BM25(texts)

    def find(question, k):
        return bm.search(question, k)

    return find
