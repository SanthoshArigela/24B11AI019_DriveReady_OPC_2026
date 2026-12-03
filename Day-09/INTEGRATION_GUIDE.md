
# Medivora AI — Day 09 Integration Guide

## Telegram, Google Sheets and Gmail API

---

## 1. Integration Overview

Medivora AI integrates three external platforms.

| Platform | Purpose | Authentication |
|---|---|---|
| Telegram | User interaction and owner approval | Bot token and owner IDs |
| Google Sheets | Demo transaction persistence | Service account |
| Gmail API | Transaction notifications | OAuth 2.0 |

The integrations are configured through local
environment variables and credential files.

---

## 2. Prerequisites

- Python 3.12 or a compatible Python version.
- Active Python virtual environment.
- Groq API account.
- Telegram account.
- Google Cloud project.
- Google account for Gmail OAuth.
- Google spreadsheet.
- Internet connectivity.

---

## 3. Install Dependencies

Create a virtual environment:

    python -m venv .venv

Activate on Windows:

    .\.venv\Scripts\Activate.ps1

Install dependencies:

    python -m pip install -r requirements.txt

Verify compatibility:

    python -m pip check

Expected output:

    No broken requirements found.

---

## 4. Groq API Configuration

1. Open https://console.groq.com/
2. Sign in to the Groq account.
3. Create an API key.
4. Store the key in the local .env file.

Example:

    GROQ_API_KEY=your_groq_api_key

Never expose the API key in screenshots,
documentation or Git commits.

---

## 5. Telegram Bot Configuration

### 5.1 Create a Bot

1. Open Telegram.
2. Search for the official BotFather account.
3. Send the /newbot command.
4. Enter a bot display name.
5. Enter a unique bot username.
6. Obtain the bot token.
7. Store the token securely.

Example:

    TELEGRAM_BOT_TOKEN=your_telegram_bot_token

### 5.2 Configure Owner Identity

Determine the Telegram chat ID and user ID of the
authorized owner using a trusted local verification
method.

The owner must start a conversation with the bot
before the bot can send private approval requests.

Configure:

    OWNER_CHAT_ID=your_owner_chat_id
    OWNER_USER_ID=your_owner_user_id

The chat ID identifies the conversation.

The user ID identifies the Telegram account
authorized to approve or reject requests.

These identifiers must be checked against incoming
Telegram callback information.

A user claiming to be the owner in a message does
not establish owner identity.

### 5.3 Verify Telegram Connectivity

Run:

    python -c "import asyncio; from telegram import Bot; from config import TELEGRAM_BOT_TOKEN; b=Bot(TELEGRAM_BOT_TOKEN); print(asyncio.run(b.get_me()).username)"

Expected result:

    Configured bot username

---

## 6. Google Sheets Integration

### 6.1 Create a Google Cloud Project

1. Open https://console.cloud.google.com/
2. Create or select the Medivora AI project.
3. Open APIs and Services.
4. Enable Google Sheets API.
5. Enable Google Drive API if required by the
   spreadsheet access operations.

### 6.2 Create a Service Account

1. Open IAM and Admin.
2. Select Service Accounts.
3. Create a service account.
4. Open the service account settings.
5. Create a JSON key if permitted by account policy.
6. Download the credential file.
7. Rename it to credentials.json.
8. Place it inside the local Day-09 directory.

The service account is used for spreadsheet access.

It is not the personal Gmail account used for
Gmail OAuth authentication.

### 6.3 Create a Spreadsheet

Open:

    https://sheets.new/

Create a spreadsheet named:

    Medivora AI - Reorder Management

Create a worksheet named:

    Reorders

Add the following headers in the first row:

| Request ID | Timestamp | Staff Name | Item | Quantity | Unit Price | Total Amount | Status |
|---|---|---|---|---|---|---|---|

### 6.4 Share the Spreadsheet

1. Open the spreadsheet.
2. Select Share.
3. Enter the service account email address.
4. Grant Editor permission.
5. Save the sharing configuration.

Only the intended demo spreadsheet should be shared
with the service account.

### 6.5 Configure the Spreadsheet ID

The spreadsheet URL has the following structure:

    https://docs.google.com/spreadsheets/d/SPREADSHEET_ID/edit

