# Data

Raw UCI files are intentionally not committed.

Accepted inputs:
- CSV
- Excel (`.xlsx`, `.xls`)
- Parquet

The cleaning layer understands both historical Online Retail II names (`Invoice`, `Price`, `Customer ID`) and the newer UCI names (`InvoiceNo`, `UnitPrice`, `CustomerID`).
