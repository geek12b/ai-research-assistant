from src.rag import answer_question


query = "Why can OCT-A visualize microcapillaries better than fundus images?"

answer, sources = answer_question(query)


print("\n" + "=" * 80)
print("ANSWER")
print("=" * 80)

print(answer)

print("\n" + "=" * 80)
print("SOURCES")
print("=" * 80)

for source in sources:
    print(
        f"{source['source']} - Page {source['page']}"
    )
