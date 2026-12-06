# Combined Catalogue Filter Test — Category + Stock Status

**Project:** Nafasat QA  
**Feature:** Combined category and stock availability filters  
**Execution evidence:** Screenshot supplied in chat on 06-Dec-2026

## Test case

| Test ID | Selected category | Additional filter | Expected result | Actual result | Status |
|---|---|---|---|---|---|
| COMBO-01 | Beds | In Stock Only | Only bed products that are in stock should be displayed | The catalogue displayed “Showing 1 result”. The only visible product was **Candle Bed Set**, labelled **IN STOCK**, priced at **PKR 265,000**. | Pass (based on visible result) |

## Interpretation

- The user selected **Beds**, not Sofas, for this combined-filter test.
- The **In Stock Only** checkbox was enabled.
- The result count reduced to one product.
- The displayed product, Candle Bed Set, belongs to the Beds category and carries the **IN STOCK** label.
- This is consistent with the expected intersection of the Beds category and in-stock status filters.
- This screenshot verifies this specific combination only. It does not establish that every possible combination of filters has been tested.
- No defect was identified in this observed test.

## Evidence

Screenshot supplied in chat on 06-Dec-2026 showing:
- **BEDS** selected
- **IN STOCK ONLY** checked
- “SHOWING 1 RESULT”
- Candle Bed Set, labelled **IN STOCK**, priced at **PKR 265,000**
