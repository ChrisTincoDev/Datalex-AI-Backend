from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
import os

def load_pdf(path: str):
    loader = PyPDFLoader(path)
    docs = loader.load()

    filename = os.path.basename(path)

    # agrega metadata de origen
    for d in docs:
        d.metadata["source"] = filename

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=900,
        chunk_overlap=150,
        separators=["\n\n", "\n", ". ", " ", ""],
    )
    return splitter.split_documents(docs)
