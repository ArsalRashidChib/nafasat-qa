# ECP and BVA — Catalogue Stock and Promotion Filters

**Project:** Nafasat QA  
**Feature:** Catalogue status filters  
**Execution evidence:** Screenshots supplied in chat on 06-Dec-2026

## 1. Observed tests

| Test ID | Selected filters | Observed result count | Actual result | Status |
|---|---|---:|---|---|
| STATUS-01 | All categories + In Stock Only | 44 | The catalogue displayed “Showing 44 results”. The visible product cards were labelled “IN STOCK”. The unfiltered catalogue contains 47 products. | Pass (based on observed count and visible labels) |
| STATUS-02 | Others category + Promotional Pieces | 0 | The catalogue displayed “Showing 0 results” and the empty-state message. The Others category was also selected in this screenshot. | Pass for this combined filter state |
| STATUS-03 | All categories + Promotional Pieces | 0 | The **ALL** category was selected, only **Promotional Pieces** was checked, and the catalogue displayed “Showing 0 results” with the empty-state message. | Pass: global promotional filter returns zero products |

## 2. Equivalence classes

| Equivalence class | Example | Status |
|---|---|---|
| In-stock products | In Stock Only selected | Tested: 44 results |
| Products not in stock | Difference between 47 total and 44 in-stock results | 3 products inferred to be out of stock; individual records not exhaustively checked |
| Promotional products within Others | Others + Promotional Pieces | Tested: 0 results |
| Promotional products across all categories | All + Promotional Pieces | Tested: 0 results |

## 3. Interpretation

- The unfiltered catalogue previously displayed 47 results.
- Selecting **In Stock Only** displayed 44 results, a difference of 3. This is consistent with three products being out of stock.
- The visible cards in the in-stock screenshot carry the **IN STOCK** label.
- Selecting **Promotional Pieces** with **Others** selected displayed zero results.
- A separate test with **ALL** selected and only **Promotional Pieces** enabled also displayed zero results. This confirms that no products are currently returned as promotional across the full catalogue.
- No defect is identified in the stock or promotion filters from these observations.
- The screenshots show result counts and visible labels, but do not independently verify every product's stock or promotional flag in the underlying data.

## 4. Evidence

Screenshots supplied in chat on 06-Dec-2026:
- **In Stock Only:** All category selected, checkbox enabled, “Showing 44 results”.
- **Promotional Pieces:** Others category highlighted, checkbox enabled, “Showing 0 results” and empty-state message.
- **Global Promotional Pieces:** All category selected, only promotional checkbox enabled, “Showing 0 results” and empty-state message.

## 5. Overall result

**Stock and promotion filter testing:** 3 observed filter states. The in-stock filter returned 44 products; the global promotional filter returned zero products and displayed the expected empty state. No defect was identified from the supplied evidence.
