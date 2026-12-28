## The idea: for each test question, the script runs your search and checks whether a correct page is among the five results.
## The share it finds is the retrieval hit rate. The AI model isn't used, so it runs in seconds and measures search alone.

"""
Improvements for later, add atleast 20 questions to understand the retrieval performance better.
"""
from questions import QUESTIONS
from search import search

def hit_rate(use_bank, n=5):
    scored = [q for q in QUESTIONS if q["pages"]]
    found = 0
    for q in scored:
        hits = search(q["question"], n=n, bank=q["bank"] if use_bank else None)
        rank = None
        for position, hit in enumerate(hits, start=1):
            if hit["bank"] == q["bank"] and hit["page"] in q["pages"]:
                rank = position
                break
        if rank:
            found += 1
            print("  FOUND at", rank, "|", q["question"])
        else:
            print("  MISSED     |", q["question"])
    print(f"  Hit rate: {found} of {len(scored)} = {found / len(scored):.0%}")

if __name__ == "__main__":
    print("All banks searched:")
    hit_rate(use_bank=False)
    print("Correct bank selected:")
    hit_rate(use_bank=True)