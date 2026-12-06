# Test Case: Clear All Filters Restores Full Catalogue

**Project:** Nafasat QA  
**Feature:** Clear All Filters / Reset catalogue filters  
**Evidence:** Screenshot supplied in chat on 06-Dec-2026

## Test execution

| Field | Value |
|---|---|
| Test ID | RESET-01 |
| Search term | Empty |
| Category | All |
| Minimum price | Empty |
| Maximum price | Empty |
| In Stock Only | Not selected |
| Promotional Pieces | Not selected |

## Expected result

Clicking **Clear All Filters** should remove the active search, category, price, and status filters and restore the unfiltered catalogue.

## Actual result

The screenshot shows:
- Search field is empty.
- **All** is selected under Categories.
- Minimum and maximum price fields are empty.
- Both status checkboxes are unchecked.
- Catalogue displays **47 results**.

## Result

**Pass.** The visible filter controls are reset to their default state and the catalogue displays 47 results. This is consistent with the expected behaviour of Clear All Filters.

The 47-result count is the observed count at the time of this test, not a permanent expected total.
