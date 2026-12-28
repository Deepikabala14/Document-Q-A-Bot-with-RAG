### Provides user the answer for the question asked based on the chunks returned, rules defined.

import ollama
# from search import search # replacing with below
from rerank import search_reranked
from build_prompt import build_prompt

MODEL = "gemma3:4b"

def answer(question, bank=None):
    hits = search_reranked(question, bank=bank)
    prompt = build_prompt(question, hits)
    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0, "num_ctx": 4096},
    )
    return response["message"]["content"], hits

if __name__ == "__main__":
    question = input("Your question: ")
    bank = input("Bank (press Enter for all): ") or None
    print("Thinking...")
    text, hits = answer(question, bank)
    print()
    print(text)
    print()
    print("Sources given to the model:")
    for hit in hits:
        print("-", hit["bank"], "page", hit["page"])