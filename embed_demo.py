### The idea: an embedding turns text into a list of numbers that represents its meaning.
### Texts with similar meanings get similar numbers, even when they use different words.
### That's how the chatbot will match a customer's wording to the bank's legal wording.

from chromadb.utils.embedding_functions import DefaultEmbeddingFunction

embed = DefaultEmbeddingFunction()

sentences = [
   # "What happens if I pay my bill late?",
   "what happens if I reassert a case?",
    "A fee applies when your payment arrives after the due date.",
    "You earn 3% cash back on groceries.",
]
vectors = embed(sentences)
print("Numbers per sentence:", len(vectors[0]))
print("Vectors:", vectors)

def similarity(a, b):
    return sum(x * y for x, y in zip(a, b))

print("Question vs late fee: ", round(similarity(vectors[0], vectors[1]), 2))
print("Question vs cash back:", round(similarity(vectors[0], vectors[2]), 2))