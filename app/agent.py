
import os
import re
import time

from dotenv import load_dotenv
from google import genai

from app.tools.search import search_web

load_dotenv()

MODEL_NAME = "gemini-3.5-flash-lite"


def validate_citations(answer: str, source_count: int) -> dict:
    """Check whether citation numbers refer to available sources."""

    citations = re.findall(r"\[(\d+)\]", answer)

    used = sorted(set(int(number) for number in citations))

    invalid = [
        number for number in used
        if number < 1 or number > source_count
    ]

    return {
        "used_citations": used,
        "invalid_citations": invalid,
        "valid": len(invalid) == 0
    }


def generate_research_answer(query: str) -> dict:
    """Search the web and generate a cited research answer."""

    total_start = time.perf_counter()

    if not query or not query.strip():
        raise ValueError("Research question cannot be empty.")

    api_key = os.getenv("LLM_API_KEY")

    if not api_key:
        raise ValueError("Gemini API key is missing.")

    # Step 1: Search the web
    search_start = time.perf_counter()

    sources = search_web(query, max_results=5)

    search_time = time.perf_counter() - search_start

    if not sources:
        raise RuntimeError("No search results found.")

    # Step 2: Prepare research context
    research_context = ""

    for index, source in enumerate(sources, start=1):
        research_context += (
            f"\nSource [{index}]\n"
            f"Title: {source['title']}\n"
            f"URL: {source['url']}\n"
            f"Content: {source['content']}\n"
        )

    # Step 3: Prepare Gemini
    client = genai.Client(api_key=api_key)

    prompt = f"""
You are a careful research assistant.

Research question: {query}

Use ONLY the supplied search results as evidence.

Instructions:
1. Answer the actual question directly.
2. Distinguish metaphors, jokes, opinions, and literal research questions.
3. Synthesize relevant information.
4. Add citations using [1], [2], etc.
5. Only cite source numbers provided below.
6. Never invent facts or URLs.
7. Avoid repetition and irrelevant information.
8. If evidence is insufficient, say so.
9. Use clear headings and concise language.

Search results:
{research_context}
"""

    # Step 4: Generate answer with retries
    generation_start = time.perf_counter()

    response = None

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )
            break

        except Exception as error:
            if "503" in str(error) and attempt < 2:
                print(
                    f"Gemini busy. Retrying ({attempt + 1}/3)..."
                )
                time.sleep(2 * (attempt + 1))
            else:
                raise

    if response is None:
        raise RuntimeError("Gemini failed after 3 attempts.")

    generation_time = time.perf_counter() - generation_start

    answer = response.text

    if not answer:
        raise RuntimeError("Gemini returned an empty response.")

    # Step 5: Validate citations
    citation_check = validate_citations(
        answer,
        len(sources)
    )

    total_time = time.perf_counter() - total_start

    # Step 6: Return results
    return {
        "question": query,
        "answer": answer,
        "sources": sources,
        "citation_check": citation_check,
        "metrics": {
            "search_time": round(search_time, 2),
            "generation_time": round(generation_time, 2),
            "total_time": round(total_time, 2),
            "source_count": len(sources)
        }
    }
