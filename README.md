# 📄 Bulk Resume Screening System

An AI-powered resume screening platform that automates candidate evaluation using Google Gemini, FastAPI, Streamlit, and Google Drive.

The system allows recruiters to upload an individual resume or provide a Google Drive folder containing multiple resumes. It extracts candidate information, analyzes resumes against a job description, and generates structured screening results.

## 🚀 Project Overview

Traditional resume screening requires recruiters to manually review resumes one by one. This process is time-consuming, repetitive, and difficult to scale when handling large numbers of applications.

This project automates the screening workflow using AI agents.

**The platform supports two screening workflows:**

1. **Single Resume Screening:** Upload an individual PDF resume and evaluate it against a job description.
2. **Bulk Resume Screening:** Provide a Google Drive folder containing multiple PDF resumes and automatically evaluate all candidates.

## ✨ Features

### 1. AI-Powered Resume Extraction
- Extracts relevant candidate information from PDF resumes.
- Identifies candidate skills, qualifications, education, and experience.
- Converts extracted information into structured data using Google Gemini.

### 2. Job Description Extraction
- Extracts job requirements from the provided job description.
- Identifies required skills, qualifications, and experience.
- Converts the job description into structured information.
- Extracts the job description once for bulk screening instead of repeating the process for every candidate.

### 3. Intelligent Candidate Evaluation
- Compares candidate information against job requirements.
- Evaluates relevant skills and professional experience.
- Generates a candidate screening decision.
- Provides reasoning and evaluation feedback in structured JSON output.

### 4. Google Drive Integration
- Connects to Google Drive using Google OAuth authentication.
- Accepts a Google Drive folder ID or folder URL.
- Retrieves PDF resumes from the specified folder.
- Downloads resumes for processing.
- Supports bulk screening without manually uploading each resume.

### 5. Bulk Resume Screening
- Processes multiple resumes from a Google Drive folder.
- Uses the existing AI extraction and evaluation agents.
- Processes the job description once and reuses it.
- Handles individual resume-processing errors without stopping the entire batch.
- Generates individual candidate evaluation results.

### 6. FastAPI Backend
- Provides REST API endpoints for resume screening.
- Supports individual and bulk screening.
- Returns structured JSON responses.
- Integrates the PDF parser, AI agents, and Google Drive service.

### 7. Streamlit Frontend
- Provides an interactive recruiter interface.
- Supports single-resume and bulk-resume screening.
- Displays total, successful, and failed screening counts.
- Displays candidate evaluation results in a table.
- Shows individual candidate feedback.
- Allows users to inspect complete JSON results.
- Supports CSV export of screening results.

## 🏗️ System Architecture

```text
                  RECRUITER
                      |
                      v
              STREAMLIT FRONTEND
                      |
              +-------+-------+
              |               |
              v               v
        SINGLE RESUME     BULK SCREENING
          UPLOAD          GOOGLE DRIVE
              |               |
              |               v
              |         DRIVE SERVICE
              |               |
              |         PDF DOWNLOAD
              |               |
              +-------+-------+
                      |
                      v
                 FASTAPI
                   BACKEND
                      |
                      v
                 PDF PARSER
                 (PyMuPDF)
                      |
                      v
              RESUME EXTRACTION
                    AGENT
                      |
                      v
              STRUCTURED RESUME
                    DATA
                      |
          +-----------+-----------+
          |                       |
          v                       v
     JOB DESCRIPTION       CANDIDATE
       EXTRACTION          EVALUATION
         AGENT                AGENT
          |                       |
          v                       v
     STRUCTURED JD       SCREENING RESULT
          |                       |
          +-----------+-----------+
                      |
                      v
                JSON RESULTS
                      |
                      v
               STREAMLIT UI
                      |
                      v
             CANDIDATE REPORT
                & CSV EXPORT
```

## 🧠 AI Agent Architecture

The project follows a modular agent-based architecture.

### 1. Resume Extraction Agent

**File:** `resume_extraction_agent.py`

Responsibilities:
- Receives extracted resume text.
- Uses Google Gemini to identify candidate information.
- Extracts relevant details.
- Returns structured resume data.

### 2. Job Description Extraction Agent

**File:** `jd_extraction_agent.py`

Responsibilities:
- Reads the job description.
- Extracts required qualifications, skills, and experience.
- Converts job requirements into structured data.

### 3. Candidate Evaluation Agent

**File:** `candidate_evaluation_agent.py`

Responsibilities:
- Receives structured resume information.
- Receives structured job description information.
- Compares candidate qualifications with job requirements.
- Generates screening decisions and explanations.

### Agent Workflow

```text
Resume PDF
    |
    v
PDF Text Extraction
    |
    v
Resume Extraction Agent
    |
    v
Structured Resume JSON
    |
    v
Candidate Evaluation Agent
    |
    +------ Job Description JSON
    |
    v
Candidate Screening Result
```

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Gemini 2.5 Flash | AI-powered extraction and evaluation |
| Google Gen AI SDK | Gemini API integration |
| FastAPI | Backend REST API |
| Streamlit | Interactive frontend |
| PyMuPDF | PDF text extraction |
| Google Drive API | Resume retrieval |
| Google OAuth 2.0 | Google Drive authentication |
| Pydantic / JSON | Structured data handling |
| uv | Python dependency and project management |
| Git & GitHub | Version control |

