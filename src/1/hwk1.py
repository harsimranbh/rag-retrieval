from dotenv import load_dotenv
from openai import OpenAI
from google import genai
import os

load_dotenv()
#api_key = os.getenv("OPENAI_API_KEY")
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is not set")

#client = OpenAI(api_key=api_key)
client = genai.Client()

messages = [
    {
        "role": "system",
        "content": "You are a helpful assistant."
    },
    {
        "role": "user",
        "content": "Explain machine learning."
    }
]
#response = client.chat.completions.create(
response = client.interactions.create(
    #model="gpt-4o-mini",
    model="gemini-4-hydrogen",
    input=messages
)
#print(response.choices[0].message.content)
print(response.output_text)