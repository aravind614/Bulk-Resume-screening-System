import fitz

def parse_pdf(pdf_file: str) -> str:
   """
   Extract text from a PDF file using PyMuPDF (fitz)."""

   doc=fitz.open(stream=pdf_file.read(), filetype="pdf")

   pdf_text = ""

   for pages in doc:
      pdf_text += pages.get_text()
    
   doc.close()

   return pdf_text

   