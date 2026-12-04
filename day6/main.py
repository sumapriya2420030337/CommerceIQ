
import json
import re
from pathlib import Path

import numpy as np
from sentence_transformers import SentenceTransformer


# 1. Configuration

BASE_DIR = Path(__file__).resolve().parent.parent

POLICY_FILE = BASE_DIR / "day5" / "policies.json"

MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

CHUNK_SIZE = 80
CHUNK_OVERLAP = 15
TOP_K = 3


# 2. Load embedding model

model = SentenceTransformer(MODEL_NAME)


# 3. Load policy documents

def load_documents(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, dict) and "policies" in data:
        documents = data["policies"]
    elif isinstance(data, list):
        documents = data
    elif isinstance(data, dict):
        documents = [data]
    else:
        raise ValueError("Invalid policy JSON format")

    print(f"Loaded {len(documents)} policy documents.")

    return documents


# 4. Clean document text

def clean_text(text):
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# 5. Split documents into overlapping chunks

def chunk_text(text, chunk_size=CHUNK_SIZE,
               overlap=CHUNK_OVERLAP):

    words = text.split()

    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid chunk size or overlap")

    chunks = []
    start = 0

    while start < len(words):
        end = start + chunk_size

        chunk = " ".join(words[start:end])
        chunks.append(chunk)

        start += chunk_size - overlap

    return chunks


# 6. Prepare chunks and attach metadata

def prepare_chunks(documents):

    all_chunks = []

    for document in documents:

        policy_id = document["policy_id"]
        title = document["title"]
        text = clean_text(document["policy_text"])

        category = document.get("category", "general")

        chunks = chunk_text(text)

        for index, chunk in enumerate(chunks):

            chunk_data = {
                "chunk_id": f"{policy_id}_C{index + 1}",
                "document_id": policy_id,
                "title": title,
                "category": category,
                "source": "policies.json",
                "chunk_index": index,
                "content": chunk
            }

            all_chunks.append(chunk_data)

    print(f"Created {len(all_chunks)} chunks.")

    return all_chunks


# 7. Generate embeddings for all chunks

def generate_embeddings(chunks):

    texts = [
        chunk["content"]
        for chunk in chunks
    ]

    embeddings = model.encode(
        texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    print("Generated embeddings.")
    print("Embedding shape:", embeddings.shape)

    return embeddings


# 8. Semantic retrieval using cosine similarity

def retrieve_chunks(
    query,
    chunks,
    embeddings,
    top_k=TOP_K,
    category=None
):

    if not chunks:
        return []

    # Generate query embedding
    query_embedding = model.encode(
        query,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    # Apply optional metadata filtering
    eligible_indices = [
        index
        for index, chunk in enumerate(chunks)
        if category is None or chunk["category"] == category
    ]

    if not eligible_indices:
        return []

    # Calculate cosine similarity
    scores = embeddings[eligible_indices] @ query_embedding

    # Get top K results
    ranked_positions = np.argsort(scores)[::-1][:top_k]

    results = []

    for position in ranked_positions:

        original_index = eligible_indices[position]

        result = chunks[original_index].copy()
        result["similarity_score"] = float(scores[position])

        results.append(result)

    return results


# 9. Construct context for an LLM

def build_context(results):

    if not results:
        return "No relevant policy information was retrieved."

    context = []

    for index, result in enumerate(results, start=1):

        context.append(
            f"""
            Source {index}: {result['title']}
            Policy ID: {result['document_id']}
            Chunk ID: {result['chunk_id']}
            Category: {result['category']}
            Content: {result['content']}
            """
        )

    return "\n".join(context)


# 10. Test questions

TEST_QUESTIONS = [
    "Can I return a product after 20 days?",
    "How long does a refund take?",
    "What condition should a returned product be in?",
    "Can I return damaged electronic products?",
    "How quickly are orders shipped?",
    "What is the return period?",
    "When will my refund be credited?",
    "Can I return an unused product?",
    "What happens if my order arrives damaged?",
    "What is the company's cancellation policy?"
]


# 11. Run retrieval tests

def run_tests(chunks, embeddings):

    for index, question in enumerate(TEST_QUESTIONS, start=1):

        print("\n" + "=" * 70)
        print(f"QUESTION {index}: {question}")
        print("=" * 70)

        results = retrieve_chunks(
            query=question,
            chunks=chunks,
            embeddings=embeddings,
            top_k=TOP_K
        )

        if not results:
            print("No relevant policy chunks found.")
            continue

        for rank, result in enumerate(results, start=1):

            print(f"\nRank: {rank}")
            print(f"Title: {result['title']}")
            print(f"Chunk ID: {result['chunk_id']}")
            print(f"Category: {result['category']}")
            print(f"Similarity: {result['similarity_score']:.4f}")
            print(f"Content: {result['content']}")

            print(f"Source: {result['source']}")

        # Prepare retrieved context
        context = build_context(results)

        print("\n--- RETRIEVED CONTEXT FOR LLM ---")
        print(context)


# 12. Main execution

def main():

    documents = load_documents(POLICY_FILE)

    chunks = prepare_chunks(documents)

    embeddings = generate_embeddings(chunks)

    run_tests(chunks, embeddings)


if __name__ == "__main__":
    main()
