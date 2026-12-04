import os
import json

from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing")

client = Groq(api_key=api_key)
orders = {
    "A1042": {
        "status": "Shipped",
        "amount": 2500,
        "product": "Wireless Headphones"
    },
    "A1043": {
        "status": "Delivered",
        "amount": 1500,
        "product": "Keyboard"
    },
    "A1044": {
        "status": "Processing",
        "amount": 3000,
        "product": "Smart Watch"
    }
}
def get_order(order_id):

    if not isinstance(order_id, str) or not order_id.strip():
        return {"error": "Invalid order ID"}

    order = orders.get(order_id)

    if order is None:
        return {"error": "Order not found"}

    return {
        "order_id": order_id,
        **order
    }
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_order",
            "description": "Retrieve order details using an order ID",
            "parameters": {
                "type": "object",
                "properties": {
                    "order_id": {
                        "type": "string",
                        "description": "The unique order ID"
                    }
                },
                "required": ["order_id"]
            }
        }
    }
]
from pydantic import BaseModel, ConfigDict

class OrderLookupArgs(BaseModel):

    model_config = ConfigDict(
        extra="forbid",
        strict=True
    )

    order_id: str
messages = [
    {
        "role": "system",
        "content": (
            "You are a helpful CommerceIQ customer support assistant. "
            "Use the get_order tool when customers ask about their order. "
            "Only provide order information returned by the tool."
        )
    },
    {
        "role": "user",
        "content": "Where is my order A1042?"
    }
]

response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
    tools=tools,
    tool_choice="auto",
    temperature=0.2,
    max_completion_tokens=300
)
message = response.choices[0].message

if message.tool_calls:

    for tool_call in message.tool_calls:

        function_name = tool_call.function.name

        arguments = json.loads(
            tool_call.function.arguments
        )

        if function_name == "get_order":

            validated_args = OrderLookupArgs.model_validate(
                arguments
            )

            result = get_order(
                validated_args.order_id
            )

            print("Tool Result:")
            print(json.dumps(result, indent=4))
        messages.append(message.model_dump(exclude_none=True))

        messages.append({
            "role": "tool",
            "tool_call_id": tool_call.id,
            "content": json.dumps(result)
        })
    final_response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=messages,
        temperature=0.2,
        max_completion_tokens=300
    )

    print("\nCommerceIQ Response:")
    print(final_response.choices[0].message.content)

else:
    print(message.content)