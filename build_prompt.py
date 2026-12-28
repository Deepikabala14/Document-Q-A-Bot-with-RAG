### The idea: the AI model only knows what you send it. 
# So you paste the chunks you found into the message, 
# along with your rules and the question. 
# Your notes call this context injection. 
# Telling the model to answer only from those chunks is grounding. 
# You don't need an AI model for this part.

from search import search

RULES = """You answer questions about bank credit card agreements.
Use only the sources below. Do not use outside knowledge.
After each fact, cite its source like this: [Chase, page 1].
If the sources do not contain the answer, say: "I couldn't find that in the agreements." """

def build_prompt(question, hits):
    sources = ""
    for hit in hits:
        sources += f"[{hit['bank']}, page {hit['page']}]\n{hit['text']}\n\n"
    return f"{RULES}\n\nSOURCES:\n{sources}QUESTION: {question}"

if __name__ == "__main__":
    question = input("Your question: ")
    hits = search(question)
    prompt = build_prompt(question, hits)
    print(prompt)
    print("Characters in prompt:", len(prompt))
