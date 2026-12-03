
import os
import uuid
import gspread
from datetime import datetime
from dotenv import load_dotenv

load_dotenv(override=True)

gc = gspread.service_account(
    filename=os.environ["GOOGLE_CREDENTIALS_FILE"]
)

spreadsheet = gc.open_by_key(os.environ["SHEET_ID"])
worksheet = spreadsheet.worksheet("Reorders")

request_id = "TEST-" + uuid.uuid4().hex[:8]

record = [
    request_id,
    datetime.now().astimezone().isoformat(timespec="seconds"),
    "Ravi",
    "Bandages",
    20,
    50,
    1000,
    "TEST_ONLY"
]

worksheet.append_row(record, value_input_option="RAW")

print("Test record inserted successfully!")

cell = worksheet.find(request_id, in_column=1)

if cell:
    saved_record = worksheet.row_values(cell.row)
    print("Saved record:", saved_record)
    print("Read-back verification: PASS")
else:
    print("Read-back verification: FAIL")
