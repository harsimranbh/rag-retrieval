"""Step 2: Configure a request timeout (milliseconds)."""
import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
if not os.getenv('GEMINI_API_KEY'):
    raise SystemExit('Add GEMINI_API_KEY to .env')

# Timeout is for each request, not the total time across retries.
with genai.Client(http_options=types.HttpOptions(timeout=15000)) as client:
    response = client.models.generate_content(
        model=os.getenv('GEMINI_MODEL', 'gemini-2.5-flash'),
        contents='What is exponential backoff?',
    )
    print(response.text)
