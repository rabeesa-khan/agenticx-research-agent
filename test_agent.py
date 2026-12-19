
from app.agent import generate_research_answer

result = generate_research_answer(
    "What is Agentic AI and how does it work?"
)

print("\n========== RESEARCH ANSWER ==========\n")
print(result["answer"])

print("\n========== SOURCES ==========\n")

for index, source in enumerate(result["sources"], start=1):
    print(f"[{index}] {source['title']}")
    print(source["url"])
    print()