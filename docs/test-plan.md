# Software Test Plan — Nafasat

**Project:** Nafasat e-commerce website  
**Course:** Software Testing & Quality Assurance — Fall 2026  
**Prepared by:** Arsal Rashid Chib and Waqar Mumtaz  
**Document status:** Initial plan  
**Target:** https://www.nafasat.co

---

## 1. Purpose

This test plan defines the scope, approach, environment, responsibilities, and reporting process for testing the Nafasat website as an academic Software Testing & Quality Assurance project.

The goal is to evaluate selected user-facing functions and identify, record, and report defects using planned manual and automated checks.

## 2. Project overview

Nafasat is an online furniture store. This project focuses on publicly accessible website functionality, especially browsing the website, viewing the product catalogue, and reading public product data.

Testing will be performed carefully against the live website. Any activity that could create, change, or delete business data will be excluded from live-site automation.

## 3. Objectives

- Verify that selected public pages are accessible and load successfully.
- Check that catalogue and product information can be retrieved and displayed.
- Design manual test cases using equivalence class partitioning (ECP) and boundary value analysis (BVA) where applicable.
- Execute selected manual test cases and record expected and actual results.
- Run automated, read-only checks using Pytest and GitHub Actions.
- Perform basic API, response-time observation, and security-header checks.
- Record genuine defects with evidence, severity, and reproducible steps.
- Produce a test execution summary and quality evaluation.

## 4. Scope

### 4.1 In scope

| Area | Planned checks |
|---|---|
| Homepage | Availability, successful response, basic page rendering |
| Catalogue | Availability and ability to access the catalogue |
| Product browsing | Product listing and product detail navigation, where available |
| Public products API | Successful response, JSON format, basic response structure |
| Data exposure | Check selected public product responses for specific internal fields |
| Basic security | Inspect selected HTTP response headers |
| Performance observation | Record a small number of individual response times; not a load test |
| Automation | Run the read-only Pytest suite through GitHub Actions |
| Reporting | Test cases, execution results, defect records, screenshots and summary |

### 4.2 Out of scope

The following will not be tested against the live production website:

- Creating, editing, or deleting products.
- Creating real customer orders or completing checkout.
- Making payments or testing live payment transactions.
- Logging in with real administrator credentials or attempting password attacks.
- Changing customer, supplier, stock, or business records.
- Uploading files or sending real emails.
- Load, stress, or denial-of-service testing.
- Testing private/admin APIs without a separately approved safe test environment and test accounts.

## 5. Test approach

Testing will use a combination of the following methods:

### 5.1 Manual testing

The team will manually navigate selected public pages and execute documented test cases. Each test case will include an ID, objective, preconditions, steps, test data (where applicable), expected result, actual result, and status.

### 5.2 Equivalence Class Partitioning (ECP)

Input values will be divided into groups expected to behave similarly. Representative values from valid and invalid groups will be selected for testing.

### 5.3 Boundary Value Analysis (BVA)

Where a field has a known minimum, maximum, or length restriction, values at and around the boundaries will be selected. Boundaries will only be defined after the relevant field rules are confirmed.

### 5.4 API testing

The public products endpoint will be checked using read-only GET requests. Tests will verify the HTTP response, content type, JSON parsing, and selected response fields.

### 5.5 Automation

Pytest will execute the initial automated checks. GitHub Actions will run the suite on pushes, pull requests, and manual workflow dispatches. The workflow will generate an HTML report and upload it as an artifact.

### 5.6 Basic performance and security checks

A small number of individual GET requests will be timed. This is an observation only and must not be described as load or stress testing. Selected HTTP security headers will be inspected without claiming a complete security audit.

## 6. Test environment and tools

| Item | Environment / tool |
|---|---|
| Application under test | https://www.nafasat.co |
| Source repository | Nafasat application repository |
| QA repository | https://github.com/ArsalRashidChib/nafasat-qa |
| Automation language | Python |
| Test framework | Pytest |
| HTTP/API requests | Python Requests |
| HTML reporting | pytest-html |
| CI automation | GitHub Actions |
| Execution environment | GitHub-hosted Ubuntu runner |
| Python version in CI | Python 3.12 |

The initial automated suite has completed one successful GitHub Actions run: **6 passed, 0 failed, 0 skipped**. This is an initial baseline, not the final project result.

## 7. Test data and safety

- Use publicly visible website content and non-sensitive sample inputs.
- Do not include real customer personal information, payment details, passwords, or private business data in test evidence.
- Automated production checks must remain low-volume and read-only.
- Use only GET requests in the live-site automated suite unless a separate safe environment and explicit approval are established.
- Do not invent test outcomes or defects. Record only what was actually observed.

## 8. Roles and responsibilities

| Team member | Responsibility |
|---|---|
| Arsal Rashid Chib | Test planning, automation setup, API checks, execution coordination and report preparation |
| Waqar Mumtaz | Manual test execution, test-case review, evidence collection and defect documentation |

Both members will review test cases and final findings. Responsibilities may be adjusted as the project progresses.

## 9. Entry criteria

Testing may begin when:

- The target website is reachable.
- The test scope and safety restrictions are understood.
- Test cases and expected outcomes have been documented.
- Required tools and dependencies are available.
- Any test data needed for a case is prepared and does not contain sensitive information.

## 10. Exit criteria

The planned test cycle may be considered complete when:

- All selected test cases have an execution status.
- Failed cases have been reviewed and, where possible, reproduced.
- Genuine defects have been documented with evidence.
- Automated test results and the HTML report have been saved.
- Limitations and untested areas are clearly stated.
- A final test summary and quality evaluation have been prepared.

A test cycle can be completed even when defects remain open, provided they are documented accurately.

## 11. Defect reporting

Each confirmed defect should include:

- Defect ID and short title.
- Affected page or feature.
- Preconditions and reproducible steps.
- Expected result and actual result.
- Severity and priority.
- Screenshot or other supporting evidence.
- Current status (for example: Open, In Progress, Fixed, or Retested).

Severity will describe the impact of the defect. Priority will describe how urgently it should be addressed. Suspected issues must be labelled as unconfirmed until reproduced.

## 12. Risks and limitations

| Risk / limitation | Mitigation |
|---|---|
| Live website changes during testing | Record execution date/time and retest important cases |
| Network or hosting interruptions | Record environment details and retry cautiously |
| Production data could be affected by write operations | Keep live automation read-only |
| Some expected behaviours or input limits may not be documented | Confirm rules before defining BVA/ECP boundaries |
| A small response-time sample is not representative of all users | Report it as a limited observation only |
| Passing automated checks cover only selected conditions | Combine automation with manual testing and state coverage limits |

## 13. Deliverables

1. Software Test Plan.
2. Manual test-case document.
3. ECP and BVA test-case design.
4. Manual execution record.
5. Automated Pytest source files and GitHub Actions workflow.
6. HTML automation report.
7. Defect log with evidence, where genuine defects are found.
8. Final test execution summary and quality evaluation.

## 14. Approval and review

This is the initial test plan and may be updated when the team confirms additional application behaviour, test data rules, or course requirements.

| Prepared by | Review |
|---|---|
| Arsal Rashid Chib | Pending team review |
| Waqar Mumtaz | Pending team review |
