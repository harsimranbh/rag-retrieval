from dotenv import load_dotenv
from google import genai
import os

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise RuntimeError("GEMINI_API_KEY is not set")

client = genai.Client()

response1 = client.interactions.create(
    #model="gemini-4-hydrogen",
    model="gemini-2.5-flash-lite",
    input="You are a helpful assistant. Explain machine learning."
    #stream=True
)
print(response1.output_text)

###### The below can be used for streaming reponses
#for event in response1:
#    print(event)
