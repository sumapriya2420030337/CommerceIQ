
import os
import sys
from pathlib import Path

from dotenv import load_dotenv
from groq import Groq

# --------------------------------------------------
# 1. PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR))

load_dotenv(BASE_DIR / ".env")

from day7.main import (
    get_connection,
    retrieve_chunks,
    build_context,
)

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    raise ValueError("GROQ_API_KEY missing from .env")

client = Groq(api_key=GROQ_API_KEY)

MODEL = "openai/gpt-oss-20b"


# --------------------------------------------------
# 2. PROMPT BUILDER
# --------------------------------------------------

def build_prompt(question, context):

    return f"""
You are CommerceIQ, an e-commerce customer support
and policy assistant.

Answer the user's question using ONLY the policy
information provided in the context.

Instructions:
1. Give accurate and clear answers.
2. Do not invent policy information.
3. If the context does not contain the answer,
   clearly say that the information is unavailable.
4. Do not make assumptions.
5. Keep the response concise and helpful.

Retrieved Policy Context:

{context}

User Question:
{question}

Provide your answer:
"""


# --------------------------------------------------
# 3. GROQ RESPONSE GENERATION
# --------------------------------------------------

def generate_answer(question, context):

    prompt = build_prompt(question, context)

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a reliable e-commerce policy "
                    "assistant. Never invent policy details."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2
    )

    return response.choices[0].message.content


# --------------------------------------------------
# 4. COMPLETE RAG PIPELINE
# --------------------------------------------------

def answer_question(question):

    print("\n" + "=" * 65)
    print("USER QUESTION")
    print("=" * 65)

    print(question)

    # Step A: Retrieve relevant policy chunks

    with get_connection() as conn:

        results = retrieve_chunks(
            conn,
            question,
            top_k=3
        )

    if not results:

        print("\nNo relevant policies found.")
        return

    # Step B: Display retrieved information

    print("\n--- RETRIEVED POLICIES ---")

    for index, result in enumerate(results, start=1):

        print(f"\nRank: {index}")
        print(f"Policy: {result['title']}")
        print(f"Chunk ID: {result['chunk_id']}")
        print(f"Similarity: {result['similarity']:.4f}")
        print(f"Content: {result['content']}")

    # Step C: Build context

    context = build_context(results)

    print("\n--- CONTEXT SENT TO GROQ ---")
    print(context)

    # Step D: Generate grounded answer

    print("\n--- GROQ GENERATING RESPONSE ---")

    answer = generate_answer(
        question,
        context
    )

    # Step E: Display final answer

    print("\n" + "=" * 65)
    print("COMMERCEIQ AI RESPONSE")
    print("=" * 65)

    print(answer)

    # Step F: Display source references

    print("\n--- SOURCES ---")

    for result in results:

        print(
            f"- {result['title']} "
            f"({result['chunk_id']})"
        )

    print("\n" + "=" * 65)


# --------------------------------------------------
# 5. INTERACTIVE QUESTION LOOP
# --------------------------------------------------

def main():

    print("\nWELCOME TO COMMERCEIQ AI POLICY ASSISTANT")

    print("Ask questions about e-commerce policies.")

    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:

            print("\nThank you for using CommerceIQ!")

            break

        if not question:

            print("Please enter a question.")

            continue

        try:

            answer_question(question)

        except Exception as error:

            print(f"\nError: {error}")


if __name__ == "__main__":
    main()
