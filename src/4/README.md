# Session 4: Gemini Reliability Lab (run in order)

Each numbered script stands alone. Steps 1–5 make live Gemini requests; Step 6 is an offline test.

## Setup once
```bash
uv init --bare
uv add google-genai python-dotenv
cp .env.example .env
```
Edit `.env` and set `GEMINI_API_KEY` to your real key. Never commit `.env`.

## Step 1: Basic call
```bash
uv run python 01_basic_call.py
```
Review: `load_dotenv`, `genai.Client`, `generate_content`, `response.text`. Expected: a one-sentence answer.

## Step 2: Timeout
```bash
uv run python 02_timeout.py
```
Review: `HttpOptions(timeout=15000)` in milliseconds. Expected: a short explanation. The timeout is per request, not an end-to-end deadline.

## Step 3: Exponential backoff and rate limits
```bash
uv run python 03_retry_backoff.py
```
Review: the `RETRYABLE` status set, `attempts`, capped exponential delay, and jitter. Expected: normal answer, with retry messages only if a temporary error occurs. A normal successful call will NOT demonstrate retry behavior; use Step 6 for that.

## Step 4: Tokens and cost
```bash
uv run python 04_token_cost_logging.py
```
Review: `response.usage_metadata`, JSONL append, cost formula. Expected: token counts and `estimated_usd: null` until you configure prices. Set `GEMINI_INPUT_USD_PER_M` and `GEMINI_OUTPUT_USD_PER_M` from the **current official Gemini pricing page** for your model, tier and usage. This simplified estimate excludes other token categories and charges.

## Step 5: Combine everything
```bash
uv run python 05_complete.py
```
Review: bounded retries, request timeout, JSONL log per attempt. Note: this complete script uses zero-price placeholders and labels whether pricing was configured; do not treat zero as actual free usage. For precise reporting, adapt it to preserve null when prices are not configured, as in Step 4.

## Step 6: Prove the retry path offline
```bash
uv run python 06_test_retry_offline.py
```
Expected: `PASS: simulated 429 retried once, then succeeded; no API call made.`

## Practice questions
1. Why not retry HTTP 401 or 400?
2. What happens after all four attempts fail?
3. Why add jitter to exponential backoff?
4. Why can token cost be only an estimate?
5. Why avoid logging raw prompts and API keys?

## References
- https://googleapis.github.io/python-genai/
- https://ai.google.dev/gemini-api/docs/rate-limits
- https://ai.google.dev/gemini-api/docs/pricing
