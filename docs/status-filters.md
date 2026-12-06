# ECP and BVA — Catalogue Stock and Promotion Filters

**Project:** Nafasat QA  
**Feature:** Catalogue status filters  
**Execution evidence:** Screenshots supplied in chat on 06-Dec-2026

## 1. Observed tests

| Test ID | Selected filters | Observed result count | Actual result | Status |
|---|---|---:|---|---|
| STATUS-01 | All categories + In Stock Only | 44 | The catalogue displayed “Showing 44 results”. The visible product cards were labelled “IN STOCK”. The unfiltered catalogue contains 47 products. | Pass (based on observed count and visible labels) |
| STATUS-02 | Others category + Promotional Pieces | 0 | The catalogue displayed “Showing 0 results” and the empty-state message. The Others category was also selected in this screenshot. | Partial: confirms zero promotional products within Others only; global promotion filter not yet isolated |

## 2. Preliminary equivalence classes

| Equivalence class | Example | Status |
|---|---|---|
| In-stock products | In Stock Only selected | Tested: 44 results |
| Products not in stock | Difference between 47 total and 44 in-stock results | 3 products inferred to be out of stock; individual records not exhaustively checked |
| Promotional products within Others | Others + Promotional Pieces | Tested: 0 results |
| Promotional products across all categories | All + Promotional Pieces | Not Run; required to confirm whether there are no promotional products anywhere in the catalogue |

## 3. Interpretation

- The unfiltered catalogue previously displayed 47 results.
- Selecting **In Stock Only** displayed 44 results, a difference of 3. This is consistent with three products being out of stock.
- The visible cards in the in-stock screenshot carry the **IN STOCK** label.
- Selecting **Promotional Pieces** while **Others** is also selected displayed zero results.
- The promotional screenshot does not establish that the entire catalogue has zero promotional products because the Others category remained selected.
- No defect is identified from these observations. The global promotional-filter behaviour remains unverified.

## 4. Follow-up required

Clear all filters, then select only **Promotional Pieces** while the category is **All**. Record the result count and screenshot. This isolates the promotion filter and confirms whether there are any promotional products across the full catalogue.

## 5. Evidence

Screenshots supplied in chat on 06-Dec-2026:
- **In Stock Only:** All category selected, checkbox enabled, “Showing 44 results”.
- **Promotional Pieces:** Others category highlighted, checkbox enabled, “Showing 0 results” and empty-state message.
