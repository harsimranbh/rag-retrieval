"""Step 4: Record token counts and an explicitly configured cost estimate."""
import json
import os
import time
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()
if not os.getenv('GEMINI_API_KEY'):
    raise SystemExit('Add GEMINI_API_KEY to .env')

model = os.getenv('GEMINI_MODEL', 'gemini-2.5-flash')
input_price = float(os.getenv('GEMINI_INPUT_USD_PER_M', '0'))
output_price = float(os.getenv('GEMINI_OUTPUT_USD_PER_M', '0'))
start = time.monotonic()
with genai.Client(http_options=types.HttpOptions(timeout=15000)) as client:
    response = client.models.generate_content(model=model, contents='Give one tip for debugging Python.')

usage = response.usage_metadata
print("usage metadata from client: \n",usage)
input_tokens = getattr(usage, 'prompt_token_count', None)
output_tokens = getattr(usage, 'candidates_token_count', None)
total_tokens = getattr(usage, 'total_token_count', None)
configured = input_price > 0 and output_price > 0
estimated_usd = ((input_tokens or 0) * input_price + (output_tokens or 0) * output_price) / 1_000_000 if configured and input_tokens is not None and output_tokens is not None else None
record = {'model': model, 'input_tokens': input_tokens, 'output_tokens': output_tokens,
          'total_tokens': total_tokens, 'estimated_usd': estimated_usd,
          'elapsed_seconds': round(time.monotonic() - start, 3)}
with Path('gemini_calls.jsonl').open('a', encoding='utf-8') as file:
    file.write(json.dumps(record) + '\n')
print(response.text)
print('Usage:', json.dumps(record, indent=2))
