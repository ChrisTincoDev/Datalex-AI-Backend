def retrieve_context(vectorstore, query: str, k: int = 3):
    docs = vectorstore.similarity_search(query, k=k)
    return "\n".join(d.page_content for d in docs)
