"""Step 3: Retry temporary failures with exponential backoff and jitter."""
import os
import random
import time
from dotenv import load_dotenv
from google import genai
from google.genai import errors, types

load_dotenv()
RETRYABLE = {408, 429, 500, 502, 503, 504}

def generate_with_retry(client, prompt, attempts=4):
    for attempt in range(1, attempts + 1):
        try:
            return client.models.generate_content(
                model=os.getenv('GEMINI_MODEL', 'gemini-2.5-flash'),
                contents=prompt,
            )
        except (errors.ClientError, errors.ServerError) as exc:
            code = getattr(exc, 'code', None)
            if code not in RETRYABLE or attempt == attempts:
                raise
            delay = min(12, 2 ** (attempt - 1)) * random.uniform(0.5, 1.0)
            print(f'HTTP {code}: attempt {attempt}/{attempts}; sleeping {delay:.2f}s')
            time.sleep(delay)

if __name__ == '__main__':
    if not os.getenv('GEMINI_API_KEY'):
        raise SystemExit('Add GEMINI_API_KEY to .env')
    with genai.Client(http_options=types.HttpOptions(timeout=15000)) as client:
        print(generate_with_retry(client, 'Explain HTTP 429 in one sentence.').text)
