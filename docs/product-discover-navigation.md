# Test Case: Product Discover Navigation

**Project:** Nafasat QA  
**Feature:** Open product details from catalogue  
**Evidence:** Two screenshots supplied in chat on 06-Dec-2026

## Test execution

| Field | Value |
|---|---|
| Test ID | NAV-01 |
| Starting page | Catalogue |
| Selected product | The Diamond Base Coffee & Accent Table Set |
| Action | Click **Discover** on the product card |

## Expected result

Clicking **Discover** should open the details page for the selected product. The details page should show the same product identity and key information as the catalogue card.

## Actual result

The second screenshot shows the product details page with:
- Product name: **The Diamond Base Coffee & Accent Table Set**
- Category: Tables
- Price: **PKR 70,000**
- Availability: **In Stock**
- Product image matching the selected catalogue card
- Product description and item details

The browser status preview in the catalogue screenshot also shows a product-specific Nafasat URL when hovering over the selected product card's Discover area.

## Result

**Pass — based on the supplied screenshots.** The product details page corresponds to the selected catalogue item: the name, price, category, stock status, and image are consistent.

The screenshots support verification of the navigation destination and displayed product information. They do not independently verify every gallery control or any add-to-bag/checkout behaviour.
