.PHONY: test smoke

test:
	pytest

smoke:
	python scripts/make_smoke_data.py --output data/processed/smoke_transactions.csv
	python scripts/run_pipeline.py --input data/processed/smoke_transactions.csv --output reports/smoke
