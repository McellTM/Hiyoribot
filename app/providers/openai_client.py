import os
from dotenv import load_dotenv
from openai import OpenAI


load_dotenv() # loads .env into environment


client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL_CHAT = os.getenv("MODEL_CHAT", "gpt-4o-mini")