from rag.query import query_rag

STORE_NAME = "soltrak"
QUESTION = "¿Qué tipos de usuarios usarán el sistema?"

def main():
    context = query_rag(QUESTION, STORE_NAME)

    print("\n--- CONTEXTO RAG ---\n")
    print(context)

if __name__ == "__main__":
    main()
