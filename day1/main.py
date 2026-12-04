
import os

from dotenv import load_dotenv
from groq import Groq

# Load environment variables
load_dotenv()

# Initialize the client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

# Define conversation messages
messages = [
    {
        "role": "system",
        "content": (
            "You are CommerceIQ, a helpful e-commerce "
            "customer support assistant. "
            "Be professional, concise and friendly."
        )
    },
    {
        "role": "user",
        "content": "Can I return an order I received 5 days ago?"
    }
]

# Send request to the LLM
response = client.chat.completions.create(
    model="openai/gpt-oss-20b",
    messages=messages,
    temperature=0.2,
    max_completion_tokens=200
)

# Extract the assistant's response
answer = response.choices[0].message.content

print("CommerceIQ Assistant:")
print(answer)

# Display token usage
print("\nToken Usage:")
print(response.usage)