# ECP and BVA — Catalogue Category Filter

**Project:** Nafasat QA  
**Feature:** Catalogue category filter  
**Execution evidence:** Screenshots supplied in chat on 06-Dec-2026

## 1. Observed tests

| Test ID | Selected category | Observed result count | Actual result | Status |
|---|---|---:|---|---|
| CAT-01 | Sofas | 11 | The catalogue displayed “Showing 11 results”. The visible product cards were sofa products, including The Serenade Lounge Sofa Set, Lining Bouclé Sofa Set, and Inlay Sofa Set. | Pass (based on visible results) |
| CAT-02 | Tables | 16 | The catalogue displayed “Showing 16 results”. Visible cards included The Diamond Base Coffee & Accent Table Set, The Aurelia Floral Coffee & Accent Table Set, The Aurelia Floral Console Table, and dining table products. | Pass (based on visible results) |
| CAT-03 | All | 47 | The catalogue displayed “Showing 47 results”. The visible cards included products from different categories, such as a mirror and console, centre tables, and other furniture. The **ALL** category was highlighted. | Pass (based on visible results) |
| CAT-04 | Beds | 4 | The catalogue displayed “Showing 4 results”. All four visible product cards were beds. One was marked **IN STOCK** and three were marked **SOLD OUT**. The add-to-bag controls for sold-out products appeared disabled. | Pass for category filtering (based on visible results) |

## 2. Preliminary ECP classes

| Equivalence class | Example | Status |
|---|---|---|
| Category containing products | Sofas | Tested: 11 results displayed |
| Another category containing products | Tables | Tested: 16 results displayed |
| Category with a small result set | Beds | Tested: 4 results displayed |
| Category with no products | Not yet identified | Not Run |
| All categories / no category restriction | All | Tested: 47 results displayed |
| Switching between categories | Sofas → Tables → All → Beds | Tested: counts changed 11 → 16 → 47 → 4 and visible product categories changed accordingly |

## 3. Preliminary BVA / additional checks

Category selection is a discrete choice rather than a numeric input, so classic numeric boundary-value analysis does not directly apply. Useful robustness and state-transition checks include:

| Test ID | Action | Purpose | Status |
|---|---|---|---|
| CAT-01 | Select Sofas | Confirm only sofa-category products are shown | Pass: 11 results; visible cards are sofas |
| CAT-02 | Select Tables | Confirm the result set changes to table products | Pass: 16 results; visible cards are tables |
| CAT-03 | Select All | Confirm the full catalogue is restored | Pass: 47 results; visible cards span categories |
| CAT-04 | Select Beds | Confirm the result set changes to bed products, including a small result set | Pass: 4 results; visible cards are beds |
| CAT-05 | Switch between categories | Check that the previous category is replaced correctly | Pass for observed sequence: Sofas → Tables → All → Beds |

## 4. Interpretation

- Selecting **SOFAS** displayed 11 results.
- Selecting **TABLES** displayed 16 results.
- Selecting **ALL** restored the catalogue to 47 results.
- Selecting **BEDS** displayed 4 results.
- The visible product cards in each screenshot are consistent with the selected category or the all-products view.
- The Beds screenshot also shows that category membership and stock status are separate: four beds are listed, while only one is marked in stock.
- The sequence changed both the result count and visible product set, supporting that category selection and reset to **ALL** work correctly in the observed cases.
- The screenshots do not show every product in each result set, so the category correctness of all returned products has not been verified.
- No defect is identified in the category filter from these observations. The sold-out add-to-bag controls were not clicked or tested independently.

## 5. Evidence

- Screenshot supplied in chat on 06-Dec-2026 showing **SOFAS** highlighted and “SHOWING 11 RESULTS”, with visible sofa product cards.
- Screenshot supplied in chat on 06-Dec-2026 showing **TABLES** highlighted and “SHOWING 16 RESULTS”, with visible table product cards.
- Screenshot supplied in chat on 06-Dec-2026 showing **ALL** highlighted and “SHOWING 47 RESULTS”, with visible products from multiple categories.
- Screenshot supplied in chat on 06-Dec-2026 showing **BEDS** highlighted and “SHOWING 4 RESULTS”, with four visible bed product cards and their stock labels.
