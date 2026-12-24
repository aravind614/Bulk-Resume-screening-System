
from pathlib import Path
import json

from resume_screening.drive_service import (
    list_pdf_resumes,
    download_pdf
)

from resume_screening.parsepdf import parse_pdf

from resume_screening.agent.resume_extraction_agent import extract_resume
from resume_screening.agent.jd_extraction_agent import extract_jd_details
from resume_screening.agent.candidate_evaluation_agent import evaluate_candidate


def parse_evaluation_json(evaluation_result: str) -> dict:
    """
    Convert Gemini's evaluation response into a Python dictionary.
    """

    evaluation_result = evaluation_result.strip()

    if evaluation_result.startswith("Error:"):
        raise RuntimeError(evaluation_result)

    if evaluation_result.startswith("```json"):
        evaluation_result = evaluation_result[len("```json"):]

    elif evaluation_result.startswith("```"):
        evaluation_result = evaluation_result[len("```"):]

    if evaluation_result.endswith("```"):
        evaluation_result = evaluation_result[:-3]

    evaluation_result = evaluation_result.strip()

    return json.loads(evaluation_result)


def screen_resumes_from_drive(folder_id: str) -> list:
    """
    Download and screen all PDF resumes from a Google Drive folder.
    """

    # ----------------------------------
    # 1. GET RESUMES FROM GOOGLE DRIVE
    # ----------------------------------

    print("\n========== GOOGLE DRIVE ==========")

    resumes = list_pdf_resumes(folder_id)

    print("Total resumes found:", len(resumes))

    # ----------------------------------
    # 2. EXTRACT JOB DESCRIPTION ONCE
    # ----------------------------------

    print("\n========== JD EXTRACTION ==========")

    jd_path = (
        Path(__file__).resolve().parent
        / "resources"
        / "job_description.pdf"
    )

    with open(jd_path, "rb") as jd_file:
        jd_text = parse_pdf(jd_file)

    jd_details = extract_jd_details(jd_text)

    # ----------------------------------
    # 3. SCREEN EACH RESUME
    # ----------------------------------

    results = []

    for index, resume in enumerate(resumes, start=1):

        filename = resume["name"]
        file_id = resume["id"]

        print(f"\n========== RESUME {index}/{len(resumes)} ==========")
        print("Candidate file:", filename)

        try:
            # Download PDF
            pdf_file = download_pdf(file_id)

            # Extract resume text
            resume_text = parse_pdf(pdf_file)

            # Extract candidate details
            candidate_details = extract_resume(resume_text)

            # Evaluate candidate
            evaluation_result = evaluate_candidate(
                candidate_details,
                jd_details
            )

            # Convert evaluation into dictionary
            result_json = parse_evaluation_json(evaluation_result)

            results.append({
                "filename": filename,
                "drive_file_id": file_id,
                "result": result_json
            })

            print("Screening completed:", filename)

        except Exception as error:

            print("Screening failed:", filename)
            print("Error:", error)

            results.append({
                "filename": filename,
                "drive_file_id": file_id,
                "error": str(error)
            })

    # ----------------------------------
    # 4. RETURN ALL RESULTS
    # ----------------------------------

    print("\n========== BULK SCREENING COMPLETED ==========")
    print("Total:", len(resumes))
    print("Processed:", len(results))

    return results
