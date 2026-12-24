
from fastapi import FastAPI, UploadFile, File,Form
from fastapi.responses import JSONResponse
from resume_screening.parsepdf import parse_pdf
from resume_screening.agent.resume_extraction_agent import extract_resume
from resume_screening.agent.jd_extraction_agent import extract_jd_details
from resume_screening.agent.candidate_evaluation_agent import evaluate_candidate
from pathlib import Path
from resume_screening.bulk_screening import screen_resumes_from_drive
import json

app = FastAPI()



@app.post("/screening")
async def upload_resume(resume: UploadFile = File(...)):

    try:
        # ----------------------------------
        # 1. RESUME EXTRACTION
        # ----------------------------------

        print("\n========== RESUME EXTRACTION ==========")
        print("Received resume:", resume.filename)

        resume_text = parse_pdf(resume.file)

        candidate_details = extract_resume(resume_text)

        print("\nCandidate Details:")
        print(candidate_details)

        # ----------------------------------
        # 2. JOB DESCRIPTION EXTRACTION
        # ----------------------------------

        print("\n========== JD EXTRACTION ==========")

        with open("src/resume_screening/resources/job_description.pdf", "rb") as jd_file:
            jd_text = parse_pdf(jd_file)

        jd_details = extract_jd_details(jd_text)

        print("\nJob Description Details:")
        print(jd_details)

        # ----------------------------------
        # 3. CANDIDATE EVALUATION
        # ----------------------------------

        print("\n========== CANDIDATE EVALUATION ==========")

        evaluation_result = evaluate_candidate(
            candidate_details,
            jd_details
        )

        print("\nEvaluation Result:")
        print(evaluation_result)

        # ----------------------------------
        # 4. JSON PARSING
        # ----------------------------------

        print("\n========== JSON PARSING ==========")

        evaluation_result = evaluation_result.strip()

        # Check whether Gemini returned an error
        if evaluation_result.startswith("Error:"):
            return JSONResponse(
                status_code=503,
                content={"error": evaluation_result}
            )

        # Remove opening Markdown code fence
        if evaluation_result.startswith("```json"):
            evaluation_result = evaluation_result[len("```json"):]

        elif evaluation_result.startswith("```"):
            evaluation_result = evaluation_result[len("```"):]

        # Remove closing Markdown code fence
        if evaluation_result.endswith("```"):
            evaluation_result = evaluation_result[:-3]

        evaluation_result = evaluation_result.strip()

        # Convert JSON string into Python dictionary
        result_json = json.loads(evaluation_result)

        print("\nParsed JSON:")
        print(result_json)

        # ----------------------------------
        # 5. RETURN RESPONSE
        # ----------------------------------

        return JSONResponse(content=result_json)

    except json.JSONDecodeError as error:
        print("\nJSON Parsing Error:", error)

        return JSONResponse(
            status_code=500,
            content={"error": "Gemini returned an invalid JSON response."}
        )

    except Exception as error:
        print("\nApplication Error:", error)

        return JSONResponse(
            status_code=500,
            content={"error": str(error)}
        )
@app.post("/bulk-screening")
def bulk_screening(folder_id: str = Form(...)):

    try:
        print("\n========== BULK SCREENING STARTED ==========")

        results = screen_resumes_from_drive(folder_id)

        successful = sum(
            1 for result in results
            if "error" not in result
        )

        failed = len(results) - successful

        return JSONResponse(
            content={
                "total": len(results),
                "successful": successful,
                "failed": failed,
                "results": results
            }
        )

    except Exception as error:

        print("\nBulk Screening Error:", error)

        return JSONResponse(
            status_code=500,
            content={"error": str(error)}
        )