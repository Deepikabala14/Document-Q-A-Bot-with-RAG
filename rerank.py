from flashrank import Ranker, RerankRequest
from questions import QUESTIONS
from search import search

ranker = Ranker(model_name="ms-marco-MiniLM-L-12-v2", cache_dir="models")

def search_reranked(question, n=5, bank=None, candidates=20):
    hits = search(question, n=candidates, bank=bank)
    request = RerankRequest(query=question, passages=hits)
    return ranker.rerank(request)[:n]

def hit_rate(search_function, use_bank):
    scored = [q for q in QUESTIONS if q["pages"]]
    found = 0
    missed = []
    for q in scored:
        hits = search_function(q["question"], bank=q["bank"] if use_bank else None)
        if any(h["bank"] == q["bank"] and h["page"] in q["pages"] for h in hits):
            found += 1
        else:
            missed.append(q["question"])
    print(f"{found} of {len(scored)}")
    for question in missed:
        print("   missed:", question)

if __name__ == "__main__":
    for use_bank in [False, True]:
        print("Correct bank selected:" if use_bank else "All banks searched:")
        print("  Search only:", end=" ")
        hit_rate(search, use_bank)
        print("  With reranker:", end=" ")
        hit_rate(search_reranked, use_bank)


"""
example of a reranker return 
[
    {
        "text": "The agreement says ...",
        "bank": "Chase",
        "page": 4,
        "score": 0.94
    },
    {
        "text": "Another relevant section ...",
        "bank": "Chase",
        "page": 9,
        "score": 0.71
    }
]
"""