import re
import numpy as np
from chromadb.utils.embedding_functions import DefaultEmbeddingFunction
from chunk_pages import chunk_pages
from load_pages import load_pages
from questions import QUESTIONS

# Create the embedding tool used to turn text into number-vectors.
# Similar text should have vectors that point in similar directions.
embed = DefaultEmbeddingFunction()


def semantic_chunks(pages, threshold=0.3, max_size=1000):
    # Build chunks by grouping sentences that are semantically similar.
    chunks = []

    for page in pages:
        # Split this page's text into sentences and ignore blank pieces.
        sentences = [
            s for s in re.split(r"(?<=[.!?])\s+", page["text"])
            if s.strip()
        ]

        # Turn each sentence into a vector so we can compare its meaning
        # with the sentence next to it.
        vectors = embed(sentences)

        # Start a chunk with the first sentence.
        current = sentences[0]

        # Compare each sentence with the one immediately before it.
        for i in range(1, len(sentences)):
            similar = np.dot(vectors[i - 1], vectors[i]) >= threshold

            # If the sentences are similar and the chunk stays small enough,
            # add this sentence to the current chunk.
            if similar and len(current) + len(sentences[i]) < max_size:
                current += " " + sentences[i]
            else:
                # Otherwise, finish the current chunk and start another one.
                chunks.append({
                    "bank": page["bank"],
                    "page": page["page"],
                    "text": current
                })
                current = sentences[i]

        # Save the last chunk from this page.
        chunks.append({
            "bank": page["bank"],
            "page": page["page"],
            "text": current
        })

    return chunks


def hit_rate(chunks, chunk_vectors, use_bank, n=5):
    # Only evaluate questions that have known answer pages.
    scored = [q for q in QUESTIONS if q["pages"]]

    # Turn each test question into a vector.
    question_vectors = np.array(embed([q["question"] for q in scored]))

    found = 0

    # Check each question against all chunk vectors.
    for q, vector in zip(scored, question_vectors):
        # Rank chunks from most similar to least similar to this question.
        order = np.argsort(-(chunk_vectors @ vector))

        # Get the ranked chunks. If use_bank is True, only keep chunks
        # from the bank associated with this question.
        ranked = [
            chunks[i] for i in order
            if not use_bank or chunks[i]["bank"] == q["bank"]
        ]

        # Count this question as found if one of the top n chunks
        # comes from the correct bank and a known answer page.
        if any(
            c["bank"] == q["bank"] and c["page"] in q["pages"]
            for c in ranked[:n]
        ):
            found += 1

    # Return how many questions were found out of the questions tested.
    return f"{found} of {len(scored)}"


if __name__ == "__main__":
    # Load the document pages.
    pages = load_pages()

    # Create chunks in three different ways so their search performance
    # can be compared.
    methods = {
        "Fixed": chunk_pages(pages, overlap=0),
        "Overlapping": chunk_pages(pages, overlap=200),
        "Semantic": semantic_chunks(pages),
    }

    # Test each chunking method.
    for name, chunks in methods.items():
        # Calculate the average chunk length in characters.
        average = sum(len(c["text"]) for c in chunks) // len(chunks)
        print(name, "| chunks:", len(chunks), "| average size:", average)

        # Turn every chunk into a vector for similarity comparisons.
        vectors = np.array(embed([c["text"] for c in chunks]))

        # Report how often the correct page appears in the top results,
        # searching across all banks.
        print("   all banks:", hit_rate(chunks, vectors, use_bank=False))

        # Report the same measure, but search only within the right bank.
        print("   correct bank:", hit_rate(chunks, vectors, use_bank=True))