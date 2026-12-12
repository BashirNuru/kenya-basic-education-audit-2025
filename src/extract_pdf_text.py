"""Extract the OCR text layer of the report, one file per PDF page.

The report is a scanned PDF with an OCR text layer. This script uses poppler's
`pdftotext -layout` to write data/interim/pages/p001.txt ... p194.txt, which
verify_dataset.py then uses to trace each curated value back to its page.

Usage:
    python src/extract_pdf_text.py path/to/report.pdf [out_dir]

Requires poppler-utils (`apt install poppler-utils` or `brew install poppler`).
"""
import shutil
import subprocess
import sys
from pathlib import Path


def page_count(pdf: Path) -> int:
    info = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True, check=True).stdout
    for line in info.splitlines():
        if line.startswith("Pages:"):
            return int(line.split()[1])
    raise RuntimeError("Could not read page count")


def main() -> None:
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    if not shutil.which("pdftotext"):
        sys.exit("pdftotext not found: install poppler-utils")
    pdf = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else Path(__file__).resolve().parents[1] / "data" / "interim" / "pages"
    out.mkdir(parents=True, exist_ok=True)
    n = page_count(pdf)
    for i in range(1, n + 1):
        subprocess.run(["pdftotext", "-layout", "-f", str(i), "-l", str(i), str(pdf), str(out / f"p{i:03d}.txt")], check=True)
    print(f"Extracted {n} pages to {out}")


if __name__ == "__main__":
    main()
