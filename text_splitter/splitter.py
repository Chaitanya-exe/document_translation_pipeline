from langchain_text_splitters import RecursiveCharacterTextSplitter

class Splitter:
    def __init__(self, text):
        self.text = text
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=20,
            is_separator_regex=False,
            length_function=len
        )
    
    def retrieve_chunks(self):
        text_chunks = self.splitter.split_text(self.text)

        return text_chunks
