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
| Keyword with no matching products | Not yet selected | Not Run |
| Empty search | Empty field | Not Run |
| Mixed-case keyword | sofa / SOFA | Not Run |
| Partial keyword | Sof | Not Run |
| Whitespace around keyword | ` Sofa ` | Not Run |
| Special characters / numeric query | `@@@` / `12345` | Not Run |

## 3. Preliminary BVA / robustness probes

Search is a text field, so useful boundary and robustness checks include empty input, a one-character query, a partial word, a longer query, and leading/trailing spaces. No minimum or maximum query length has been established from the current evidence.

| Test ID | Input | Purpose | Status |
|---|---|---|---|
| SEARCH-02 | Empty | Confirm default catalogue results return | Not Run |
| SEARCH-03 | `S` | One-character query | Not Run |
| SEARCH-04 | `Sof` | Partial keyword | Not Run |
| SEARCH-05 | `Sofa` | Known matching keyword | Pass: 11 results |
| SEARCH-06 | ` Sofa ` | Leading/trailing whitespace handling | Not Run |
| SEARCH-07 | `@@@` | Special-character handling / no-match behaviour | Not Run |

## 4. Interpretation

- The screenshot supports that searching for `Sofa` displays 11 results and that the visible examples are sofa products.
- Only the visible products were checked for relevance; all 11 results were not individually inspected.
- Case sensitivity, partial matching, whitespace trimming, empty input behaviour, and no-match behaviour remain unknown.
- No defect is identified from this single successful search observation.

## 5. Evidence

Screenshot supplied in chat on 06-Dec-2026 showing the search field containing `Sofa`, the count `Showing 11 results`, and visible sofa product cards.