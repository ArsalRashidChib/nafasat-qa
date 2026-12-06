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

## Evidence

The manual testing screenshots are stored in the `docs/` folder. The numbered image files are the screenshots collected during the browser checks.

## Reporting
Results are observations from a particular time and environment. A passing suite is not proof that the entire website is defect-free. Record genuine actual results and screenshots for the academic report; do not invent defects.

## Team
- Arsal Rashid Chib
- Waqar Mumtaz

Software Testing & Quality Assurance — Fall 2026


## Project documentation

- [Software Test Plan](docs/test-plan.md)
- [Manual Test Cases and Execution Record](docs/manual-test-cases.md)
- [ECP and BVA — Category Filters](docs/ecp-bva-category-filter.md)
- [ECP and BVA — Price Filters](docs/ecp-bva-price-filters.md)
- [Stock and Promotional Filters](docs/status-filters.md)
- [Combined Filter Tests](docs/combined-filters.md)
- [Search and Category Test](docs/search-category-filter.md)
- [Clear All Filters Test](docs/clear-all-filters.md)
- [Product Discover Navigation](docs/product-discover-navigation.md)
- [Product Image Gallery](docs/product-image-gallery.md)
- [Product Image Zoom](docs/product-image-zoom.md)
- [API, Performance and Security Notes](docs/api-performance-security.md)
- [Defect Log](docs/defect-log.md)
- [Test Execution Report](docs/test-execution-report.md)
- [Quality Evaluation](docs/quality-evaluation.md)

See the [latest successful GitHub Actions run](https://github.com/ArsalRashidChib/nafasat-qa/actions/runs/47703938990) for the workflow result and downloadable HTML report artifact.
