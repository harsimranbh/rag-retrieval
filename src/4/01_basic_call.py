"""Step 1: Verify credentials and make a simple Gemini call."""
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
if not os.getenv('GEMINI_API_KEY'):
    raise SystemExit('Add GEMINI_API_KEY to .env')

with genai.Client() as client:
    response = client.models.generate_content(
        model=os.getenv('GEMINI_MODEL', 'gemini-3.5-flash-lite'),
        contents='Explain an API timeout in one sentence.',
    )
    print(response.text)
