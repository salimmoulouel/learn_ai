import os

from dotenv import load_dotenv
from litellm import completion

# The client gets the API key from the environment variable `OPENAI_API_KEY`.
load_dotenv()
api_key = os.environ.get("OPENAI_API_KEY")


# Define a helper function to handle the interaction with the Gemini model.
def generate_response(messages: str) -> str:
    """Call LLM to get response"""
    # Request the model to generate content based on the provided prompt string.
    response = completion(
        model="openai/gpt-4o",
        messages=messages,
        max_tokens=1024,
    )
    return response.choices[0].message.content


messages = [
    {
        "role": "system",
        "content": "You are an expert software engineer that prefers functional programming.",
    },
    {
        "role": "user",
        "content": "Write a function to swap the keys and values in a dictionary.",
    },
    {
        "role": "user",
        "content": "explain how agentics works.",
    },
]

response = generate_response(messages)
print(response)
