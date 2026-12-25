# SWYNEX-Clean-transaction-records-task1
Data cleaning project focused on identifying and correcting inconsistencies, handling missing values, removing duplicates, and preparing raw transaction records for accurate data analysis using Python and Pandas.
## Project Overview
Raw transaction data often contains formatting errors, missing fields, duplicate entries, and anomalous values that skew downstream reporting. This project implements a repeatable Python pipeline (`clean_retail_sales.py`) that cleans raw sales data while isolating ambiguous records for manual review and documenting validation evidence.

### Key Objectives
- **Standardize formats** across dates, text casing, currencies, and categorical fields.
- **Handle missing values** appropriately (imputation, flagging, or removal based on business rules).
- **Remove duplicate transactions** to prevent double-counting revenue or volume.
- **Isolate edge cases** that require human judgment rather than silently dropping or guessing values.
- **Produce audit-ready validation artifacts** to verify data quality before and after cleaning.
## Repository Structure

| File | Description |
| --- | --- |
| `clean_retail_sales.py` | Core Python/Pandas script that executes the data cleaning and validation pipeline. |
| `Rows_Needing_Review.csv` | Flagged records containing anomalies, conflicts, or missing critical fields requiring manual inspection. |
| `Validation_Evidence.csv` | Structured log documenting data quality checks and validation results. |
| `Task1_Validation_Workbook.xlsx` | Excel workbook consolidating validation summaries, checks, and review outputs. |
| `README.md` | Project documentation and usage guide. |

## Getting Started

### Prerequisites
- Python 3.8 or higher
- [Pandas](https://pandas.pydata.org/)
- `openpyxl` (if reading/writing `.xlsx` files via Pandas)

Cleaning & Validation WorkflowData Ingestion & Profiling — Load raw transaction records and inspect schema, null counts, data types, and duplicate rates.Data Cleaning & Standardization — Apply transformations to fix inconsistent formatting, strip whitespace, parse dates, and deduplicate rows.Anomaly Flagging — Route questionable records to Rows_Needing_Review.csv for transparent auditing instead of making risky assumptions.Validation & Evidence Generation — Run automated checks and export verification outputs to Validation_Evidence.csv and Task1_Validation_Workbook.xlsx.Summary Metrics (Optional)MetricBefore CleaningAfter CleaningTotal Rows[X][Y]Duplicate Rows[X]0Missing Values[X][Y]Rows Flagged for Review—[Z]
### Installation
```bash
python clean_retail_sales.py

git clone [https://github.com/ShubhamLatke/SWYNEX-Clean-transaction-records-task1.git](https://github.com/ShubhamLatke/SWYNEX-Clean-transaction-records-task1.git)
cd SWYNEX-Clean-transaction-records-task1
pip install pandas openpyxl
