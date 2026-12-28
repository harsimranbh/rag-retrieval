from dotenv import load_dotenv
import os

load_dotenv()

print("Environment loaded")

api_key = os.getenv("OPENAI_API_KEY")

if api_key:
    print("API key found")
else:
    print("Missing API key")
