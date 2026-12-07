
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

# Task 1: Knowledge base and embedding generation

knowledge_base = [
    "You can reset your password using the Forgot Password option.",
    "Billing invoices are available in your account dashboard.",
    "You can update your personal information in account settings.",
    "If you cannot log in, check your username and password.",
    "Contact customer support to permanently delete your account.",
    "Refunds are processed within 5 to 7 business days.",
    "You can update your payment method in billing settings.",
    "Enable two-factor authentication to secure your account.",
    "You can cancel your subscription from the subscription page.",
    "Contact customer support if your account is locked."
]

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(knowledge_base)
embeddings = np.array(embeddings, dtype=np.float32)

print("Embedding matrix shape:", embeddings.shape)


# Task 2: Build FAISS index

faiss.normalize_L2(embeddings)

index = faiss.IndexFlatL2(384)
index.add(embeddings)

print("Total vectors stored:", index.ntotal)


# Task 3: Semantic search

def semantic_search(query):
    query_vector = model.encode([query])
    query_vector = np.array(query_vector, dtype=np.float32)

    faiss.normalize_L2(query_vector)

    distances, indices = index.search(query_vector, k=3)

    print("\nRank | Score | Matched Sentence")
    print("-" * 80)

    for i in range(3):
        score = 1 - distances[0][i] / 2
        sentence = knowledge_base[indices[0][i]]

        print(f"{i+1} | {score:.4f} | {sentence}")


# Test with three different queries

test_queries = [
    "I forgot my password",
    "Where can I find my invoices?",
    "How do I cancel my membership?"
]

print("\nTesting Semantic Search")

for query in test_queries:
    print("\nQuery:", query)
    semantic_search(query)


# Task 4: Interactive CLI

print("\nWelcome to the Semantic Search Engine")
print("Type 'exit' to quit.")

while True:
    query = input("\nEnter your query: ").strip()

    if query.lower() == "exit":
        print("Thank you!")
        break

    if not query:
        continue

    semantic_search(query)

