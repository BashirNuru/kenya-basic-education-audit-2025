# State of Basic Education in Kenya: an audit data project (FY2024/25)

A reproducible dataset and analysis built from the **Report of the Auditor-General on the State Department for
Basic Education for the Year Ended 30 June 2025**. The project turns a 194-page scanned audit report into a tidy,
page-referenced CSV, then uses it to examine how Kenya funds and delivers public basic education.

**Headline:** the Auditor-General issued a **qualified opinion** because **Kshs 92.8 billion of capitation**,
about 69% of the department's spending, was paid on enrolment data nobody verified (PDF p. 54-55).

## Key findings

| Finding | Figure | PDF page |
| --- | --- | --- |
| Receipts against final budget | Kshs 133.5 bn of 136.8 bn (97.6%) | 67 |
| Change in receipts vs FY2023/24 | -8.5% (from Kshs 146.0 bn) | 67, 105 |
| Capitation not confirmed by the auditor | Kshs 92.8 bn (FPE, JSE, FDSE) | 54-55 |
| Infrastructure grants paid to schools not on the approved list | Kshs 672.5 m to 106 schools | 57 |
| Share of approved infrastructure grants that approved schools received | 11% (Kshs 84 m of 756.5 m) | 57 |
| Infrastructure targets with zero delivery | 9 of 11 | 22-30 |
| Staff in post vs approved establishment | 4,890 of 9,587 (51%) | 60 |
| Quality assurance officers vs need | 447 of 2,603 (17%) | 19 |
| Procurement reserved for youth, women and persons with disabilities | 18% (legal minimum 30%) | 59 |
| Unresolved prior-year audit issues | 8 | 56 |

### Capitation fell 11% in a year

![Capitation by stream, FY2023/24 vs FY2024/25](reports/figures/capitation_yoy.png)

Free Day Secondary Education capitation fell 14% to Kshs 54.8 bn. Dividing each fund by reported enrolment gives
about Kshs 16,752 per secondary learner against an official rate of Kshs 22,244, and about Kshs 1,308 per primary
learner against Kshs 1,420 (derived estimates; rates from
[Citizen Digital, 27 July 2025](https://citizen.digital/article/funding-crisis-why-schools-are-struggling-despite-set-govt-allocations-n367002)).

### Building targets were mostly missed entirely

![Share of FY2024/25 targets achieved](reports/figures/targets_scorecard.png)

Junior School classrooms were the only infrastructure target met (11,000 built against 9,500). Secondary
classrooms, laboratories, computers and primary renovations all recorded zero, which the department attributes to
"exchequer challenges" and "lack of funds".

### Infrastructure grants did not follow the approved list

![Infrastructure grants: approved vs received](reports/figures/infrastructure_grants.png)

### Where the money goes

![Payments by economic classification](reports/figures/spending_composition.png)

![Unspent balance by sub-programme](reports/figures/programme_execution.png)

## Repository layout

```
.
├── data/
│   ├── raw/                  # source PDF goes here (not committed, 112 MB)
│   ├── interim/pages/        # OCR text per page (generated, not committed)
│   ├── processed/
│   │   └── sdbe_audit_fy2024-25_data.csv
│   └── README.md             # data dictionary
├── notebooks/
│   └── analysis.ipynb        # executed walkthrough of the analysis
├── reports/figures/          # charts used in this README
├── src/
│   ├── extract_pdf_text.py   # PDF -> per-page OCR text (poppler)
│   ├── build_dataset.py      # curated, page-referenced values -> CSV
│   ├── verify_dataset.py     # traces each value back to its page's OCR text
│   └── analysis.py           # figures and headline numbers
├── Makefile
└── requirements.txt
```

## Reproduce

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

make dataset     # rebuild data/processed/*.csv
make figures     # regenerate reports/figures/*.png
make notebook    # re-execute notebooks/analysis.ipynb

# Optional: trace values back to the PDF (needs poppler-utils and the PDF in data/raw/)
make verify
```

## Method

1. **Extraction.** The report is a scan with an OCR text layer. `extract_pdf_text.py` writes the text of each
   page with `pdftotext -layout`.
2. **Curation.** OCR on financial tables is unreliable, so values were read from the text and confirmed against
   the rendered page image. Each value is stored in `build_dataset.py` with its PDF page.
3. **Verification.** `verify_dataset.py` checks each value against the OCR text of its cited page. 97 of 111
   numeric values match verbatim; the remaining 14 are OCR misreads that were checked visually.
4. **Analysis.** `analysis.py` and the notebook compute shares, year-on-year changes and target achievement.

## Data quality notes

- **Page numbers** refer to positions in the PDF file. The printed page numbers restart in several places.
- **Self-reported figures.** Enrolment, targets and staffing in the performance statement are the department's
  own; the Auditor-General's earlier report found its targets could not be measured (p. 106).
- **Inconsistent enrolment.** The Accounting Officer's statement gives 3,881,717 secondary learners (p. 17); the
  performance table gives 3,268,616 (p. 29).
- **Arithmetic.** The printed total expenses (Kshs 134,761,574,602) is Kshs 210,001 below the sum of its lines
  (p. 63); the deficit matches the lines.
- **Staffing.** The over-staffing figures in the audit opinion (436 in post vs 1,052 approved, "over-staffing of
  616") appear transposed (p. 60).

## Source and citation

Office of the Auditor-General, Kenya. *Report of the Auditor-General on State Department for Basic Education for
the Year Ended 30 June 2025*. Nairobi, 28 November 2025. https://www.oagkenya.go.ke

If you use this dataset, please cite this repository and the original report.

## Licence

Code is released under the [MIT Licence](LICENSE). The underlying report is a public document of the Government
of Kenya; the extracted figures are reproduced for analysis and commentary with page references to the original.
