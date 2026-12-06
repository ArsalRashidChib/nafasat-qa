# Test Case: Search Term + Non-Matching Category

**Project:** Nafasat QA  
**Feature:** Combined catalogue search and category filtering  
**Evidence:** Screenshot supplied in chat on 06-Dec-2026

## Test execution

| Field | Value |
|---|---|
| Test ID | COMBO-05 |
| Search term | Bed |
| Category | Tables |
| Minimum price | Not set |
| Maximum price | Not set |
| In Stock Only | Not selected |
| Promotional Pieces | Not selected |

## Expected result

Display no products because the search term **Bed** should not match products in the **Tables** category.

## Actual result

The catalogue displayed **0 results** and the message:

> No pieces match your current selection.

## Result

**Pass.** The zero-result state is consistent with the selected search term and category. The screenshot also shows that the empty-state message is displayed instead of product cards.

This verifies this specific non-matching search/category combination only.
