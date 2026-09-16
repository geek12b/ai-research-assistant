from src.retriever import retrieve


query = "What are the limitations and challenges of using artificial intelligence for retinal image analysis?"

results = retrieve(query, n_results=5)

for i in range(len(results["documents"][0])):

    print("\n" + "=" * 80)
    print(f"RESULT {i + 1}")
    print("=" * 80)

    print("SOURCE:", results["metadatas"][0][i]["source"])
    print("PAGE:", results["metadatas"][0][i]["page"])

    print("\nTEXT:")
    print(results["documents"][0][i])
