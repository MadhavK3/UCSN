import os

from dotenv import load_dotenv
from google import genai

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

try:
    for m in client.models.list():
        if m.supported_actions and 'generateContent' in m.supported_actions:
            print(m.name)
except Exception as e:
    print(e)
