
import os
import sys
import argparse
from pathlib import Path

import psycopg
from dotenv import load_dotenv
from pgvector import Vector
from pgvector.psycopg import register_vector

# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR))

from day6.main import (
    load_documents,
    prepare_chunks,
    generate_embeddings,
    TEST_QUESTIONS,
    model,
)

load_dotenv(BASE_DIR / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL missing from .env")


# --------------------------------------------------
# 2. DATABASE CONNECTION
# --------------------------------------------------

def get_connection():

    conn = psycopg.connect(DATABASE_URL)

    conn.execute("CREATE EXTENSION IF NOT EXISTS vector;")

    register_vector(conn)

    print("Connected to PostgreSQL.")

    return conn


# --------------------------------------------------
# 3. CREATE TABLE
# --------------------------------------------------

def create_table(conn):

    conn.execute("""
        CREATE TABLE IF NOT EXISTS policy_chunks (
            chunk_id TEXT PRIMARY KEY,
            document_id TEXT,
            title TEXT,
            category TEXT,
            source TEXT,
            chunk_index INTEGER,
            content TEXT,
            embedding VECTOR(384),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)

    conn.commit()

    print("Policy chunks table ready.")


# --------------------------------------------------
# 4. STORE EMBEDDINGS
# --------------------------------------------------

def store_embeddings(conn, chunks, embeddings):

    query = """
        INSERT INTO policy_chunks (
            chunk_id,
            document_id,
            title,
            category,
            source,
            chunk_index,
            content,
            embedding
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        ON CONFLICT (chunk_id)
        DO UPDATE SET
            document_id = EXCLUDED.document_id,
            title = EXCLUDED.title,
            category = EXCLUDED.category,
            source = EXCLUDED.source,
            chunk_index = EXCLUDED.chunk_index,
            content = EXCLUDED.content,
            embedding = EXCLUDED.embedding;
    """

    records = []

    for chunk, embedding in zip(chunks, embeddings):

        records.append((
            chunk["chunk_id"],
            chunk["document_id"],
            chunk["title"],
            chunk["category"],
            chunk["source"],
            chunk["chunk_index"],
            chunk["content"],
            Vector(embedding.tolist())
        ))

    with conn.cursor() as cursor:
        cursor.executemany(query, records)

    conn.commit()

    print(f"Stored {len(records)} embeddings.")


# --------------------------------------------------
# 5. RETRIEVE SIMILAR CHUNKS
# --------------------------------------------------

def retrieve_chunks(conn, question, top_k=3):

    query_embedding = model.encode(
        question,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    query_vector = Vector(query_embedding.tolist())

    query = """
        SELECT
            chunk_id,
            document_id,
            title,
            category,
            content,
            source,
            embedding <=> %s AS distance
        FROM policy_chunks
        ORDER BY embedding <=> %s
        LIMIT %s;
    """

    with conn.cursor() as cursor:

        cursor.execute(
            query,
            (query_vector, query_vector, top_k)
        )

        rows = cursor.fetchall()

    results = []

    for row in rows:

        results.append({
            "chunk_id": row[0],
            "document_id": row[1],
            "title": row[2],
            "category": row[3],
            "content": row[4],
            "source": row[5],
            "similarity": 1 - float(row[6])
        })

    return results


# --------------------------------------------------
# 6. BUILD CONTEXT
# --------------------------------------------------

def build_context(results):

    if not results:
        return "No relevant policy information found."

    context = []

    for result in results:

        context.append(
            f"""
            Source: {result['source']}
            Policy: {result['title']}
            Chunk ID: {result['chunk_id']}
            Content: {result['content']}
            """
        )

    return "\n".join(context)


# --------------------------------------------------
# 7. TEST RETRIEVAL
# --------------------------------------------------

def run_tests(conn):

    for index, question in enumerate(TEST_QUESTIONS, start=1):

        print("\n" + "=" * 65)
        print(f"QUESTION {index}: {question}")
        print("=" * 65)

        results = retrieve_chunks(conn, question, top_k=3)

        if not results:
            print("No relevant chunks found.")
            continue

        for rank, result in enumerate(results, start=1):

            print(f"\nRank: {rank}")
            print(f"Policy: {result['title']}")
            print(f"Chunk ID: {result['chunk_id']}")
            print(f"Similarity: {result['similarity']:.4f}")
            print(f"Content: {result['content']}")
            print(f"Source: {result['source']}")

        print("\n--- RETRIEVED CONTEXT ---")
        print(build_context(results))


# --------------------------------------------------
# 8. MAIN EXECUTION
# --------------------------------------------------

def main():

    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--reindex",
        action="store_true",
        help="Regenerate and replace policy embeddings"
    )

    args = parser.parse_args()

    with get_connection() as conn:

        create_table(conn)

        count = conn.execute(
            "SELECT COUNT(*) FROM policy_chunks"
        ).fetchone()[0]

        if args.reindex or count == 0:

            if args.reindex:
                conn.execute("TRUNCATE TABLE policy_chunks")
                conn.commit()

            policy_file = BASE_DIR / "day5" / "policies.json"

            documents = load_documents(policy_file)

            chunks = prepare_chunks(documents)

            embeddings = generate_embeddings(chunks)

            store_embeddings(conn, chunks, embeddings)

        else:

            print(f"Using {count} existing chunks.")

        run_tests(conn)

    print("\nDay 7 implementation completed!")


if __name__ == "__main__":
    main()
