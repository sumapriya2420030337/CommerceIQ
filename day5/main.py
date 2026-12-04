
import json
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


# ---------------------------------------
# STEP 1: LOAD THE EMBEDDING MODEL
# ---------------------------------------

print("Loading embedding model...")

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

print("Embedding model loaded successfully!")


# ---------------------------------------
# STEP 2: LOAD POLICY DOCUMENTS
# ---------------------------------------

BASE_DIR = Path(__file__).resolve().parent
POLICY_FILE = BASE_DIR / "policies.json"

with open(POLICY_FILE, "r", encoding="utf-8") as file:
    policies = json.load(file)

print(f"Loaded {len(policies)} policies.")


# ---------------------------------------
# STEP 3: EXTRACT POLICY TEXT
# ---------------------------------------

policy_texts = [
    policy["policy_text"]
    for policy in policies
]


# ---------------------------------------
# STEP 4: GENERATE POLICY EMBEDDINGS
# ---------------------------------------

print("Generating policy embeddings...")

policy_embeddings = model.encode(
    policy_texts,
    normalize_embeddings=True
)

print("Policy embeddings generated.")

print("Embedding shape:", policy_embeddings.shape)


# ---------------------------------------
# STEP 5: SEMANTIC SEARCH FUNCTION
# ---------------------------------------

def semantic_search(query, top_k=3):

    # Convert customer query into an embedding
    query_embedding = model.encode(
        query,
        normalize_embeddings=True
    )

    # Calculate cosine similarity scores
    scores = np.dot(
        policy_embeddings,
        query_embedding
    )

    # Get indices of top matching policies
    top_indices = np.argsort(scores)[::-1][:top_k]

    results = []

    for index in top_indices:

        result = {
            "policy_id": policies[index]["policy_id"],
            "title": policies[index]["title"],
            "policy_text": policies[index]["policy_text"],
            "similarity_score": float(scores[index])
        }

        results.append(result)

    return results


# ---------------------------------------
# STEP 6: TEST SEMANTIC SEARCH
# ---------------------------------------

if __name__ == "__main__":

    query = "I received a broken product. Can I get a replacement?"

    print("\nCustomer Query:")
    print(query)

    results = semantic_search(query, top_k=3)

    print("\nTop Matching Policies:")

    for result in results:

        print("\n----------------------------")
        print("Policy ID:", result["policy_id"])
        print("Title:", result["title"])
        print("Policy:", result["policy_text"])
        print("Similarity:", round(result["similarity_score"], 4))
