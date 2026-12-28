import json

from pydantic import ValidationError

from schemas import Person
from llm import call_llm

BASE_PROMPT = """
Extract person information.

Rules:
1. Return JSON only.
2. No markdown.
3. No explanations.
4. No code blocks.
5. Every field must exist.

Schema:

{{
  "name": "string",
  "email": "string",
  "company": "string",
  "location": "string"
}}

Text:

{text}
"""

def extract_person(text: str):

    prompt = BASE_PROMPT.format(text=text)

    response = call_llm(prompt)

    response = response.strip()
    if response.startswith("```"):
        lines = response.splitlines()
        response = "\n".join(lines[1:-1])

    data = json.loads(response)

    person = Person.model_validate(data)

    return person

def extract_person1(text: str, max_retries=3):

    prompt = BASE_PROMPT.format(text=text)

    for attempt in range(max_retries):

        response = call_llm(prompt)

        try:

            data = json.loads(response)

            person = Person.model_validate(data)

            return person

        except Exception as e:

            print(
                f"Attempt {attempt+1} failed:"
                f"\n{e}"
            )

            prompt = f"""
            Your previous response failed validation.

            Error:
            {str(e)}

            Original text:

            {text}

            Return ONLY valid JSON.
            """

    raise ValueError(
        "Extraction failed after retries."
    )