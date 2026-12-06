# ECP and BVA — Catalogue Category Filter

**Project:** Nafasat QA  
**Feature:** Catalogue category filter  
**Execution evidence:** Screenshots supplied in chat on 06-Dec-2026

## 1. Observed tests

| Test ID | Selected category | Observed result count | Actual result | Status |
|---|---|---:|---|---|
| CAT-01 | Sofas | 11 | The catalogue displayed “Showing 11 results”. The visible product cards were sofa products, including The Serenade Lounge Sofa Set, Lining Bouclé Sofa Set, and Inlay Sofa Set. | Pass (based on visible results) |
| CAT-02 | Tables | 16 | The catalogue displayed “Showing 16 results”. Visible cards included The Diamond Base Coffee & Accent Table Set, The Aurelia Floral Coffee & Accent Table Set, The Aurelia Floral Console Table, and dining table products. | Pass (based on visible results) |

## 2. Preliminary ECP classes

| Equivalence class | Example | Status |
|---|---|---|
| Category containing products | Sofas | Tested: 11 results displayed |
| Another category containing products | Tables | Tested: 16 results displayed |
| Category with no products | Not yet identified | Not Run |
| All categories / no category restriction | All | Not Run in this category-filter sequence |
| Switching between categories | Sofas → Tables | Tested: result count changed from 11 to 16 and visible products changed to tables |

## 3. Preliminary BVA / additional checks

Category selection is a discrete choice rather than a numeric input, so classic numeric boundary-value analysis does not directly apply. Useful robustness and state-transition checks include:

| Test ID | Action | Purpose | Status |
|---|---|---|---|
| CAT-01 | Select Sofas | Confirm only sofa-category products are shown | Pass: 11 results; visible cards are sofas |
| CAT-02 | Select Tables | Confirm the result set changes to table products | Pass: 16 results; visible cards are tables |
| CAT-03 | Select All | Confirm the full catalogue is restored | Not Run |
| CAT-04 | Select another category after Sofas | Check that the previous category is replaced correctly | Pass for Sofas → Tables |

## 4. Interpretation

- Selecting **SOFAS** displayed 11 results.
- Selecting **TABLES** displayed 16 results.
- The visible product cards in each screenshot are consistent with the selected category.
- The category switch changed both the result count and the visible product set, supporting that the category filter updates correctly.
- The screenshots do not show every product in either result set, so the category correctness of all returned products has not been verified.
- No defect is identified from these observations.

## 5. Evidence

- Screenshot supplied in chat on 06-Dec-2026 showing **SOFAS** highlighted and “SHOWING 11 RESULTS”, with visible sofa product cards.
- Screenshot supplied in chat on 06-Dec-2026 showing **TABLES** highlighted and “SHOWING 16 RESULTS”, with visible table product cards.
