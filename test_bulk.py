from resume_screening.bulk_screening import screen_resumes_from_drive
FOLDER_ID = "1u4zm-8UuAlxkl8DWvBCw70AQrW2IhrfT"

results = screen_resumes_from_drive(FOLDER_ID)

print("\n========== FINAL BULK RESULTS ==========")

for result in results:
    print("\nFilename:", result["filename"])

    if "error" in result:
        print("Error:", result["error"])
    else:
        print("Evaluation:", result["result"])