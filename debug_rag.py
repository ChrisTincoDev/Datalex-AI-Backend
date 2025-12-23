from rag.vectorstore import load_vectorstore

vs = load_vectorstore("soltrak")

results = vs.similarity_search_with_score("Hablame de Soltrak", k=10)

for doc, score in results:
    print("SCORE:", score)
    print("SOURCE:", doc.metadata.get("source"))
    print(doc.page_content[:200])
    print("-" * 50)