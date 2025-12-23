from rag.vectorstore import load_vectorstore
from rag.intent_classifier import is_structural_list

STORE_NAME = "soltrak"

# PDFs autorizados
ALLOWED_SOURCES = {
    "empresa": ["EMPRESA SOLTRAK.pdf"],
    "estructura": ["AREAS SOLTRAK.pdf"],
    "personas": ["NOMBRES-TABLA.pdf"],
}

MAX_DISTANCE = 1.3


def extract_all_gerencias(vectorstore) -> str:
    """
    Extrae TODAS las gerencias desde AREAS SOLTRAK.pdf
    sin usar similitud (lectura directa del contenido).
    """
    gerencias = set()

    for doc in vectorstore.docstore._dict.values():
        source = doc.metadata.get("source", "")
        if source != "AREAS SOLTRAK.pdf":
            continue

        for line in doc.page_content.splitlines():
            line = line.strip()
            if line.startswith("GERENCIA DE"):
                gerencias.add(line)

    if not gerencias:
        return ""

    # Ordenar para salida limpia
    gerencias = sorted(gerencias)

    return "\n".join(f"- {g}" for g in gerencias)


def query_rag(question: str, k: int = 6) -> str:
    vectorstore = load_vectorstore(STORE_NAME)

    if vectorstore is None:
        return ""

    # 🔹 1. Preguntas estructurales (listas completas)
    if is_structural_list(question):
        context = extract_all_gerencias(vectorstore)
        return context

    # 🔹 2. Búsqueda normal por similitud
    results = vectorstore.similarity_search_with_score(question, k=k)

    filtered_docs = []

    for doc, score in results:
        source = doc.metadata.get("source", "")

        # Filtro por distancia
        if score > MAX_DISTANCE:
            continue

        # Filtro por fuente autorizada
        if source not in (
            ALLOWED_SOURCES["empresa"]
            + ALLOWED_SOURCES["estructura"]
            + ALLOWED_SOURCES["personas"]
        ):
            continue

        filtered_docs.append((doc, score))

    if not filtered_docs:
        return ""

    # Ordenar por mejor score
    filtered_docs.sort(key=lambda x: x[1])

    # Construir contexto final
    context = "\n\n".join(
        doc.page_content for doc, _ in filtered_docs[:3]
    )

    return context
