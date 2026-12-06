# Manual Test Cases — Nafasat

**Project:** Nafasat e-commerce website  
**Course:** Software Testing & Quality Assurance — Fall 2026  
**Prepared by:** Arsal Rashid Chib and Waqar Mumtaz  
**Target:** https://www.nafasat.co  
**Document status:** Initial execution recorded for TC-MAN-001 to TC-MAN-004

> Important: The expected results below are proposed checks. Record actual results only after executing each case on the website. Do not mark a case Passed or Failed before testing it.

## 1. Execution instructions

1. Open the target website in a browser.
2. Execute each case in the order listed, unless its preconditions say otherwise.
3. Record the date, browser, and any relevant test data.
4. Compare the observed behaviour with the expected result.
5. Set the status to Pass, Fail, Blocked, or Not Run.
6. For a failure, capture a screenshot and record reproducible steps in the defect log.

### Status definitions
- **Not Run:** The test has not been executed.
- **Pass:** Actual behaviour matches the expected result.
- **Fail:** Actual behaviour does not match the expected result.
- **Blocked:** The test could not be completed because of an external dependency or unavailable feature.

## 2. Manual test cases

### TC-MAN-001 — Open homepage
| Field | Details |
|---|---|
| Objective | Verify that the public homepage can be opened. |
| Preconditions | Internet connection and a supported browser. |
| Steps | 1. Open a new browser tab. 2. Enter https://www.nafasat.co. 3. Press Enter. |
| Expected result | The browser loads the Nafasat homepage without a browser error. |
| Actual result | Homepage loaded and displayed the Nafasat hero section and public navigation. |
| Status | Pass |
| Evidence | Homepage screenshot supplied in chat on 06-Dec-2026. |

### TC-MAN-002 — Navigate to catalogue
| Field | Details |
|---|---|
| Objective | Verify that a visitor can access the product catalogue. |
| Preconditions | Homepage is accessible. |
| Steps | 1. Open the homepage. 2. Locate the catalogue navigation option or open https://www.nafasat.co/catalog. 3. Open the catalogue. |
| Expected result | The catalogue page opens and presents its available content, or an appropriate empty state if no items are available. |
| Actual result | Catalogue opened and displayed 47 results, category filters, price fields, stock filters, product cards, and prices. |
| Status | Pass |
| Evidence | Catalogue screenshot supplied in chat on 06-Dec-2026. |

### TC-MAN-003 — Open a product from the catalogue
| Field | Details |
|---|---|
| Objective | Verify that a visitor can open a product from the catalogue. |
| Preconditions | Catalogue is accessible and at least one product is displayed. |
| Steps | 1. Open /catalog. 2. Select any visible product. 3. Wait for the product page to load. |
| Expected result | The selected product detail page opens and corresponds to the product selected. |
| Actual result | The selected product detail page opened for “The Serenade Lounge Sofa Set” and matched the selected product. |
| Status | Pass |
| Evidence | Product detail screenshot supplied in chat on 06-Dec-2026; URL contains the product slug and identifier. |

### TC-MAN-004 — Verify product information
| Field | Details |
|---|---|
| Objective | Check that the product detail page presents its available product information. |
| Preconditions | A product detail page can be opened. |
| Steps | 1. Open a product from the catalogue. 2. Inspect the title, images, price, description, and other information displayed. 3. Note missing or inconsistent information. |
| Expected result | Product information that the page is designed to display is visible and associated with the selected product. Optional fields are not assumed to exist for every product. |
| Actual result | The product page displayed its title, main image, in-stock label, price (PKR 390,000), description, and included-item details. |
| Status | Pass |
| Evidence | Product detail screenshot supplied in chat on 06-Dec-2026. |

### TC-MAN-005 — Navigate back from product detail
| Field | Details |
|---|---|
| Objective | Verify that a visitor can return from a product page to the catalogue. |
| Preconditions | A product detail page was opened from the catalogue. |
| Steps | 1. Open a product from /catalog. 2. Use the browser Back button. |
| Expected result | The browser returns to the previous catalogue view without an unexpected error. |
| Actual result | Browser Back returned to the catalogue page. The catalogue product listing was visible. |
| Status | Pass |
| Evidence | Screenshot supplied in chat on 06-Dec-2026 showing the catalogue after browser Back. |

