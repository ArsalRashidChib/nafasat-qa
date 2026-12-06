# ECP and BVA — Catalogue Price Filters

**Project:** Nafasat QA  
**Feature:** Catalogue minimum and maximum price filters (PKR)  
**Execution evidence:** Screenshots supplied in chat on 06-Dec-2026

## 1. Observed behaviour

The following outcomes are visible in the supplied screenshots. These are observations, not assumptions about the intended business rules.

| Case | Minimum (PKR) | Maximum (PKR) | Observed result count | Observation |
|---|---:|---:|---:|---|
| PRICE-OBS-01 | 100,000 | 200,000 | 7 | Seven products displayed within the selected range. Visible examples include PKR 125,000, PKR 160,000 and PKR 200,000. |
| PRICE-OBS-02 | 200,000 | 100,000 | 0 | No products displayed; page showed an empty-selection message. |
| PRICE-OBS-03 | 0 | 200,000 | 31 | Thirty-one products displayed. |
| PRICE-OBS-04 | Empty | Empty | 47 | All 47 catalogue results displayed. |

## 2. Equivalence Class Partitioning (ECP)

These are preliminary input classes based on the observed controls. The exact accepted numeric range, treatment of negative values, decimals, and non-numeric input has not yet been verified.

| Field / class | Example | Classification | Evidence / note |
|---|---:|---|---|
| Both fields blank | Min blank, Max blank | Default / unfiltered | 47 results observed. |
| Minimum lower than maximum | 100000–200000 | Candidate valid class | 7 results observed. |
| Minimum equals maximum | 100000–100000 | Not yet tested | Expected handling is unknown. |
| Minimum greater than maximum | 200000–100000 | Invalid-range candidate | 0 results and empty-selection message observed; no explicit validation message shown. |
| Minimum is zero | 0–200000 | Candidate valid class | 31 results observed. |
| Negative minimum | -1–200000 | Not tested | Acceptance and expected behaviour unknown. |
| Non-numeric input | abc–200000 | Not tested | Input control may restrict entry; verify manually. |
| Decimal input | 100000.50–200000 | Not tested | Decimal handling and rounding are unknown. |

## 3. Boundary Value Analysis (BVA) — proposed tests

Do not mark these as passed until they have been executed. The exact minimum and maximum permitted values are not documented yet, so these are exploratory boundary probes rather than confirmed requirement-based boundaries.

| Test ID | Minimum | Maximum | Purpose | Status |
|---|---:|---:|---|---|
| BVA-PRICE-01 | 0 | 200000 | Check zero as a lower-bound candidate | Observed: 31 results |
| BVA-PRICE-02 | 1 | 200000 | Check just above zero | Not Run |
| BVA-PRICE-03 | -1 | 200000 | Check just below zero | Not Run |
| BVA-PRICE-04 | 100000 | 200000 | Check a normal ordered range | Observed: 7 results |
| BVA-PRICE-05 | 200000 | 200000 | Check equal boundaries | Not Run |
| BVA-PRICE-06 | 200001 | 200000 | Check minimum just above maximum | Not Run |

## 4. Important interpretation

- The screenshots establish the displayed result counts only; they do not establish the complete correctness of the underlying product filtering.
- The 200,000–100,000 input produced zero results, but the interface did not visibly explain that the range was reversed. Confirm whether this is intended validation behaviour before logging a defect.
- The 0–200,000 range returned 31 results, while blank fields returned 47. This is consistent with the price filter narrowing the catalogue, but product-by-product correctness has not been independently verified.
- No test has yet established the permitted minimum or maximum price, or how the application handles negative, decimal, or malformed values.

## 5. Next execution

Run the remaining exploratory cases in section 3, one at a time, and record the exact result count or validation message. Clear filters between cases to avoid carrying state from a previous test.