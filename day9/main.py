
import os
import sys
import re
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
# 2. MOCK ORDER DATABASE
# --------------------------------------------------

ORDERS = {
    "A1042": {
        "order_id": "A1042",
        "product": "Wireless Mouse",
        "status": "Shipped",
        "courier": "BlueDart",
        "tracking_id": "BD12345",
        "estimated_delivery": "2026-12-02"
    },

    "A1043": {
        "order_id": "A1043",
        "product": "Keyboard",
        "status": "Processing",
        "courier": "Not assigned",
        "tracking_id": "Not available",
        "estimated_delivery": "Not available"
    }
}


# --------------------------------------------------
# 3. INTENT CLASSIFICATION
# --------------------------------------------------


def classify_intent(question):

    text = question.lower()

    order_keywords = [
        "order status",
        "status of order",
        "where is my order",
        "track order",
        "track my order",
        "delivery status",
        "shipment",
        "shipped",
        "tracking"
    ]

    policy_keywords = [
        "return",
        "refund",
        "damaged",
        "replacement",
        "packaging",
        "return window"
    ]

    if any(word in text for word in order_keywords):
        return "order_status"

    if any(word in text for word in policy_keywords):
        return "policy_question"

    return "unknown"


# --------------------------------------------------
# 4. EXTRACT ORDER ID
# --------------------------------------------------

def extract_order_id(question):

    match = re.search(
        r"\bA\d{4}\b",
        question.upper()
    )

    return match.group(0) if match else None


# --------------------------------------------------
# 5. ORDER LOOKUP TOOL
# --------------------------------------------------

def get_order(order_id):

    print("\n[TOOL] Executing get_order()")

    if not order_id:
        return {
            "success": False,
            "message": "Order ID is required."
        }

    order = ORDERS.get(order_id)

    if not order:
        return {
            "success": False,
            "message": "Order not found."
        }

    return {
        "success": True,
        "data": order
    }


# --------------------------------------------------
# 6. RETRIEVE POLICY CONTEXT
# --------------------------------------------------

def retrieve_policy(question):

    print("\n[RETRIEVAL] Searching policy database...")

    with get_connection() as conn:

        results = retrieve_chunks(
            conn,
            question,
            top_k=3
        )

    if not results:
        return "", []

    context = build_context(results)

    return context, results


# --------------------------------------------------
# 7. AGENT STATE
# --------------------------------------------------

def create_state(question):

    return {
        "question": question,
        "intent": None,
        "order_id": None,
        "retrieved_context": "",
        "tool_result": None,
        "answer": "",
        "sources": []
    }


# --------------------------------------------------
# 8. RESPONSE GENERATION
# --------------------------------------------------

def generate_response(state):

    prompt = f"""
You are CommerceIQ, an e-commerce support assistant.

Answer using only the information provided below.

Customer Question:
{state['question']}

Retrieved Policy Context:
{state['retrieved_context'] or "No policy information retrieved."}

Order Tool Result:
{state['tool_result'] or "No order information available."}

Rules:
1. Never invent order details.
2. Never invent policy information.
3. If an order is not found, clearly say so.
4. If information is missing, ask the customer for it.
5. Do not claim a refund has been executed.
6. Give a clear and concise answer.

Generate the response:
"""

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a reliable e-commerce support assistant."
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
# 9. BOUNDED AGENT WORKFLOW
# --------------------------------------------------

def run_agent(question):

    state = create_state(question)

    print("\n" + "=" * 60)
    print("COMMERCEIQ AGENT WORKFLOW")
    print("=" * 60)

    print("\n[STEP 1] Classifying intent...")

    state["intent"] = classify_intent(question)

    print("Intent:", state["intent"])

    # Order status workflow

    if state["intent"] == "order_status":

        print("\n[STEP 2] Retrieving tracking policy...")

        state["retrieved_context"], state["sources"] = (
            retrieve_policy("order tracking shipment delivery status")
        )

        print("\n[STEP 3] Calling order lookup tool...")

        state["order_id"] = extract_order_id(question)

        state["tool_result"] = get_order(
            state["order_id"]
        )

    # Policy question workflow

    elif state["intent"] == "policy_question":

        print("\n[STEP 2] Retrieving relevant policies...")

        state["retrieved_context"], state["sources"] = (
            retrieve_policy(question)
        )

        print("\n[STEP 3] No order tool required.")

    # Unsupported request

    else:

        state["answer"] = (
            "I can help with order-status and "
            "return or refund policy questions. "
            "Please ask a related question."
        )

        return state

    # Final response

    print("\n[STEP 4] Generating response...")

    state["answer"] = generate_response(state)

    print("\n" + "=" * 60)
    print("COMMERCEIQ AGENT RESPONSE")
    print("=" * 60)

    print(state["answer"])

    if state["sources"]:

        print("\nSources:")

        for source in state["sources"]:
            print(
                f"- {source['title']} "
                f"({source['chunk_id']})"
            )

    return state


# --------------------------------------------------
# 10. INTERACTIVE APPLICATION
# --------------------------------------------------

def main():

    print("\nWELCOME TO COMMERCEIQ AI AGENT")

    print("Ask about order status or store policies.")

    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        try:
            run_agent(question)

        except Exception as error:
            print(f"\nWorkflow error: {error}")


if __name__ == "__main__":
    main()
