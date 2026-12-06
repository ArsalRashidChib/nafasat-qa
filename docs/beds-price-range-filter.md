# Test Case: Beds Category + Price Range

**Project:** Nafasat QA  
**Feature:** Combined category and price filters  
**Evidence:** Screenshot supplied in chat on 06-Dec-2026

## Test execution

| Field | Value |
|---|---|
| Test ID | COMBO-02 |
| Category | Beds |
| Minimum price | PKR 200,000 |
| Maximum price | PKR 300,000 |
| In Stock Only | Not selected |
| Promotional Pieces | Not selected |

## Expected result

Display all bed products priced between PKR 200,000 and PKR 300,000, regardless of stock status.

## Actual result

The catalogue displayed **3 results**:

| Product | Price | Stock status |
|---|---:|---|
| Candle Bed Set | PKR 265,000 | In Stock |
| D-Style Bed Set | PKR 250,000 | Sold Out |
| Cane Bed Set | PKR 290,000 | Sold Out |

## Result

**Pass — based on the visible results.** All three displayed products are in the Beds category and their prices fall within the selected range. The result includes both in-stock and sold-out items, which is consistent with leaving **In Stock Only** unchecked.

This test verifies this particular category-and-price combination; it does not prove all price boundaries or other filter combinations.
