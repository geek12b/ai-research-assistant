from src.vector_store import collection
from src.embeddings import create_embeddings


def retrieve(query, n_results=3):

    query_embedding = create_embeddings([query])[0]

    results = collection.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=n_results
    )

    return results
