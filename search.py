### The idea: your question gets embedded with the same model as the chunks. Chroma then returns the chunks whose vectors are closest. 
### This is the "retrieval" in RAG, and the final answer can only be as good as what it finds. 

import chromadb

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection("agreements")

def search(question, n=5, bank=None): # search for chunks similar to the question, optionally filtered by bank. Top 5 chunks
    where = {"bank": bank} if bank else None
    results = collection.query(query_texts=[question], n_results=n, where=where)
    hits = []
    for text, meta, distance in zip(results["documents"][0], results["metadatas"][0], results["distances"][0]): # iterate over the returned chunks, their metadata, and distances
        hits.append({"text": text, "bank": meta["bank"], "page": meta["page"], "score": 1 - distance})
    return hits

if __name__ == "__main__":
    question = input("Your question: ")
    for hit in search(question, bank="Chase"):
        print()
        print(round(hit["score"], 2), "|", hit["bank"], "| page", hit["page"])
        print(hit["text"][:300])
