
import base64
from datetime import datetime, timezone
from email.message import EmailMessage

import gspread

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build

import config as c


# ==========================================
# GOOGLE SHEETS ADAPTER
# ==========================================

HEADERS = [
    "Request ID",
    "Timestamp",
    "Staff Name",
    "Item",
    "Quantity",
    "Unit Price",
    "Total Amount",
    "Status"
]


def get_worksheet():

    client = gspread.service_account(
        filename=str(c.GOOGLE_CREDENTIALS_FILE)
    )

    spreadsheet = client.open_by_key(c.SHEET_ID)

    worksheet = spreadsheet.worksheet(
        c.WORKSHEET_NAME
    )

    if worksheet.row_values(1) != HEADERS:
        raise ValueError("Invalid worksheet headers")

    return worksheet


def request_exists(request_id):

    worksheet = get_worksheet()

    existing_ids = worksheet.col_values(1)[1:]

    return str(request_id) in existing_ids


def validate_reorder(reorder):

    required_fields = [
        "request_id",
        "staff_name",
        "item",
        "quantity",
        "unit_price"
    ]

    for field in required_fields:

        if field not in reorder:
            raise ValueError(
                f"Missing reorder field: {field}"
            )

    if not str(reorder["request_id"]).strip():
        raise ValueError("Invalid request ID")

    quantity = reorder["quantity"]
    price = reorder["unit_price"]

    if type(quantity) is not int:
        raise ValueError("Quantity must be an integer")

    if not 1 <= quantity <= 1000:
        raise ValueError("Invalid quantity")

    if type(price) is not int or price <= 0:
        raise ValueError("Invalid unit price")


def save_reorder_to_sheets(
    reorder,
    approval=False
):

    if approval is not True:
        return {
            "success": False,
            "status": "APPROVAL_REQUIRED"
        }

    if not c.DEMO_MODE:
        raise ValueError("Demo mode required")

    validate_reorder(reorder)

    worksheet = get_worksheet()

    request_id = str(reorder["request_id"])

    if request_id in worksheet.col_values(1)[1:]:

        return {
            "success": True,
            "status": "DUPLICATE_SKIPPED",
            "request_id": request_id
        }

    total = (
        reorder["quantity"]
        * reorder["unit_price"]
    )

    row = [
        request_id,
        datetime.now(timezone.utc).isoformat(),
        reorder["staff_name"],
        reorder["item"],
        reorder["quantity"],
        reorder["unit_price"],
        total,
        "APPROVED_DEMO"
    ]

    worksheet.append_row(
        row,
        value_input_option="RAW"
    )

    return {
        "success": True,
        "status": "SAVED",
        "request_id": request_id,
        "total": total
    }


# ==========================================
# GMAIL API ADAPTER
# ==========================================

def get_gmail_service():

    if not c.GMAIL_TOKEN_FILE.exists():
        raise FileNotFoundError(
            "Gmail OAuth token missing. "
            "Run test_gmail_api.py."
        )

    credentials = Credentials.from_authorized_user_file(
        str(c.GMAIL_TOKEN_FILE),
        c.GMAIL_SCOPES
    )

    if not credentials.valid:

        if credentials.expired and credentials.refresh_token:

            credentials.refresh(Request())

            c.GMAIL_TOKEN_FILE.write_text(
                credentials.to_json(),
                encoding="utf-8"
            )

        else:
            raise RuntimeError(
                "Gmail reauthorization required."
            )

    return build(
        "gmail",
        "v1",
        credentials=credentials
    )


def send_reorder_email(
    reorder,
    approval=False
):

    if approval is not True:
        return {
            "success": False,
            "status": "APPROVAL_REQUIRED"
        }

    if not c.DEMO_MODE:
        raise ValueError("Demo mode required")

    validate_reorder(reorder)

    if not request_exists(reorder["request_id"]):
        return {
            "success": False,
            "status": "RECORD_NOT_FOUND"
        }

    total = (
        reorder["quantity"]
        * reorder["unit_price"]
    )

    message = EmailMessage()

    message["From"] = c.GMAIL_ADDRESS
    message["To"] = c.OWNER_EMAIL

    message["Subject"] = (
        "Medivora AI - Approved Demo Reorder"
    )

    message.set_content(
        f"""
MEDIVORA AI
Pharmacy Operations Copilot

Request ID: {reorder['request_id']}
Staff: {reorder['staff_name']}
Item: {reorder['item']}
Quantity: {reorder['quantity']}
Unit Price: INR {reorder['unit_price']}
Total Amount: INR {total}

Status: APPROVED_DEMO

This is a synthetic demonstration.
No real purchase has been made.

Regards,
Medivora AI
"""
    )

    encoded = base64.urlsafe_b64encode(
        message.as_bytes()
    ).decode("utf-8")

    service = get_gmail_service()

    result = service.users().messages().send(
        userId="me",
        body={"raw": encoded}
    ).execute()

    return {
        "success": True,
        "status": "EMAIL_SENT",
        "message_id": result["id"]
    }


# ==========================================
# INTEGRATED OPERATIONS
# ==========================================

def process_approved_reorder(
    reorder,
    approval=False
):

    if approval is not True:
        return {
            "success": False,
            "status": "APPROVAL_REQUIRED"
        }

    try:

        sheet_result = save_reorder_to_sheets(
            reorder,
            approval=True
        )

    except Exception as e:

        return {
            "success": False,
            "status": "SHEETS_ERROR",
            "error": type(e).__name__
        }

    if sheet_result["status"] == "DUPLICATE_SKIPPED":

        return {
            "success": True,
            "status": "DUPLICATE_SKIPPED",
            "email_status": "NOT_SENT",
            "notification_verified": False
        }

    try:

        email_result = send_reorder_email(
            reorder,
            approval=True
        )

    except Exception as e:

        return {
            "success": False,
            "status": "SAVED_EMAIL_FAILED",
            "sheets": sheet_result,
            "error": type(e).__name__
        }

    return {
        "success": email_result["success"],
        "status": (
            "COMPLETED"
            if email_result["success"]
            else "SAVED_EMAIL_FAILED"
        ),
        "sheets": sheet_result,
        "gmail": email_result
    }
