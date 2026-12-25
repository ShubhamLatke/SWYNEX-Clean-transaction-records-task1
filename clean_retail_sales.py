import pandas as pd

# 1. Load the supplied source file
df = pd.read_csv("retail-sales-raw.csv")

# 2. Remove exact duplicate records (keep the first copy)
df = df.drop_duplicates(keep="first").copy()

# 3. Standardize category labels
df["category"] = df["category"].astype("string").str.strip().str.title()

# 4. Parse dates safely; invalid values become blank (NaT)
df["date"] = pd.to_datetime(df["date"], errors="coerce").dt.strftime("%Y-%m-%d")

# 5. Validate key fields without inventing missing data
print("Rows:", len(df))
print("Duplicate rows:", df.duplicated().sum())
print("Missing prices:", df["unit_price"].isna().sum())
print("Invalid/missing dates:", pd.to_datetime(df["date"], errors="coerce").isna().sum())
print("Categories:", sorted(df["category"].dropna().unique()))

# 6. Export cleaned data
df.to_csv("Cleaned_Retail_Sales.csv", index=False)