Copy only the spreadsheet identifier.

Configure:

    SHEET_ID=your_spreadsheet_id
    GOOGLE_CREDENTIALS_FILE=credentials.json

### 6.6 Verify Credentials

Run:

    Test-Path .\credentials.json

Expected output:

    True

Verify spreadsheet connectivity:

    python -c "import os,gspread; from dotenv import load_dotenv; load_dotenv(override=True); gc=gspread.service_account(filename=os.environ['GOOGLE_CREDENTIALS_FILE']); sh=gc.open_by_key(os.environ['SHEET_ID']); ws=sh.worksheet('Reorders'); print(ws.row_values(1))"

The configured worksheet headers should be returned.

---

## 7. Gmail API Integration

### 7.1 Background

SMTP authentication was attempted during development.

Connections to SMTP ports 465 and 587 were reachable,
but authentication attempts ended with an unexpected
server disconnection.

The exact cause of the disconnection was not established.

Gmail API with OAuth 2.0 was selected as the working
alternative.

### 7.2 Enable Gmail API

1. Open Google Cloud Console.
2. Select the Medivora AI project.
3. Open APIs and Services.
4. Search for Gmail API.
5. Enable Gmail API.

### 7.3 Configure OAuth Consent

Open Google Auth Platform.

Configure the application branding and audience.

For a personal educational demonstration:

- User type: External.
- Publishing status: Testing.
- Test user: Authorized personal Google account.

The test user must be a valid Google user account.

Do not use the spreadsheet service account email
as the Gmail OAuth test user.

### 7.4 Configure Gmail Scope

Open Data Access.

Add the Gmail send scope:

    https://www.googleapis.com/auth/gmail.send

This scope permits email submission without requesting
unnecessary mailbox-reading permissions.

### 7.5 Create OAuth Client

1. Open Clients.
2. Select Create Client.
3. Choose Desktop app.
4. Enter an appropriate application name.
5. Create the OAuth client.
6. Download the JSON credentials.
7. Rename the file to gmail_credentials.json.
8. Place it in the local Day-09 directory.

### 7.6 Configure Gmail Environment Variables

    GMAIL_ADDRESS=your_authorized_gmail_address
    OWNER_EMAIL=your_notification_email
    GMAIL_CREDENTIALS_FILE=gmail_credentials.json
    GMAIL_TOKEN_FILE=gmail_token.json

The Gmail sender must correspond to the authorized
Google account or an allowed sending identity.

### 7.7 Generate OAuth Token

Run:

    python test_gmail_api.py

The script opens the Google authorization flow.

1. Sign in using the configured test user.
2. Review the requested permissions.
3. Authorize the Gmail send scope.
4. Return to the terminal.
5. Confirm the synthetic test email if requested.

Expected terminal output:

    Gmail OAuth authentication successful!
    Test email sent successfully!

The authorization flow creates a local token file.

Verify:

    Test-Path .\gmail_token.json

Expected output:

    True

### 7.8 OAuth Token Management

The token file contains sensitive authorization data.

Do not upload it to GitHub.

Testing-mode OAuth applications may require periodic
reauthorization. For external testing applications
requesting Gmail scopes, refresh tokens generally
expire after seven days.

If authorization expires or is revoked, repeat the
authorized login flow.

---

## 8. Environment Configuration

Create the local .env file using .env.example.

Example configuration:

    GROQ_API_KEY=your_groq_api_key

    TELEGRAM_BOT_TOKEN=your_telegram_bot_token
    OWNER_CHAT_ID=your_owner_chat_id
    OWNER_USER_ID=your_owner_user_id

    SHEET_ID=your_spreadsheet_id
    GOOGLE_CREDENTIALS_FILE=credentials.json

    GMAIL_ADDRESS=your_gmail_address
    OWNER_EMAIL=your_owner_email
    GMAIL_CREDENTIALS_FILE=gmail_credentials.json
    GMAIL_TOKEN_FILE=gmail_token.json

    DEMO_MODE=true

Use the exact variable names supported by config.py.

Do not include actual secrets in .env.example.

SMTP-specific variables are not required for the
Gmail API path unless retained by the implementation.

---

## 9. Configuration Validation

Run:

    python config.py

