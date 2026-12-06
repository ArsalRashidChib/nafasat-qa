# Nafasat QA

A lightweight Software Testing & Quality Assurance project for [Nafasat](https://www.nafasat.co).

## Scope
- Homepage and catalog availability
- Public products API response
- Selected HTTP security headers
- One low-volume response-time observation (not a load test)

**Safety:** Read-only GET requests only. These tests do not log in, create orders, submit checkout forms, upload files, send emails, or modify Nafasat data.

## Run locally
Python 3.11+ is recommended.

```bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS/Linux:
source .venv/bin/activate

pip install -r requirements.txt
pytest --html=reports/report.html --self-contained-html
```

Set `BASE_URL` to test another environment. Only test systems you own or are authorised to test.

## GitHub Actions
Pushes, pull requests, and manual dispatch run the small read-only test suite. The HTML report is uploaded as a workflow artifact.

## Reporting
Results are observations from a particular time and environment. A passing suite is not proof that the entire website is defect-free. Record genuine actual results and screenshots for the academic report; do not invent defects.

## Team
- Arsal Rashid Chib
- Waqar Mumtaz

Software Testing & Quality Assurance — Fall 2026
