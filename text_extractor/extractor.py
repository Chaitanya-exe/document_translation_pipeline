import pdfplumber

class Extractor:
    def __init__(self, filepath):
        self.filepath = filepath
    
    def extract_text_pdf(self):
        try:
            with pdfplumber.open(self.filepath) as file:
                result_text = ""

                for page in file.pages: 
                    result_text += page.extract_text()
                
                return result_text

        except Exception as e:
            import traceback
            print(f"Error occured while working with pdf: {e}")
            print(traceback.print_exc())