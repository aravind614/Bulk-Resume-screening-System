from google import genai
from dotenv import load_dotenv
import os
from resume_screening.prompts import EXTRACT_JD_DETAILS

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def extract_jd_details(pdf_path: str) -> str:
    """
    Extracts job description details from a PDF file using the Gemini API."""

    prompt=EXTRACT_JD_DETAILS.format(
            jd_text=pdf_path
        ) 

    try:
        
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )
        return response.text
    except Exception as e:
        print("Error while extracting job description:", e)
        return f"Error: {str(e)}"
