from src.retriever import retrieve
from src.llm import generate_answer


def answer_question(query, n_results=3):

    results = retrieve(
        query,
        n_results=n_results
    )

    documents = results["documents"][0]
    metadatas = results["metadatas"][0]

    context_parts = []

    for i, document in enumerate(documents):

        source = metadatas[i]["source"]
        page = metadatas[i]["page"]

        context_parts.append(
            f"[Source: {source}, Page: {page}]\n"
            f"{document}"
        )

    context = "\n\n".join(context_parts)

    prompt = f"""
You are a scientific research assistant.

Answer the user's question using ONLY the information
provided in the context below.

If the context does not contain enough information to
answer the question, say that the information is not
available in the provided papers.

Cite the relevant source and page in your answer.

Context:
{context}

Question:
{query}

Answer:
"""

    answer = generate_answer(prompt)

    return answer, metadatas
