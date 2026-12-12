PDF ?= data/raw/sdbe_auditor_general_report_fy2024-25.pdf

.PHONY: all dataset extract verify figures notebook

all: dataset figures notebook

dataset:
	python src/build_dataset.py

extract:
	python src/extract_pdf_text.py $(PDF)

verify: extract
	python src/verify_dataset.py

figures:
	python src/analysis.py

notebook:
	cd notebooks && jupyter nbconvert --to notebook --execute --inplace analysis.ipynb
