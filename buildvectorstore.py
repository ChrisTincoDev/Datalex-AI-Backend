import os
from rag.vectorstore import VECTOR_DIR
from rag.loader import load_pdf
from langchain_community.vectorstores import FAISS
from rag.vectorstore import embeddings

DATA_DIR = "data"
STORE_NAME = "soltrak"

def build():
    all_docs = []
    for fname in os.listdir(DATA_DIR):
        if fname.lower().endswith(".pdf"):
            path = os.path.join(DATA_DIR, fname)
            all_docs.extend(load_pdf(path))

    vs = FAISS.from_documents(all_docs, embeddings)

    os.makedirs(VECTOR_DIR, exist_ok=True)
    vs.save_local(f"{VECTOR_DIR}/{STORE_NAME}")
    print("✅ Vectorstore construido:", STORE_NAME, "chunks:", len(all_docs))

if __name__ == "__main__":
    build()