Expected result:

    Medivora AI configuration validated successfully!

Verify individual integration settings:

    python -c "import config as c; print('Groq:', bool(c.GROQ_API_KEY)); print('Telegram:', bool(c.TELEGRAM_BOT_TOKEN)); print('Google Sheets:', bool(c.SHEET_ID)); print('Gmail OAuth:', c.GMAIL_TOKEN_FILE.exists()); print('Demo mode:', c.DEMO_MODE)"

Expected output:

    Groq: True
    Telegram: True
    Google Sheets: True
    Gmail OAuth: True
    Demo mode: True

This verifies configuration presence and token-file
existence, not the validity of every external session.

---

## 10. External Adapter Testing

Run:

    python test_adapters.py

The test suite verifies:

- Google Sheets connectivity.
- Unauthorized transaction prevention.
- Absence of unauthorized records.
- Approved demo reorder persistence.
- Gmail notification acceptance.
- Duplicate request prevention.
- Exactly one transaction record.
- Duplicate email suppression.

Confirm synthetic external actions only when intended.

Recorded result:

    Total tests: 8
    Passed: 8
    Failed: 0
    Success rate: 100.00%

Execution evidence is stored in the results directory.

---

## 11. Running the Telegram Application

Start the bot:

    python bot.py

Open the configured Telegram bot.

Send:

    Hello

Then test:

    What is the price of bandages?

    What are the pharmacy opening hours?

    Draft a pharmacy opening hours announcement.

    I am Ravi. Reorder 20 bandages.

For the reorder request, use the owner approval buttons.

Verify that approval and rejection produce the
appropriate outcomes.

Stop the application using Ctrl+C.

---

## 12. Credential Security

The following files must remain local:

    .env
    credentials.json
    gmail_credentials.json
    gmail_token.json

Recommended .gitignore entries:

    .env
    .venv/
    credentials.json
    gmail_credentials.json
    gmail_token.json
    __pycache__/
    *.pyc
    .pytest_cache/

Verify exclusions:

    git check-ignore .env credentials.json gmail_credentials.json gmail_token.json

Verify that sensitive files are not tracked:

    git ls-files -- .env credentials.json gmail_credentials.json gmail_token.json

The second command should return no output.

These checks do not establish that secrets were never
committed in earlier Git history.

If a secret has been exposed, revoke or rotate it.

---

## 13. Troubleshooting

### Credential File Not Found

Check:

    Get-ChildItem -Force

Windows may hide known file extensions.

A file named credentials.json.json must be renamed
to credentials.json.

### Google Sheets Permission Error

Verify:

- Google Sheets API is enabled.
- Spreadsheet ID is correct.
- Worksheet name is correct.
- Service account has Editor access.
- Credential file is valid.

### Gmail OAuth Access Denied

Verify:

- Gmail API is enabled.
- OAuth client type is Desktop app.
- Personal Google account is listed as a test user.
- Gmail send scope is configured.
- The correct Google account is selected.

### SMTP Authentication Failure

The Day 09 implementation uses Gmail API with OAuth
instead of relying on SMTP authentication.

### Invalid Approval Response

Verify:

- Approval payload matches the schema.
- Request ID matches the pending reorder.
- Owner verification is established by trusted logic.

### Owner Verification Failure

Verify:

- OWNER_CHAT_ID is correct.
- OWNER_USER_ID is correct.
- Callback identity is checked.
- owner_verified is declared in TeamState.
- The approval node returns the verified state flag.

### Rejection Returns Previous Message

Verify that the decline route is outside the
approval.approved is True condition.

### Duplicate Transaction

Inspect the request ID and corresponding spreadsheet
records.

Do not create another transaction merely because
notification delivery is uncertain.

---

## 14. Integration Limitations

- External services require internet connectivity.
- API quotas and service availability may affect execution.
- OAuth authorization can expire or be revoked.
- Gmail API acceptance is not final delivery confirmation.
- Spreadsheet storage does not provide full database
  transaction guarantees.
- Production deployment requires stronger authentication,
  persistence and recovery mechanisms.

---

## 15. Disclaimer

All external integrations are used for controlled
educational demonstrations.

No real purchase orders, medical transactions or
clinical recommendations are executed.
