# Test Case: Search Term + Category Filter

**Project:** Nafasat QA  
**Feature:** Combined catalogue search and category filtering  
**Evidence:** Screenshot supplied in chat on 06-Dec-2026

## Test execution

| Field | Value |
|---|---|
| Test ID | COMBO-04 |
| Search term | Bed |
| Category | Beds |
| Minimum price | Not set |
| Maximum price | Not set |
| In Stock Only | Not selected |
| Promotional Pieces | Not selected |

## Expected result

Display products that match the search term **Bed** and belong to the **Beds** category. Stock status should not restrict results because **In Stock Only** is unchecked.

## Actual result

The catalogue displayed **4 results**. The visible product cards include:

| Product | Price | Stock status |
|---|---:|---|
| Candle Bed Set | PKR 265,000 | In Stock |
| D-Style Bed Set | PKR 250,000 | Sold Out |
| Cane Bed Set | PKR 290,000 | Sold Out |
| Fourth bed product | Not fully visible in screenshot | Sold Out badge visible |

## Result

**Pass — based on the visible screenshot.** The search and Beds category are active together, and the results shown are bed products. Both in-stock and sold-out products appear, consistent with leaving **In Stock Only** unchecked.

The screenshot shows four results, but the fourth product's name and price are cut off. Those details should not be recorded until a full view is captured.