### TC-MAN-006 — Refresh a product detail page
| Field | Details |
|---|---|
| Objective | Check whether a product detail URL can be loaded again directly. |
| Preconditions | A valid product detail URL is available from TC-MAN-003. |
| Steps | 1. Copy the product detail URL. 2. Refresh the page. 3. If practical, open the copied URL in a new tab. |
| Expected result | The same product detail page loads again, or the site displays a clear response if the product is no longer available. |
| Actual result | The product detail URL reloaded successfully and the same product information remained visible after refresh. |
| Status | Pass |
| Evidence | Screenshot supplied in chat on 06-Dec-2026 showing the refreshed product detail page. |

### TC-MAN-007 — Check layout at a mobile viewport
| Field | Details |
|---|---|
| Objective | Observe whether key public pages remain usable at a narrow screen width. |
| Preconditions | Browser developer tools are available. |
| Steps | 1. Open the homepage. 2. Enable device emulation in developer tools. 3. Select a common mobile viewport. 4. Inspect the homepage, catalogue, and one product detail page. |
| Expected result | Main content remains readable and usable; important content and navigation are not unintentionally clipped or overlapping. |
| Actual result | At a responsive viewport of 404 × 1080, the catalogue displayed a single-column product card with its image, title, and price. The product detail page displayed the product image, title, price, description, specifications area, and a visible Add to Bag bar. No obvious horizontal overflow or overlapping content was visible in the supplied screenshots. The homepage and mobile menu were also inspected earlier at 508 × 1078. |
| Status | Pass |
| Evidence | Mobile homepage/menu screenshots at 508 × 1078 and catalogue/product screenshots at 404 × 1080 supplied in chat on 06-Dec-2026. |

### TC-MAN-008 — Check visible navigation links
| Field | Details |
|---|---|
| Objective | Verify that visible public navigation links respond correctly. |
| Preconditions | Homepage is accessible. |
| Steps | 1. Open the homepage. 2. Identify visible public navigation links. 3. Open each selected link. 4. Record its destination and result. |
| Expected result | Each tested link navigates to its intended public destination or provides a clear response if unavailable. |
| Actual result | Pending execution. |
| Status | Not Run |
| Evidence | Record the link label, destination URL, and screenshot for failures. |

## 3. Execution record

Initial execution record based on the three screenshots supplied on 06-Dec-2026. Cases not evidenced remain Not Run.

| Test Case ID | Execution date | Actual result | Status | Evidence reference |
|---|---|---|---|---|
| TC-MAN-001 | 06-Dec-2026 | Homepage loaded and hero/navigation visible | Pass | Homepage screenshot |
| TC-MAN-002 | 06-Dec-2026 | Catalogue loaded and showed 47 results with filters and product cards | Pass | Catalogue screenshot |
| TC-MAN-003 | 06-Dec-2026 | Selected product detail page opened correctly | Pass | Product detail screenshot |
| TC-MAN-004 | 06-Dec-2026 | Product title, image, stock status, price, and description visible | Pass | Product detail screenshot |
| TC-MAN-005 | 06-Dec-2026 | Browser Back returned to the catalogue | Pass | Catalogue after Back screenshot |
| TC-MAN-006 | 06-Dec-2026 | Product detail page reloaded successfully after refresh | Pass | Refreshed product page screenshot |
| TC-MAN-007 | 06-Dec-2026 | Mobile homepage/menu, catalogue and product detail layouts inspected at responsive viewports; no obvious clipping or overlap seen | Pass | Mobile screenshots (508 × 1078 and 404 × 1080) |
| TC-MAN-008 | Pending | Pending | Not Run | Pending |

## 4. Notes and limitations

- These cases cover basic public browsing only; they are not a complete test of every Nafasat feature.
- Product-specific checks require at least one product to be visible and accessible at execution time.
- Checkout, payments, account authentication, administrative actions, and operations that change production data are intentionally excluded from this live-site manual test set.
- If actual behaviour differs from an expected result, verify the intended requirement before classifying it as a defect.