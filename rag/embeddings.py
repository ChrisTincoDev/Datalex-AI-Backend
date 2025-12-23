from sentence_transformers import SentenceTransformer

# Modelo de embeddings ligero
model = SentenceTransformer('all-MiniLM-L6-v2')

def get_embedding(text: str):
    return model.encode(text)
