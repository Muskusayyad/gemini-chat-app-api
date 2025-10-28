import os
from dotenv import load_dotenv
from google import genai

load_dotenv()
API_KEY = os.getenv("GEMINI_API_KEY")
model = "gemini-2.5-flash"

client = genai.Client(api_key=API_KEY)

def get_gemini_response(prompt: str) -> str:
    try:
        chat = client.chats.create(model=model)
        response = chat.send_message(prompt)
        return response.text
    except Exception as e:
        return f"Error: {e}"
