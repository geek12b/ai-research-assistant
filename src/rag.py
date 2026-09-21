from src.retriever import retrieve
from src.llm import generate_answer


def answer_question(query, n_results=5):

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
	    f"[SOURCE {i + 1}]\n"
	    f"Source ID: S.{i + 1}\n"
	    f"Paper: {source}\n"
	    f"Page: {page}\n"
	    f"Text: {document}"
	)

    context = "\n\n".join(context_parts)

    prompt = f"""
You are a scientific research assistant.

Answer the user's question using ONLY the information
provided in the sources below.

STRICT RULES:

1. Do not use outside knowledge.
2. Do not make claims that are not supported by the sources.
3. Every important factual claim must have a citation.
4. Cite each claim using the paper filename and page number.
5. Use this exact citation format:
   [S.1, p.2]
6. Only cite papers and pages that actually appear in the sources.
7. Do not invent citations.
8. If the sources do not contain enough information,
   explicitly say that the information is not available
   in the provided papers.

Sources:
{context}

Question:
{query}

Answer:
"""

    answer = generate_answer(prompt)

    return answer, metadatas
