from rag.vectorstore import create_vectorstore_from_pdf, load_vectorstore

PDF_PATH = "data/SOLTRAK.pdf"   # cambia esto a una ruta real
STORE_NAME = "soltrak"

def main():
    # 1) Crear (solo si no existe)
    vs = load_vectorstore(STORE_NAME)
    if vs is None:
        print("Creando vectorstore...")
        vs = create_vectorstore_from_pdf(PDF_PATH, STORE_NAME)
        print("Vectorstore creado ✅")
    else:
        print("Vectorstore cargado ✅")

    # 2) Buscar
    query = "¿Quién es responsable de almacén?"
    docs = vs.similarity_search(query, k=3)

    print("\n--- TOP CHUNKS ---")
    for i, d in enumerate(docs, 1):
        print(f"\n[{i}] {d.page_content[:500]}")

if __name__ == "__main__":
    main()
