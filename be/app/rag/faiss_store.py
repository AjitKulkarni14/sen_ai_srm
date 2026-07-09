import faiss
import numpy as np

from app.rag.embedder import generate_embedding


documents = []
index = None


def build_vector_store(chunks):

    global documents
    global index

    documents = chunks

    embeddings = []

    for chunk in chunks:

        vector = generate_embedding(
            chunk["text"]
        )

        embeddings.append(vector)

    embeddings = np.array(
        embeddings,
        dtype="float32"
    )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)


def search(query, k=3):

    query_vector = np.array(
        [generate_embedding(query)],
        dtype="float32"
    )

    distances, indices = index.search(
        query_vector,
        k
    )

    results = []

    for idx in indices[0]:

        results.append(documents[idx])

    return results