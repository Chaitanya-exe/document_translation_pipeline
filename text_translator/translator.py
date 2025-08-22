from langchain_community.chat_models import ChatOllama
from langchain_core.messages import HumanMessage

class Translator:
    def __init__(self):
        self.client = ChatOllama(
            model="llama3.2",
            temperature=0
        )
    
    def translate_chunk(self, chunk: str):
        prompt = f"""
Translate the following chunk into hindi while keeping the context, if you encouter any addresses, special Terminology, abbreviations keep them as original
Here is the text: {chunk}
"""
        message = HumanMessage(
            content=prompt
        )

        for chunk in self.client.stream([message]):
            print(chunk.content, end="", flush=True)
