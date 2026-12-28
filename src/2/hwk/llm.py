import os
from dotenv import load_dotenv
from google import genai
from google.genai.types import HttpOptions

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is not set")

#client = genai.Client(api_key=api_key)
client = genai.Client(http_options=HttpOptions(api_version="v1"))

response_schema = {
    "type": "object",
    "properties": {
        "name": {"type": "string"},
        "price": {"type": "number"},
        "category": {"type": "string"},
        "in_stock": {"type": "boolean"},
    },
    "required": ["name", "price", "category", "in_stock"],
    "additionalProperties": False,
}

BASE_PROMPT = """
Extract product information.

Rules:
1. Return JSON only.
2. No markdown.
3. No explanations.
4. No code blocks.
5. Every field must exist.

Schema:

{{
  "name": "string",
  "price": "number",
  "category": "string",
  "in_stock": "boolean"
}}

Text:

{text}
"""

def call_llm_output_validation(prompt: str) -> str:
    response = client.interactions.create(
        model="gemini-3.5-flash-lite",
        input=BASE_PROMPT.format(text=prompt),
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema_": response_schema,
        },
    )
    return response.output_text