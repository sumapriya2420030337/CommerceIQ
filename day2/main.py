from dotenv import load_dotenv
import os
from typing import Literal
from pydantic import BaseModel, ConfigDict
import os
import json
from groq import Groq

load_dotenv("../.env")

api_key = os.getenv("GROQ_API_KEY")
class CustomerQuery(BaseModel):
    model_config = ConfigDict(extra="forbid", strict=True)

    intent: Literal[
        "refund_request",
        "return_request",
        "order_status",
        "product_complaint",
        "other"
    ]

    sentiment: Literal[
        "positive",
        "negative",
        "neutral"
    ]

    priority: Literal[
        "low",
        "medium",
        "high"
    ]

    requires_human_approval: bool

customer_query_schema = {
    "type": "object",
    "properties": {
        "intent": {
            "type": "string",
            "enum": [
                "refund_request",
                "return_request",
                "order_status",
                "product_complaint",
                "other"
            ]
        },
        "sentiment": {
            "type": "string",
            "enum": [
                "positive",
                "negative",
                "neutral"
            ]
        },
        "priority": {
            "type": "string",
            "enum": [
                "low",
                "medium",
                "high"
            ]
        },
        "requires_human_approval": {
            "type": "boolean"
        }
    },
    "required": [
        "intent",
        "sentiment",
        "priority",
        "requires_human_approval"
    ],
    "additionalProperties": False
}
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    raise ValueError("GROQ_API_KEY is missing from .env")

client = Groq(api_key=api_key)
customer_message = (
    "Where is my order? "
    "It was supposed to arrive yesterday."

)
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",

    messages=[
        {
            "role": "system",
            "content": "You are a customer-support query classifier."
        },
        {
            "role": "user",
            "content": customer_message
        }
    ],

    response_format={
        "type": "json_schema",
        "json_schema": {
            "name": "customer_query",
            "strict": True,
            "schema": customer_query_schema
        }
    },

    temperature=0.2,
    max_completion_tokens=300
)
raw_output = response.choices[0].message.content
data = json.loads(raw_output)
result = CustomerQuery.model_validate(data)
print(result.model_dump_json(indent=4))