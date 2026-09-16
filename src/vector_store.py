import chromadb


DB_PATH = "./chroma_db"

client = chromadb.PersistentClient(path=DB_PATH)

collection = client.get_or_create_collection(
    name="research_papers"
)


def add_chunks(chunks, embeddings):
    ids = []
    documents = []
    metadatas = []

    for i, (chunk, embedding) in enumerate(zip(chunks, embeddings)):

        ids.append(
            f"{chunk['source']}_page{chunk['page']}_chunk{i}"
        )

        documents.append(chunk["text"])

        metadatas.append({
            "source": chunk["source"],
            "page": chunk["page"]
        })

    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings.tolist(),
        metadatas=metadatas
    )


def clear_collection():
    global collection

    client.delete_collection(
        name="research_papers"
    )

    collection = client.get_or_create_collection(
        name="research_papers"
    )
