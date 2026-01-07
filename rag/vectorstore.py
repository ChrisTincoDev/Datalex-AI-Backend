import os
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from rag.loader import load_pdf

VECTOR_DIR = "vectorstores"

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def create_vectorstore_from_pdf(pdf_path: str, store_name: str):
    docs = load_pdf(pdf_path)
    path = f"{VECTOR_DIR}/{store_name}"

    if os.path.exists(path):
        vectorstore = FAISS.load_local(
            path,
            embeddings,
            allow_dangerous_deserialization=True
        )
        vectorstore.add_documents(docs)
    else:
        vectorstore = FAISS.from_documents(docs, embeddings)

    if not os.path.exists(VECTOR_DIR):
        os.makedirs(VECTOR_DIR)

    vectorstore.save_local(path)
    return vectorstore

def load_vectorstore(store_name: str):
    path = os.path.join(VECTOR_DIR, store_name)
    if not os.path.exists(path):
        return None
    return FAISS.load_local(path, embeddings, allow_dangerous_deserialization=True)

def load_all_documents(store_name: str):
    vectorstore = load_vectorstore(store_name)
    if vectorstore is None:
        return []
    return vectorstore.docstore._dict.valuee()