## 📂 Project Structure

```text
Bulk-Resume-screening-System/
│
├── src/
│   └── resume_screening/
│       │
│       ├── agent/
│       │   ├── resume_extraction_agent.py
│       │   ├── jd_extraction_agent.py
│       │   └── candidate_evaluation_agent.py
│       │
│       ├── resources/
│       │   └── job_description.pdf
│       │
│       ├── ui/
│       │   └── app.py
│       │
│       ├── __init__.py
│       ├── main.py
│       ├── parsepdf.py
│       ├── prompts.py
│       ├── drive_service.py
│       ├── bulk_screening.py
│       └── resume-screening.py
│
├── test_bulk.py
├── test_drive.py
│
├── .env.example
├── .gitignore
├── .python-version
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── README.md
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12
- Google Gemini API key
- Google Cloud project
- Google Drive API enabled
- Google OAuth 2.0 credentials
- uv package manager

### 1. Clone the Repository

```bash
git clone https://github.com/aravind614/Bulk-Resume-screening-System.git

cd Bulk-Resume-screening-System
```

### 2. Install Dependencies

```bash
uv sync
```

### 3. Configure Environment Variables

Create a `.env` file in the project root.

```env
GENAI_API_KEY=your_gemini_api_key
```

Never upload your actual `.env` file to GitHub.

### 4. Configure Google Drive API

1. Open Google Cloud Console.
2. Create or select a Google Cloud project.
3. Enable the Google Drive API.
4. Configure the OAuth consent screen.
5. Create OAuth 2.0 Desktop Application credentials.
6. Download the credentials JSON file.
7. Save it as `credentials.json` in the project root.
8. Run the Google authentication flow to authorize access.

The authentication process generates `token.json` locally.

**Important:** Keep `credentials.json` and `token.json private. Never commit them to GitHub.

### 5. Start the FastAPI Backend

```bash
uv run uvicorn resume_screening.main:app --reload
```

Backend URL:

```text
http://127.0.0.1:8000
```

FastAPI Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Start the Streamlit Frontend

Open another terminal, activate the project environment if needed, and run:

```bash
uv run streamlit run src/resume_screening/ui/app.py
```

The frontend will be available at:

```text
http://localhost:8501
```

## 🔌 API Endpoints

### 1. Individual Resume Screening

**Endpoint:**

```http
POST /screening
```

Accepts an individual PDF resume and evaluates it against the configured job description.

### 2. Bulk Resume Screening

**Endpoint:**

```http
POST /bulk-screening
```

Accepts a Google Drive folder ID through a multipart form field:

```text
folder_id
```

The backend retrieves the resumes from Google Drive and processes them.

**Example response structure:**

```json
{
  "total": 3,
  "successful": 3,
  "failed": 0,
  "results": [
    {
      "candidate": "Candidate 1",
      "status": "Success",
      "evaluation": {}
    }
  ]
}
```

The actual evaluation details are generated by the AI agents.

## 🔄 Bulk Screening Workflow

1. Recruiter provides a Google Drive folder URL or ID.
2. Streamlit sends the folder ID to FastAPI.
3. FastAPI calls the Google Drive service.
4. Google Drive service retrieves PDF resumes.
5. Each PDF is downloaded for processing.
6. PyMuPDF extracts resume text.
7. Resume Extraction Agent generates structured candidate information.
8. Job Description Extraction Agent provides structured job requirements.
9. Candidate Evaluation Agent evaluates each candidate.
10. Results are collected and returned as JSON.
11. Streamlit displays candidate results and screening statistics.
12. Recruiter can export results as a CSV file.

## 🧪 Testing

The project includes separate testing files:

- `test_drive.py` – Google Drive integration testing.
- `test_bulk.py` – Bulk resume screening testing.

The bulk workflow was tested with three resumes, and all three were processed successfully.

## ⚠️ Current Limitations

- Bulk screening currently uses synchronous, sequential processing.
- Only PDF resumes are supported.
- Results are returned in the current screening response rather than stored in a persistent database.
- CSV export is supported; Excel export is not currently implemented.
- Background processing and large-scale batch orchestration are not yet implemented.
- Recruiter authentication and role-based access control are future improvements.

## 🔮 Future Enhancements

- Background task processing using Celery or a similar task queue.
- Redis integration for task management and caching.
- Database integration for storing candidate profiles and screening history.
- Excel report generation.
- Advanced candidate ranking and comparison.
- Improved evaluation consistency and validation.
- Recruiter authentication and authorization.
- Cloud deployment using Docker.
- CI/CD pipeline integration.
- Support for additional resume formats.
- Real-time screening progress and notifications.

## 🔐 Security

- API keys are stored in environment variables.
- `.env` is excluded through `.gitignore`.
- Google OAuth credentials are kept outside version control.
- Access tokens are not committed to the repository.
- Sensitive credentials should be rotated immediately if exposed.

## 👨‍💻 Developer

**Aravind G**

Computer Science and Engineering Student

GitHub: [@aravind614](https://github.com/aravind614)

## 📌 Project Status

**Working Prototype**

Developed on December 23–24, 2026.

The individual resume screening pipeline, Google Drive integration, bulk screening API, and Streamlit interface have been implemented and tested.

---

*Built to simplify recruitment workflows through AI-powered resume screening and automation.*
