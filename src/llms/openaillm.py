import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq 
from pydantic import SecretStr

load_dotenv()

class GroqLLM: # You can rename this class to GroqLLM if you update references in app.py
    def __init__(self):
        load_dotenv()
        # Groq key is fetched from environment
        self.groq_api_key = os.getenv("GROQ_API_KEY") or ""

    def get_llm(self):
        try:
            # Using llama-3.3-70b-versatile for high performance
            # or use llama3-8b-8192 for even faster generation
            return ChatGroq(
                model="llama-3.3-70b-versatile",
                api_key=SecretStr(self.groq_api_key),
                temperature=0.3
            ) #
        except Exception as e:
            print(f"Error initializing Groq LLM: {e}")
            return None