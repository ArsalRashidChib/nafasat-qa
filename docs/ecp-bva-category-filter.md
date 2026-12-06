# ECP and BVA — Catalogue Category Filter

**Project:** Nafasat QA  
**Feature:** Catalogue category filter  
**Execution evidence:** Screenshot supplied in chat on 06-Dec-2026

## 1. Observed test

| Test ID | Selected category | Observed result count | Actual result | Status |
|---|---|---:|---|---|
| CAT-01 | Sofas | 11 | The catalogue displayed “Showing 11 results”. The visible product cards were sofa products, including The Serenade Lounge Sofa Set, Lining Bouclé Sofa Set, and Inlay Sofa Set. | Pass (based on visible results) |

## 2. Preliminary ECP classes

| Equivalence class | Example | Status |
|---|---|---|
| Category containing products | Sofas | Tested: 11 results displayed |
| Category with no products | Not yet identified | Not Run |
| All categories / no category restriction | All | Not Run in this category-filter sequence |
| Switching between categories | Sofas → Tables | Not Run |

## 3. Preliminary BVA / additional checks

Category selection is a discrete choice rather than a numeric input, so classic numeric boundary-value analysis does not directly apply. Useful robustness and state-transition checks include:

| Test ID | Action | Purpose | Status |
|---|---|---|---|
| CAT-01 | Select Sofas | Confirm only sofa-category products are shown | Pass: 11 results; visible cards are sofas |
| CAT-02 | Select Tables | Confirm the result set changes to table products | Not Run |
| CAT-03 | Select All | Confirm the full catalogue is restored | Not Run |
| CAT-04 | Select another category after Sofas | Check that the previous category is replaced correctly | Not Run |

## 4. Interpretation

- Selecting **SOFAS** changed the catalogue count to 11 results.
- The visible product cards show sofa-related products, which is consistent with the selected category.
- The screenshot does not show all 11 products at once, so the category correctness of every result has not yet been verified.
- No defect is identified from this observation.

## 5. Evidence

Screenshot supplied in chat on 06-Dec-2026 showing the **SOFAS** category highlighted and “SHOWING 11 RESULTS”, with visible sofa product cards.
