# Data dictionary

`processed/sdbe_audit_fy2024-25_data.csv` is a tidy (long) table: one row per measure, 118 rows.

| Column | Meaning |
| --- | --- |
| `section` | Group of the measure (see below) |
| `indicator` | What is measured, in the report's wording where possible |
| `fiscal_year` | Kenyan fiscal year (July to June). `2024/25` = 1 July 2024 to 30 June 2025 |
| `budget_or_target` | Final budget, target, opening balance or prior-year value, depending on `section` (see `note`) |
| `actual` | Actual amount, achievement or closing balance |
| `variance` | `budget_or_target - actual` (positive = under-spent or below target) |
| `pct_of_budget_or_target` | `actual / budget_or_target x 100` |
| `unit` | `Kshs` (Kenya shillings) unless stated |
| `pdf_page` | Page position in the 194-page PDF (not the printed page number, which restarts several times) |
| `source` | Statement or section of the report the value comes from |
| `note` | Context, caveats and how to read the two value columns |

## Sections

| Section | Rows | Notes |
| --- | --- | --- |
| Budget vs actual - receipts | 5 | Final budget vs actual, plus FY2023/24 totals |
| Budget vs actual - payments | 6 | By economic classification |
| Programme execution | 21 | 4 programmes and their sub-programmes (`note` says which) |
| Statement of financial performance | 20 | Revenue and expense lines; `actual` only |
| Statement of financial position | 8 | `budget_or_target` = opening balance 1 Jul 2024, `actual` = closing 30 Jun 2025 |
| Capitation | 4 | `budget_or_target` = FY2023/24, `actual` = FY2024/25 |
| Programme for Results (KPEEL) | 7 | World Bank / GPE-financed programme, current-year budget vs actual |
| Audit findings | 19 | Amount in `actual`; one finding is from the FY2021/22 prior-year report |
| Staffing | 4 | Approved establishment vs in post |
| Performance against targets | 21 | Department's self-reported targets and achievements |
| Derived (calculated, not in report) | 3 | Implied capitation per learner; official rates are from Citizen Digital, 27 Jul 2025 |

## How values were collected

The PDF is a scan with an OCR text layer. Values were read from the OCR text and checked against the rendered page
image, because OCR on tables is unreliable. `src/build_dataset.py` holds every value with its page reference, and
`src/verify_dataset.py` reports which values appear verbatim in the OCR text of their cited page (97 of 111 at
the time of writing; the rest are OCR misreads that were confirmed visually).
