# API, Performance and Basic Security Test Notes

**Project:** Nafasat QA  
**Target:** https://www.nafasat.co  
**Execution date:** 06 December 2026

## 1. API testing

### API-01 — Public products endpoint returns JSON

| Item | Detail |
|---|---|
| Method | GET |
| Endpoint | `/api/products` |
| Expected | HTTP 200, JSON content type, response parses as a JSON list or object |
| Actual | Automated test passed in the latest recorded GitHub Actions run |
| Status | Pass |

### API-02 — Selected internal fields are not present in public product objects

| Item | Detail |
|---|---|
| Method | GET |
| Endpoint | `/api/products` |
| Fields checked | `buyingPrice`, `vendorDeliveryCost`, `vendor`, `maxDiscountAllowed` |
| Expected | The selected internal fields are not exposed in returned product objects |
| Actual | Automated test passed in the latest recorded GitHub Actions run |
| Status | Pass |

**Limitation:** This check covers only the named fields and the public endpoint response shape. It is not a complete schema, authorisation, or security audit. Admin views and write methods are excluded.

## 2. Performance observation

### PERF-01 — Single homepage response-time observation

| Item | Detail |
|---|---|
| Method | GET |
| Endpoint | `/` |
| Sample | One request per test execution |
| Project threshold | Less than 15 seconds |
| Measurement | Requests response elapsed time |
| Latest CI result | Pass |
| Interpretation | One request completed below the project threshold in the latest recorded run |

This is a low-volume observation only. It must not be described as load testing, stress testing, or a statistically representative performance benchmark.

## 3. Basic security-header check

### SEC-01 — X-Content-Type-Options header

| Item | Detail |
|---|---|
| Method | GET |
| Endpoint | `/` |
| Expected | Homepage returns HTTP 200 and includes `X-Content-Type-Options` |
| Latest CI result | Pass |
| Scope | One response header only |

This check does not verify every security header, TLS configuration, authentication control, access-control rule, or vulnerability class.

## 4. Automation source

The executable tests are in:
- `tests/test_products_api.py`
- `tests/test_security.py`
- `tests/test_pages.py`

The workflow is:
- `.github/workflows/tests.yml`

The latest successful run and HTML artifact are linked from the [test execution report](test-execution-report.md).
