# ECP and BVA — Catalogue Search

**Project:** Nafasat QA  
**Feature:** Catalogue search field  
**Execution evidence:** Screenshot supplied in chat on 06-Dec-2026

## 1. Observed test

| Test ID | Search input | Observed result count | Actual result | Status |
|---|---|---:|---|---|
| SEARCH-01 | Sofa | 11 | Catalogue displayed 11 results. The visible products included The Serenade Lounge Sofa Set, Lining Bouclé Sofa Set, and Inlay Sofa Set. Their names/categories indicate they are relevant to the search term. | Pass (based on visible results) |

## 2. Preliminary ECP classes

| Equivalence class | Example | Status |
|---|---|---|
| Matching product keyword | Sofa | Tested: 11 results displayed |
| Keyword with no matching products | `xyz123` | Tested: 0 results; empty-state message displayed |
| Empty search | Empty field | Tested: 47 results displayed; default catalogue restored |
| Mixed-case keyword | `sofa` / `SOFA` | Tested: lowercase `sofa` returned 11 results, matching `Sofa` |
| Partial keyword | Sof | Not Run |
| Whitespace around keyword | ` Sofa ` | Follow-up screenshot displayed 11 results, matching `Sofa`; the field visibly rendered `Sofa` without spaces, so trimming is consistent with the result but the exact raw input is not independently visible |
| Special characters / numeric query | `@@@` / `12345` | Not Run |

| SEARCH-08 | xyz123 | 0 | Catalogue displayed “Showing 0 results” and the message “No pieces match your current selection.” | Pass |
| SEARCH-09 | `sofa` | 11 | Lowercase query returned 11 results, same count as title-case `Sofa`. Visible product names were sofa-related. | Pass (case-insensitivity supported by this comparison) |
| SEARCH-10 | `Sof` | 11 | Partial keyword returned 11 results, matching the count for `Sofa`; visible products were sofa-related. | Pass (partial matching supported by this query) |

## 3. Preliminary BVA / robustness probes

Search is a text field, so useful boundary and robustness checks include empty input, a one-character query, a partial word, a longer query, and leading/trailing spaces. No minimum or maximum query length has been established from the current evidence.

| Test ID | Input | Purpose | Status |
|---|---|---|---|
| SEARCH-02 | Empty | Confirm default catalogue results return | Pass: 47 results displayed with the search field empty |
| SEARCH-03 | `S` | One-character query | Not Run |
| SEARCH-04 | `Sof` | Partial keyword | Pass: 11 results |
| SEARCH-05 | `Sofa` | Known matching keyword | Pass: 11 results |
| SEARCH-06 | ` Sofa ` | Leading/trailing whitespace handling | Follow-up: 11 results, matching baseline; consistent with whitespace trimming, but raw spaces are not visible in the field screenshot |
| SEARCH-07 | `@@@` | Special-character handling / no-match behaviour | Not Run |

## 4. Interpretation

- The screenshot supports that searching for `Sofa` displays 11 results and that the visible examples are sofa products.
- Only the visible products were checked for relevance; all 11 results were not individually inspected.
- Lowercase `sofa` returned the same 11 results as title-case `Sofa`, supporting case-insensitive matching for this query. Other case variations have not been tested.
- The partial keyword `Sof` returned the same 11 results as `Sofa`, supporting partial-keyword matching for this query.
- In the follow-up screenshot after the whitespace test instruction, the field visibly displayed `Sofa` and the catalogue displayed 11 results, matching the baseline. This is consistent with the application trimming leading/trailing whitespace before searching. However, because the screenshot does not visibly preserve the spaces in the field, the raw input cannot be independently verified; record this as supporting evidence rather than definitive proof of trimming.
- Searching for `xyz123` returned zero results and displayed a clear empty-state message. This is the observed expected-style behaviour for a query with no matching products.\n- Clearing the search field restored the full catalogue and displayed 47 results, matching the original unfiltered count. This supports the expected empty-query behaviour.
- No defect is identified from this single successful search observation.

## 5. Evidence

Screenshots supplied in chat on 06-Dec-2026 showing `Sofa`, `sofa`, and partial `Sof` searches each returning 11 results, `xyz123` returning zero results with an empty-state message, a whitespace-input follow-up displaying 11 results (same as the baseline; the field visually displayed `Sofa`), and an empty search displaying 47 results.