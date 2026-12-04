import json
import re
import uuid

from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
# ---------------------------------------
# 1. APPLICATION SETUP
# ---------------------------------------

app = FastAPI(title="CommerceIQ Conversation API")

DATA_FILE = Path(__file__).parent / "conversations.json"

conversations = {}


def load_conversations():

    global conversations

    if DATA_FILE.exists():

        try:
            with open(DATA_FILE, "r", encoding="utf-8") as file:
                conversations = json.load(file)

        except (json.JSONDecodeError, OSError):
            conversations = {}

    else:
        conversations = {}

    if not isinstance(conversations, dict):
        conversations = {}

def save_conversations():

    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(
            conversations,
            file,
            indent=4
        )


load_conversations()
# ---------------------------------------
# 2. MOCK ORDER DATABASE
# ---------------------------------------

orders = {
    "A1042": {
        "product": "Wireless Mouse",
        "status": "Shipped",
        "courier": "BlueDart",
        "tracking_id": "BD12345"
    },

    "A1043": {
        "product": "Keyboard",
        "status": "Processing",
        "courier": None,
        "tracking_id": None
    }
}
# ---------------------------------------
# 3. ORDER ID EXTRACTION
# ---------------------------------------

def extract_order_id(message: str):

    match = re.search(
        r"\bA\d{4}\b",
        message.upper()
    )

    return match.group() if match else None
# ---------------------------------------
# 4. CREATE CONVERSATION
# ---------------------------------------

def create_conversation():

    conversation_id = str(uuid.uuid4())[:8]

    conversations[conversation_id] = {

        "conversation_id": conversation_id,

        "history": [],

        "state": {
            "intent": None,
            "order_id": None,
            "awaiting_order_id": False,
            "tool_result": None
        }
    }

    save_conversations()

    return conversation_id
# ---------------------------------------
# 5. INTENT CLASSIFICATION
# ---------------------------------------

def classify_intent(message: str):

    text = message.lower()

    order_keywords = [
        "where",
        "track",
        "tracking",
        "status",
        "delivery",
        "shipped"
    ]

    return_keywords = [
        "return",
        "refund",
        "money back"
    ]

    if any(word in text for word in return_keywords):
        return "return_request"

    if any(word in text for word in order_keywords):
        return "order_status"

    if "courier" in text or "tracking id" in text:
        return "order_details"

    return "unknown"
# ---------------------------------------
# 6. ORDER LOOKUP TOOL
# ---------------------------------------

def get_order(order_id: str):

    order = orders.get(order_id)

    if not order:
        return None

    return {
        "order_id": order_id,
        "product": order["product"],
        "status": order["status"],
        "courier": order["courier"],
        "tracking_id": order["tracking_id"]
    }
# ---------------------------------------
# 7. PROCESS CUSTOMER MESSAGE
# ---------------------------------------

def process_message(conversation_id: str, message: str):

    if conversation_id not in conversations:
        raise ValueError("Conversation not found")

    conversation = conversations[conversation_id]

    state = conversation["state"]

    history = conversation["history"]

    history.append({
        "role": "user",
        "content": message
    })

    order_id = extract_order_id(message)

    # -----------------------------------
    # CASE 1: CUSTOMER PROVIDES ORDER ID
    # -----------------------------------

    if state["awaiting_order_id"] and order_id:

        intent = state["intent"]

        state["order_id"] = order_id
        state["awaiting_order_id"] = False

    else:

        intent = classify_intent(message)

        if order_id:
            state["order_id"] = order_id

        if intent != "unknown":
            state["intent"] = intent

    # -----------------------------------
    # CASE 2: ORDER STATUS REQUEST
    # -----------------------------------

    if intent == "order_status":

        if not state["order_id"]:

            state["awaiting_order_id"] = True

            answer = "Please provide your order ID."

        else:

            result = get_order(state["order_id"])

            if not result:

                answer = "Sorry, the order was not found."

            else:

                state["tool_result"] = result

                answer = (
                    f"Your order {result['order_id']} "
                    f"containing {result['product']} "
                    f"is currently {result['status']}."
                )

    # -----------------------------------
    # CASE 3: RETURN REQUEST
    # -----------------------------------

    elif intent == "return_request":

        if not state["order_id"]:

            state["awaiting_order_id"] = True

            answer = (
                "Sure! Please provide your order ID "
                "so I can check return eligibility."
            )

        else:

            answer = (
                f"I have received your return request "
                f"for order {state['order_id']}. "
                "A refund eligibility check is required."
            )

    # -----------------------------------
    # CASE 4: FOLLOW-UP QUESTIONS
    # -----------------------------------

    elif intent == "order_details":

        result = state["tool_result"]

        if not result:

            answer = "Please provide your order ID first."

        elif "courier" in message.lower():

            answer = (
                f"Your order is being delivered through "
                f"{result['courier'] or 'a courier not yet assigned'}."
            )

        else:

            answer = (
                f"Your tracking ID is "
                f"{result['tracking_id'] or 'not yet available'}."
            )

    # -----------------------------------
    # CASE 5: UNKNOWN REQUEST
    # -----------------------------------

    else:

        answer = (
            "I can help you with order tracking, "
            "return requests and refund-related questions."
        )

    # -----------------------------------
    # SAVE ASSISTANT RESPONSE
    # -----------------------------------

    history.append({
        "role": "assistant",
        "content": answer
    })

    save_conversations()

    return {
        "conversation_id": conversation_id,
        "response": answer,
        "state": state,
        "history": history
    }
# ---------------------------------------
# 8. REQUEST MODEL
# ---------------------------------------

class ChatRequest(BaseModel):

    message: str

    conversation_id: str | None = None


# ---------------------------------------
# 9. CHAT API
# ---------------------------------------

@app.post("/chat")
def chat(request: ChatRequest):

    if not request.message.strip():
        raise HTTPException(
            status_code=400,
            detail="Message cannot be empty"
        )

    conversation_id = request.conversation_id

    if not conversation_id:

        conversation_id = create_conversation()

    elif conversation_id not in conversations:

        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    try:

        return process_message(
            conversation_id,
            request.message.strip()
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


# ---------------------------------------
# 10. GET CONVERSATION HISTORY
# ---------------------------------------

@app.get("/conversations/{conversation_id}")
def get_conversation(conversation_id: str):

    conversation = conversations.get(conversation_id)

    if not conversation:

        raise HTTPException(
            status_code=404,
            detail="Conversation not found"
        )

    return conversation


# ---------------------------------------
# 11. LIST CONVERSATIONS
# ---------------------------------------

@app.get("/conversations")
def list_conversations():

    return {
        "total": len(conversations),
        "conversations": list(conversations.keys())
    }
if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)