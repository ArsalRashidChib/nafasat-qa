# Test Execution Report — Nafasat

**Project:** Nafasat e-commerce website  
**Course:** Software Testing & Quality Assurance — Fall 2026  
**Team:** Arsal Rashid Chib and Waqar Mumtaz  
**Target:** https://www.nafasat.co  
**Execution date:** 06 December 2026  
**Report status:** Initial consolidated execution report

## 1. Executive summary

Manual checks were performed on the public catalogue and product-browsing experience using screenshots and observed browser behaviour supplied during the test session. The documented scope includes search, category selection, price range, stock and promotional status, combined filters, reset behaviour, product navigation, product gallery, and image zoom.

The automated read-only suite was executed by GitHub Actions against the public website. The latest recorded workflow run completed successfully and uploaded the HTML report artifact.

**Automation result:** 6 tests passed, 0 failed, 0 skipped.  
**Manual result:** The documented screenshot-backed scenarios passed as described in their individual records. One planned navigation-link case remains Not Run.  
**Confirmed defects:** None recorded from the evidence reviewed.

This report does not claim that the whole website is defect-free. The checks cover only the features and conditions described below.

## 2. Manual execution summary

| Area | Test coverage / observed result | Result |
|---|---|---|
| Homepage | Homepage opened and public navigation/hero content displayed | Pass |
| Catalogue | Catalogue opened and displayed 47 products in the observed unfiltered state | Pass |
| Search | Search for Sofa returned 11 results; a non-matching query displayed the empty state | Pass |
| Category filter | All 47; Sofas 11; Beds 4; Tables 16; Chairs 0; Storage 5; Office 0; Others 11 | Pass for observed states |
| Price filter | 100,000–200,000 returned 7; 0–200,000 returned 31; 200,000–100,000 returned 0; equal 200,000–200,000 returned 1 | Observed; see price test notes |
| Stock filter | In Stock Only returned 44 from 47 total; three products are inferred to be out of stock from the difference | Pass for observed state |
| Promotional filter | Promotional Pieces returned 0 results across all categories | Pass for observed state |
| Combined filters | Beds + 200,000–300,000 returned 3; adding In Stock Only returned 1; Beds + In Stock Only returned 1 | Pass for observed states |
| Clear filters | Search, category, price and status controls reset; 47 results returned | Pass |
| Product navigation | Discover opened the selected product detail page with matching product name and price | Pass |
| Product image gallery | Two product images were available and alternate image was displayed | Pass for alternate-image display |
| Image zoom | Full-screen image viewer opened; close button returned to product details page | Pass |
| Responsive layout | Mobile catalogue and product detail layouts inspected at 404 × 1080; homepage/menu inspected at 508 × 1078 | Pass for visible layout checks |
| Additional navigation links | Planned test case TC-MAN-008 | Not Run |

Individual evidence and test details are recorded in the linked documents in the repository. Screenshots were supplied in the test conversation on 06-Dec-2026; not every screenshot has been committed as a repository file.

## 3. Automated execution summary

**Toolchain:** Python 3.12, Pytest, Requests, pytest-html, GitHub Actions  
**Workflow:** `.github/workflows/tests.yml`  
**Latest run:** [GitHub Actions run #37](https://github.com/ArsalRashidChib/nafasat-qa/actions/runs/47703068966)  
**Run conclusion:** Success  
**HTML report artifact:** `nafasat-qa-report` (uploaded; expires 20-Dec-2026)

| Automated test | What it checks | Result |
|---|---|---|
| Homepage availability | HTTP 200 and HTML content type | Pass |
| Catalogue availability | HTTP 200 and HTML content type | Pass |
| Public products API | HTTP 200, JSON content type and parseable list/object response | Pass |
| Selected internal fields | Checks product response for selected internal pricing/vendor fields | Pass |
| Security header | Checks for X-Content-Type-Options | Pass |
| Response-time observation | One homepage request completes below the project's 15-second threshold | Pass |

The automation uses read-only GET requests. It does not log in, place orders, submit checkout, upload files, send emails, or change production records.

## 4. API testing

The public `GET /api/products` endpoint was included in the automated suite. The checks verify the response status, JSON content type, JSON parsing, and selected response fields.

The selected field check looks for `buyingPrice`, `vendorDeliveryCost`, `vendor`, and `maxDiscountAllowed` in product objects. The automated run passed this check.

**Limitation:** This is a focused public-response check, not a full API contract, authorisation, penetration, or privacy audit. Private/admin views and write methods were deliberately excluded from production testing.

## 5. Performance observation

The automated suite records the elapsed time for one homepage GET request and checks that it is below a project threshold of 15 seconds.

**Result:** Pass in the latest recorded CI run.

This is a single-request observation from the GitHub-hosted runner. It is not a load test, stress test, capacity test, or a guarantee of performance for all users and networks.

## 6. Basic security observation

The automated suite checks whether the homepage response includes the `X-Content-Type-Options` header.

**Result:** Pass in the latest recorded CI run.

This is one basic response-header check only. It does not establish that all recommended security headers are configured or that the website has passed a comprehensive security assessment.

## 7. Defect summary

No confirmed application defects were recorded from the reviewed test evidence.

Some categories currently have no products:
- Chairs: 0 results
- Office: 0 results

These are documented as empty catalogue categories, not defects.

The promotional filter currently returns zero products across the catalogue. The evidence indicates that there are no promotional pieces at the time of testing; this is not recorded as a defect.

The reversed price range returns zero results and displays the empty-selection state. Whether the website should instead show a validation message is an unconfirmed requirement question, so it has not been logged as a defect.

## 8. Quality evaluation

The tested catalogue and product-browsing functions behaved consistently with the expected outcomes represented by the screenshots. The automated smoke checks also completed successfully.

For the tested scope, the observed quality is **satisfactory**:
- Public pages were accessible during the recorded CI run.
- The catalogue filters returned the documented result counts and empty states.
- Product discovery and image viewing worked in the observed cases.
- The public products endpoint returned a response that passed the selected structure and field checks.
- The basic security-header and single-request response-time checks passed.

This evaluation is limited by the number of cases, the time of execution, and the absence of full checkout, authentication, payment, accessibility, browser-compatibility, load, and comprehensive security testing.

## 9. Remaining limitations and recommendations

1. Execute TC-MAN-008 for the remaining selected public navigation links and record actual destinations.
2. Capture and commit the original screenshots to the repository if the course submission requires evidence files stored alongside the test cases.
3. If the course requires a formal third team member, confirm the group requirement with the instructor; this repository currently lists Arsal Rashid Chib and Waqar Mumtaz.
4. Repeat the test suite before final submission because the live website and product inventory may change.
5. Download and retain the GitHub Actions HTML artifact before its expiry date.
6. Do not extend live automation to checkout, login, admin, or write endpoints without an approved safe test environment.

## 10. Conclusion

The initial manual and automated test cycle for the selected Nafasat public catalogue and product-browsing scope has been documented. The latest GitHub Actions run succeeded with six automated checks passing and an HTML report artifact uploaded. No confirmed defects were identified from the evidence reviewed. The remaining Not Run item and the stated scope limitations should be retained in the academic submission rather than presented as completed tests.
