### The idea: embedding 1,125 chunks takes a while, so you do it once and save the results.
### Chroma keeps each chunk's text, vector and labels together in a folder on your PC.

import chromadb
from load_pages import load_pages
from chunk_pages import chunk_pages


chunks = chunk_pages(load_pages())

client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_or_create_collection("agreements", configuration={"hnsw": {"space": "cosine"}})



collection.upsert(
    ids=[f"chunk-{i}" for i in range(len(chunks))], # each chunk gets a unique ID
    documents=[c["text"] for c in chunks], # store the text of each chunk
    metadatas=[{"bank": c["bank"], "file": c["file"], "page": c["page"]} for c in chunks], # store metadata for each chunk
)
print("Chunks stored:", collection.count())

"""
# Example structure of a stored chunk in the Chroma collection
 {
    "id": "chunk-500",
    "document": "Text from this section of the agreement...",
    "metadata": {
        "bank": "Chase",
        "file": "agreement.pdf",
        "page": 12
    },
    "embedding": [0.12, -0.03, ...]
}
"""


sample = collection.get(ids=["chunk-500"])
print(sample["metadatas"][0])
print(sample["documents"][0][:200])