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
| Non-numeric input | abc–200000 | Not applicable through normal keyboard entry | The minimum field uses a numeric spinner control and did not allow alphabetic characters to be entered. |
| Decimal input | 100000.50–200000 | Not tested | Decimal handling and rounding are unknown. |

## 3. Boundary Value Analysis (BVA) — proposed tests

Do not mark these as passed until they have been executed. The exact minimum and maximum permitted values are not documented yet, so these are exploratory boundary probes rather than confirmed requirement-based boundaries.

| Test ID | Minimum | Maximum | Purpose | Status |
|---|---:|---:|---|---|
| BVA-PRICE-01 | 0 | 200000 | Check zero as a lower-bound candidate | Observed: 31 results |
| BVA-PRICE-02 | 1 | 200000 | Check just above zero | Observed: 31 results |
| BVA-PRICE-03 | -1 | 200000 | Check just below zero | Observed: 31 results; negative value accepted in field |
| BVA-PRICE-04 | 100000 | 200000 | Check a normal ordered range | Observed: 7 results |
| BVA-PRICE-05 | 200000 | 200000 | Check equal boundaries | Observed: 1 result (PKR 200,000 product) |
| BVA-PRICE-06 | 200001 | 200000 | Check minimum just above maximum | Observed: 0 results and empty-selection message |

## 4. Additional observed results

| Case | Minimum (PKR) | Maximum (PKR) | Observed result count | Observation |
|---|---:|---:|---:|---|
| BVA-PRICE-02 | 1 | 200,000 | 31 | Same result count as the 0–200,000 range. |
| BVA-PRICE-03 | -1 | 200,000 | 31 | The number input accepted -1 and the catalogue displayed 31 results. |
| BVA-PRICE-05 | 200,000 | 200,000 | 1 | One product priced at PKR 200,000 was displayed. |
| BVA-PRICE-06 | 200,001 | 200,000 | 0 | No products matched; an empty-selection message was displayed. |
| BVA-PRICE-07 | 100,000.50 | 200,000 | 7 | Decimal value was accepted in the minimum field; seven products were displayed. |
| ECP-PRICE-08 | abc | 200,000 | Not applicable | Numeric input control prevented alphabetic characters from being entered; invalid text cannot be submitted through normal keyboard input. |

Evidence: screenshots supplied in chat on 06-Dec-2026, including the numeric input control rejecting alphabetic typing.

## 5. Important interpretation

- The screenshots establish the displayed result counts only; they do not establish the complete correctness of the underlying product filtering.
- The 200,000–100,000 input produced zero results, but the interface did not visibly explain that the range was reversed. Confirm whether this is intended validation behaviour before logging a defect.
- The 0–200,000 range returned 31 results, while blank fields returned 47. This is consistent with the price filter narrowing the catalogue, but product-by-product correctness has not been independently verified.
- The minimum field accepted -1 in the observed test, and the result count remained 31. This suggests the negative lower bound did not exclude additional products in this range; it does not prove that negative prices are supported as valid business input.
- Equal minimum and maximum values returned one product at PKR 200,000, indicating the upper and lower bounds appear inclusive for this observed product.
- A reversed range returned zero products rather than a visible validation message. Whether that is intended remains unconfirmed.
- The decimal value 100,000.50 was accepted in the minimum field and returned seven results, matching the 100,000–200,000 whole-number range. This does not establish whether prices are compared at full decimal precision or rounded internally.
- The numeric spinner control prevents alphabetic characters from being entered through normal keyboard input. This is client-side input restriction evidence; it does not establish how the underlying application handles a manipulated request.

## 6. Next execution

Run the remaining exploratory cases in section 3, one at a time, and record the exact result count or validation message. Clear filters between cases to avoid carrying state from a previous test.