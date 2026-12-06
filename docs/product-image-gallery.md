# Test Case: Product Image Gallery Navigation

**Project:** Nafasat QA  
**Feature:** Product image gallery / image navigation  
**Evidence:** Two screenshots supplied in chat on 06-Dec-2026

## Test execution

| Field | Value |
|---|---|
| Test ID | GALLERY-01 |
| Product | The Diamond Base Coffee & Accent Table Set |
| Gallery images | 2 (as indicated by the lightbox counter) |
| Action observed | Open image viewer and navigate/display the alternate product image |

## Expected result

The product gallery should allow the user to view the available product images. Navigation should display the alternate image without changing the selected product.

## Actual result

The screenshots show:
- The image viewer displays a **1 / 2** counter and previous/next arrow controls.
- The product details page displays an alternate photograph of the same Diamond Base Coffee & Accent Table Set.
- The product name and price remain **The Diamond Base Coffee & Accent Table Set — PKR 70,000**.

## Result

**Pass for alternate-image display.** The supplied screenshots show two gallery images and the alternate image displayed on the same product details page.

**Coverage note:** The screenshots do not conclusively demonstrate that both arrow directions were clicked and tested, nor do they verify wrap-around behaviour. Those behaviours remain untested.
