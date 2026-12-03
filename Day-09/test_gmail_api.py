
import os
import base64
from pathlib import Path
from email.message import EmailMessage

from dotenv import load_dotenv
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build

load_dotenv(override=True)

SCOPES = [
    "https://www.googleapis.com/auth/gmail.send"
]

BASE_DIR = Path(__file__).resolve().parent

CREDENTIALS_FILE = BASE_DIR / os.getenv(
    "GMAIL_CREDENTIALS_FILE",
    "gmail_credentials.json"
)

TOKEN_FILE = BASE_DIR / os.getenv(
    "GMAIL_TOKEN_FILE",
    "gmail_token.json"
)


def authenticate_gmail():

    creds = None

    if TOKEN_FILE.exists():
        creds = Credentials.from_authorized_user_file(
            str(TOKEN_FILE),
            SCOPES
        )

    if not creds or not creds.valid:

        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())

        else:
            flow = InstalledAppFlow.from_client_secrets_file(
                str(CREDENTIALS_FILE),
                SCOPES
            )

            creds = flow.run_local_server(port=0)

        TOKEN_FILE.write_text(
            creds.to_json(),
            encoding="utf-8"
        )

    print("Gmail OAuth authentication successful!")

    return build("gmail", "v1", credentials=creds)


def send_test_email(service):

    sender = os.environ["GMAIL_ADDRESS"].strip()
    recipient = os.environ["OWNER_EMAIL"].strip()

    if sender.lower() != recipient.lower():
        raise ValueError(
            "For this test, use your own Gmail address "
            "as both sender and recipient."
        )

    message = EmailMessage()

    message["From"] = sender
    message["To"] = recipient
    message["Subject"] = "Medivora AI - Gmail Integration Test"

    message.set_content(
        """MEDIVORA AI
Pharmacy Operations Copilot

Day 09 - Gmail API Integration

This is a synthetic integration test.

Staff: Ravi
Item: Bandages
Quantity: 20
Unit Price: INR 50
Total Amount: INR 1000
Status: TEST_ONLY

No real purchase or reorder has been made.

Regards,
Medivora AI
"""
    )

    encoded_message = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode("utf-8")

    result = service.users().messages().send(
        userId="me",
        body={"raw": encoded_message}
    ).execute()

    print("Test email sent successfully!")
    print("Message ID:", result["id"])


if __name__ == "__main__":

    print("=" * 55)
    print("MEDIVORA AI - GMAIL API TEST")
    print("=" * 55)

    try:
        service = authenticate_gmail()

        confirmation = input(
            "Send a synthetic test email to yourself? (yes/no): "
        ).strip().lower()

        if confirmation == "yes":
            send_test_email(service)
        else:
            print("Email sending cancelled.")

    except Exception as e:
        print("Integration test failed:", type(e).__name__)
        print(str(e))
