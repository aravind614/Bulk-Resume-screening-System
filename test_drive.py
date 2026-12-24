
from resume_screening.drive_service import (
    list_pdf_resumes,
    download_pdf
)

from resume_screening.parsepdf import parse_pdf


folder_id = "1u4zm-8UuAlxkl8DWvBCw70AQrW2IhrfT"

# Get all PDF resumes
resumes = list_pdf_resumes(folder_id)

print("Total resumes found:", len(resumes))


# Process each resume
for resume in resumes:

    print("\n================================")
    print("Resume:", resume["name"])
    print("================================")

    # Download PDF from Google Drive
    pdf_file = download_pdf(resume["id"])

    try:
        # Extract text from PDF
        resume_text = parse_pdf(pdf_file)

        print("Text extraction successful")
        print("Extracted characters:", len(resume_text))

        print("\nText preview:")
        print(resume_text[:300])

    finally:
        pdf_file.close()
