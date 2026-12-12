"""Trace each value in the processed CSV back to the OCR text of its cited page.

For every row with a numeric `actual` value and a single cited page, this looks
for the number (with and without thousands separators) in the OCR text of that
page. OCR on scanned tables is noisy (e.g. '1' read as 'l' or 't'), so a miss
does not mean the value is wrong; it flags rows to re-check against the page image.

Usage:
    python src/verify_dataset.py [csv] [pages_dir]
"""
import re
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "data" / "processed" / "sdbe_audit_fy2024-25_data.csv"
PAGES = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "data" / "interim" / "pages"


def normalise(text: str) -> str:
    # Common OCR confusions in this scan, then strip separators and spaces.
    text = text.translate(str.maketrans({"l": "1", "I": "1", "t": "1", "o": "0", "O": "0", "s": "5", "S": "5"}))
    return re.sub(r"[,.\s']", "", text)


def main() -> None:
    df = pd.read_csv(CSV)
    rows = df[df["pdf_page"].astype(str).str.fullmatch(r"\d+") & pd.to_numeric(df["actual"], errors="coerce").notna()]
    found = 0
    misses = []
    for _, r in rows.iterrows():
        page_file = PAGES / f"p{int(r.pdf_page):03d}.txt"
        if not page_file.exists():
            sys.exit(f"Missing {page_file}: run extract_pdf_text.py first")
        value = str(abs(int(float(r.actual))))
        if value in normalise(page_file.read_text(errors="ignore")):
            found += 1
        else:
            misses.append((r.indicator, r.actual, r.pdf_page))
    print(f"{found} of {len(rows)} values found verbatim in the OCR text of their cited page")
    if misses:
        print("Re-check against the page image:")
        for ind, val, pg in misses:
            print(f"  p.{pg}  {ind}: {val}")


if __name__ == "__main__":
    main()
