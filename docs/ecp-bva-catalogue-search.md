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
| Empty search | Empty field | Not Run |
| Mixed-case keyword | `sofa` / `SOFA` | Tested: lowercase `sofa` returned 11 results, matching `Sofa` |
| Partial keyword | Sof | Not Run |
| Whitespace around keyword | ` Sofa ` | Tested: 9 results displayed; differs from 11 for `Sofa` |
| Special characters / numeric query | `@@@` / `12345` | Not Run |

| SEARCH-08 | xyz123 | 0 | Catalogue displayed “Showing 0 results” and the message “No pieces match your current selection.” | Pass |
| SEARCH-09 | `sofa` | 11 | Lowercase query returned 11 results, same count as title-case `Sofa`. Visible product names were sofa-related. | Pass (case-insensitivity supported by this comparison) |
| SEARCH-10 | `Sof` | 11 | Partial keyword returned 11 results, matching the count for `Sofa`; visible products were sofa-related. | Pass (partial matching supported by this query) |

## 3. Preliminary BVA / robustness probes

Search is a text field, so useful boundary and robustness checks include empty input, a one-character query, a partial word, a longer query, and leading/trailing spaces. No minimum or maximum query length has been established from the current evidence.

| Test ID | Input | Purpose | Status |
|---|---|---|---|
| SEARCH-02 | Empty | Confirm default catalogue results return | Not Run |
| SEARCH-03 | `S` | One-character query | Not Run |
| SEARCH-04 | `Sof` | Partial keyword | Pass: 11 results |
| SEARCH-05 | `Sofa` | Known matching keyword | Pass: 11 results |
| SEARCH-06 | ` Sofa ` | Leading/trailing whitespace handling | Observation: 9 results; behaviour needs retest to confirm exact input and whether spaces were retained |
| SEARCH-07 | `@@@` | Special-character handling / no-match behaviour | Not Run |

## 4. Interpretation

- The screenshot supports that searching for `Sofa` displays 11 results and that the visible examples are sofa products.
- Only the visible products were checked for relevance; all 11 results were not individually inspected.
- Lowercase `sofa` returned the same 11 results as title-case `Sofa`, supporting case-insensitive matching for this query. Other case variations have not been tested.
- The partial keyword `Sof` returned the same 11 results as `Sofa`, supporting partial-keyword matching for this query.
- The whitespace test screenshot displayed 9 results, compared with 11 for `Sofa`. The visible field appears to show `sofa`, so the screenshot does not conclusively prove that leading/trailing spaces were retained or trimmed. Repeat with a clearly entered value containing spaces (for example, paste ` Sofa `) and capture the field before concluding.
- Searching for `xyz123` returned zero results and displayed a clear empty-state message. This is the observed expected-style behaviour for a query with no matching products.
- No defect is identified from this single successful search observation.

## 5. Evidence

Screenshots supplied in chat on 06-Dec-2026 showing `Sofa`, `sofa`, and partial `Sof` searches each returning 11 results, `xyz123` returning zero results with an empty-state message, and a whitespace-input attempt displaying 9 results.