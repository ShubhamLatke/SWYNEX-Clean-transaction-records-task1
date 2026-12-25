Cleaning raw retail sales records with Python and Pandas, without guessing missing values.

Results
Check	Result
Rows in source	525
Rows after removing exact duplicates	500 (25 removed)
Unique order IDs	500
Missing unit_price	8
Invalid or missing dates	10
Rows needing review (one row has both issues)	17
What the script does
Loads retail-sales-raw.csv.
Removes exact duplicate rows.
Trims spaces and applies title case to category.
Converts dates to YYYY-MM-DD. Dates that cannot be parsed are left blank.
Prints validation checks and saves Cleaned_Retail_Sales.csv.

Missing prices and invalid dates are kept and not filled in, because they need confirmation from the source.

Files
File	Description
clean_retail_sales.py	Cleaning script
Rows_Needing_Review.csv	Rows with a missing price or invalid date
Validation_Evidence.csv	Data quality checks and results
Task1_Validation_Workbook.xlsx	Checks, review rows and a cleaned sample
How to run

The raw input file is not included in this repository. Place retail-sales-raw.csv in the project folder first.

bash
git clone https://github.com/ShubhamLatke/SWYNEX-Clean-transaction-records-task1.git
cd SWYNEX-Clean-transaction-records-task1
pip install pandas
python clean_retail_sales.py
