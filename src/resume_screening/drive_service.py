
from pathlib import Path
from io import BytesIO
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build


# Read-only permission to list and download Google Drive files
SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]


# Locate project root
BASE_DIR = Path(__file__).resolve().parents[2]

CREDENTIALS_FILE = BASE_DIR / "credentials.json"
TOKEN_FILE = BASE_DIR / "token.json"


def get_drive_service():

    creds = None

    # Check whether OAuth credentials file exists
    if not CREDENTIALS_FILE.exists():
        raise FileNotFoundError(
            f"Google credentials file not found: {CREDENTIALS_FILE}"
        )

    # Load previously saved authentication token
    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(
            str(TOKEN_FILE), SCOPES
        )

    # Refresh expired credentials using refresh token
    if creds and creds.expired and creds.refresh_token:
        creds.refresh(Request())

    # Start OAuth login if credentials are missing or invalid
    if not creds or not creds.valid:

        flow = InstalledAppFlow.from_client_secrets_file(
            str(CREDENTIALS_FILE), SCOPES
        )

        creds = flow.run_local_server(port=0)

    # Save updated credentials for future use
    TOKEN_FILE.write_text(creds.to_json())

    # Build Google Drive API service
    service = build(
        "drive",
        "v3",
        credentials=creds
    )

    return service


def list_pdf_resumes(folder_id):

    service = get_drive_service()

    resumes = []

    page_token = None

    while True:

        response = service.files().list(
            q=f"'{folder_id}' in parents and mimeType='application/pdf' and trashed=false",
            spaces="drive",
            fields="nextPageToken, files(id, name, mimeType, size)",
            pageToken=page_token,
            pageSize=100
        ).execute()

        files = response.get("files", [])

        resumes.extend(files)

        page_token = response.get("nextPageToken")

        if not page_token:
            break

    return resumes
def download_pdf(file_id):

    service = get_drive_service()

    # Request the actual PDF content from Google Drive
    request = service.files().get_media(fileId=file_id)

    # Download PDF content into memory
    pdf_content = request.execute()

    return BytesIO(pdf_content)