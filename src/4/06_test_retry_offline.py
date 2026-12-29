"""Step 6: Offline simulation of rate limiting; does not call Gemini."""
from unittest.mock import Mock, patch
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from importlib import import_module

retry_module = import_module('03_retry_backoff')

class FakeRateLimit(Exception):
    code = 429

client = Mock()
client.models.generate_content.side_effect = [FakeRateLimit('rate limited'), Mock(text='Recovered!')]
with patch.object(retry_module.errors, 'ClientError', FakeRateLimit), patch.object(retry_module.errors, 'ServerError', FakeRateLimit), patch.object(retry_module.time, 'sleep') as sleep:
    result = retry_module.generate_with_retry(client, 'Test', attempts=3)
assert result.text == 'Recovered!'
assert client.models.generate_content.call_count == 2
assert sleep.call_count == 1
print('PASS: simulated 429 retried once, then succeeded; no API call made.')
