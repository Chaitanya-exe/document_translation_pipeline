from text_extractor.extractor import Extractor
from text_splitter.splitter import Splitter
from text_translator.translator import Translator
import pathlib
import os

FILE = os.path.join(os.path.dirname(__file__), "data", "test.pdf")

def main():
    
    try:
        extractor = Extractor(FILE)
        result = extractor.extract_text_pdf()
        splitter = Splitter(result)
        chunks = splitter.retrieve_chunks()
        print(f"Total chunks: {len(chunks)}")
        translator = Translator()
        for chunk in chunks:
            print(translator.translate_chunk_gemini(chunk))
    except Exception as e:
        import traceback
        print(traceback.print_exc())
        print(f"Some error occured: {e}")

    


if __name__ == "__main__":
    main()
