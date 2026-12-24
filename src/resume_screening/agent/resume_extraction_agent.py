from google import genai
from dotenv import load_dotenv
import os
from resume_screening.prompts import EXTRACT_CANDIDATE_DETAILS


load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def extract_resume(pdf_path: str) -> str:
    """
    Extracts Candidate information from a resume PDF using Gemini ."""

    prompt=EXTRACT_CANDIDATE_DETAILS.format(
            resume_text=pdf_path
        )
    try:
        
        response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
        )
        return response.text
    except Exception as e:
        print("Error while extracting resume:", e)
        return f"Error: {str(e)}"