from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Vector DB (in memory for now)
dimension = 384
index = faiss.IndexFlatL2(dimension)

# Store text chunks
documents = []


def create_embedding(text):

    embedding = model.encode([text])

    return embedding


def store_embedding(text):

    embedding = create_embedding(text)

    index.add(np.array(embedding))

    documents.append(text)


def search_similar(query, top_k=3):

    query_embedding = model.encode([query])

    distances, indices = index.search(np.array(query_embedding), top_k)

    results = []

    for i in indices[0]:
        if i < len(documents):
            results.append(documents[i])

    return results