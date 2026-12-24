from google import genai
from dotenv import load_dotenv
import os
from resume_screening.prompts import CANDIDATE_EVALUATION

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)


def evaluate_candidate(candidate_details: str, jd: str) -> str:

    prompt = CANDIDATE_EVALUATION.format(
        resume_json=candidate_details,
        jd_json=jd
    )

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=prompt
        )

        return response.text

    except Exception as e:
        print("Error while evaluating candidate:", e)
        return f"Error: {str(e)}"