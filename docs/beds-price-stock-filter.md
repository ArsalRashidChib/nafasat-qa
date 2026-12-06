# Test Case: Beds + Price Range + In Stock Only

**Project:** Nafasat QA  
**Feature:** Combined category, price, and stock filters  
**Evidence:** Screenshot supplied in chat on 06-Dec-2026

## Test execution

| Field | Value |
|---|---|
| Test ID | COMBO-03 |
| Category | Beds |
| Minimum price | PKR 200,000 |
| Maximum price | PKR 300,000 |
| In Stock Only | Selected |
| Promotional Pieces | Not selected |

## Expected result

Display only bed products priced between PKR 200,000 and PKR 300,000 that are currently in stock.

## Actual result

The catalogue displayed **1 result**:

| Product | Price | Stock status |
|---|---:|---|
| Candle Bed Set | PKR 265,000 | In Stock |

The two sold-out beds visible in the previous test are no longer displayed.

## Result

**Pass — based on the visible results.** The only displayed product belongs to the Beds category, falls within the selected price range, and is marked In Stock. This is consistent with all three selected filters.

This test verifies this particular combination only; it does not prove every possible filter combination or price boundary.
