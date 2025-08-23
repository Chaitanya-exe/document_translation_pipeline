from langchain_community.chat_models import ChatOllama
from langchain_core.messages import HumanMessage
from google.genai import Client
import os
from dotenv import load_dotenv

load_dotenv()
key = os.getenv("GEMINI_API_KEY")
if not key:
    raise ValueError("API key not found.")


class Translator:
    def __init__(self):
        self.ollama_client = ChatOllama(
            model="llama3.2",
            temperature=0
        )

        self.gemini_client = Client(
            api_key=key
        )
    
    def translate_chunk(self, chunk: str):
        prompt = f"""
Translate the following chunk into hindi while keeping the context, if you encouter any addresses, special Terminology, abbreviations keep them as original
Here is the text: {chunk}
"""
        message = HumanMessage(
            content=prompt
        )

        for chunk in self.ollama_client.stream([message]):
            print(chunk.content, end="", flush=True)

    def translate_chunk_gemini(self, chunk: str):
        prompt = f"""
        Translate the following chunk into hindi while keeping the context, if you encouter any addresses, special Terminology, abbreviations keep them as original
        Here is the text: {chunk}
        """
        response = self.gemini_client.models.generate_content(
            model="gemini-2.0-flash-lite",
            contents=[prompt]
        )

        return response.text