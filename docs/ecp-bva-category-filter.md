# ECP and BVA — Catalogue Category Filter

**Project:** Nafasat QA  
**Feature:** Catalogue category filter  
**Execution evidence:** Screenshots supplied in chat on 06-Dec-2026

## 1. Observed tests

| Test ID | Selected category | Observed result count | Actual result | Status |
|---|---|---:|---|---|
| CAT-01 | Sofas | 11 | The catalogue displayed “Showing 11 results”. Visible product cards were sofa products, including The Serenade Lounge Sofa Set, Lining Bouclé Sofa Set, and Inlay Sofa Set. | Pass (based on visible results) |
| CAT-02 | Tables | 16 | The catalogue displayed “Showing 16 results”. Visible cards included centre tables, a console table, and dining table products. | Pass (based on visible results) |
| CAT-03 | All | 47 | The catalogue displayed “Showing 47 results”. Visible cards included products from multiple categories. The **ALL** category was highlighted. | Pass (based on visible results) |
| CAT-04 | Beds | 4 | The catalogue displayed “Showing 4 results”. All four visible product cards were beds. One was marked **IN STOCK** and three were marked **SOLD OUT**. | Pass (based on visible results) |
| CAT-05 | Chairs | 0 | The catalogue displayed “Showing 0 results” and the empty-state message, “No pieces match your current selection.” | Pass: empty state shown; no chair products are currently listed |
| CAT-06 | Storage | 5 | The catalogue displayed “Showing 5 results”. Visible products included The Royal Chinioti Console, Corner White Chalk Table, and Beza Table, along with two further storage items. | Pass (based on visible results) |
| CAT-07 | Office | 0 | The catalogue displayed “Showing 0 results” and the empty-state message. No office products are currently listed. | Pass: empty state shown |
| CAT-08 | Others | 11 | The catalogue displayed “Showing 11 results”. Visible products included The Aura Archway Console & Mirror Set, The Gilded Oak & Acorn Botanical Vase Collection, and Wavy Floor Standing Mirror. | Pass (based on visible results) |

## 2. Equivalence partitioning (ECP)

| Equivalence class | Example | Status |
|---|---|---|
| Category containing many products | Tables | Tested: 16 results |
| Category containing products | Sofas | Tested: 11 results |
| Category containing a small result set | Storage | Tested: 5 results |
| Category containing a smaller result set | Beds | Tested: 4 results |
| Category with no products | Chairs | Tested: 0 results and empty state |
| Another category with no products | Office | Tested: 0 results and empty state |
| Other category containing products | Others | Tested: 11 results |
| All categories / no category restriction | All | Tested: 47 results |

## 3. BVA and additional checks

Category selection is a discrete choice rather than a numeric input, so classic numeric boundary-value analysis does not directly apply. The following state and empty-result checks were performed instead:

| Test ID | Action | Purpose | Status |
|---|---|---|---|
| CAT-01 | Select Sofas | Confirm sofa products are shown | Pass: 11 results |
| CAT-02 | Select Tables | Confirm table products are shown | Pass: 16 results |
| CAT-03 | Select All | Confirm the full catalogue is restored | Pass: 47 results |
| CAT-04 | Select Beds | Confirm bed products are shown | Pass: 4 results |
| CAT-05 | Select Chairs | Check handling of a category with no products | Pass: 0 results and empty state |
| CAT-06 | Select Storage | Confirm storage products are shown | Pass: 5 results |
| CAT-07 | Select Office | Check handling of another category with no products | Pass: 0 results and empty state |
| CAT-08 | Select Others | Confirm other-category products are shown | Pass: 11 results |

## 4. Interpretation

- The observed category result counts are: Sofas 11, Beds 4, Tables 16, Chairs 0, Storage 5, Office 0, and Others 11.
- The **ALL** view displays 47 results. The category counts with products add up to 47 (11 + 4 + 16 + 5 + 11).
- Chairs and Office currently have no listed products. Selecting either category displays the expected empty-state message rather than product cards.
- Visible product cards are consistent with their selected categories in the supplied screenshots.
- The Beds screenshot shows that category membership and stock status are separate: four beds are listed, while only one is marked in stock.
- The screenshots support that all displayed category selections return the observed result counts and that categories with no products are handled with an empty state.
- Not every product in each result set is visible in the screenshots, so the category correctness of every returned product has not been independently verified.
- No category-filter defect is identified from the supplied evidence. The empty categories are not defects because the catalogue currently has no products assigned to them.

## 5. Evidence

Screenshots supplied in chat on 06-Dec-2026:
- **SOFAS:** 11 results and visible sofa cards.
- **TABLES:** 16 results and visible table cards.
- **ALL:** 47 results and products from multiple categories.
- **BEDS:** 4 results and visible bed cards with stock labels.
- **CHAIRS:** 0 results and the empty-state message.
- **STORAGE:** 5 results and visible storage products.
- **OFFICE:** 0 results and the empty-state message.
- **OTHERS:** 11 results and visible other-category products.

## 6. Overall result

**Category filter testing: 8 category selections observed.** All supplied screenshots show the expected category result set or empty state. No defect was identified in this feature during these checks.
