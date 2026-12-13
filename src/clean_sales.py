"""
Data Wrangling with Python & Pandas
Run from the project root: python src/clean_sales.py
"""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
REPORTS = ROOT / "reports"
REPORTS.mkdir(exist_ok=True)

sales = pd.read_csv(DATA / "sales_raw.csv")
customers = pd.read_csv(DATA / "customers.csv")

# 1. Inspect and clean column values.
sales.columns = sales.columns.str.strip().str.lower()
customers.columns = customers.columns.str.strip().str.lower()
sales["region"] = sales["region"].fillna("").astype(str).str.strip()
sales["quantity"] = pd.to_numeric(sales["quantity"], errors="coerce")

# 2. Remove exact duplicate sale rows.
before = len(sales)
sales = sales.drop_duplicates()
duplicates_removed = before - len(sales)

# 3. Fill missing/blank regions from the customer lookup table.
sales = sales.merge(
    customers[["customer_id", "region"]].rename(columns={"region": "customer_region"}),
    on="customer_id",
    how="left",
)
sales["region"] = sales["region"].replace("", pd.NA).fillna(sales["customer_region"])
sales = sales.drop(columns=["customer_region"])

# 4. Handle invalid quantities: flag and exclude them from numeric sales totals.
invalid_quantity_rows = int(sales["quantity"].isna().sum())
sales["quantity"] = sales["quantity"].fillna(0).astype(int)
sales["unit_price"] = pd.to_numeric(sales["unit_price"], errors="coerce")
sales["unit_price"] = sales["unit_price"].fillna(0)
sales["order_date"] = pd.to_datetime(sales["order_date"], errors="coerce")
sales["revenue"] = sales["quantity"] * sales["unit_price"]

# 5. Join customer details while preserving every sale.
cleaned = sales.merge(customers, on="customer_id", how="left", suffixes=("", "_customer"))
cleaned.to_csv(REPORTS / "cleaned_sales.csv", index=False)

# 6. Create business summaries.
region_summary = (
    cleaned.groupby("region", dropna=False)
    .agg(total_orders=("order_id", "nunique"),
         total_quantity=("quantity", "sum"),
         total_revenue=("revenue", "sum"))
    .reset_index()
    .sort_values("total_revenue", ascending=False)
)
product_summary = (
    cleaned.groupby("product")
    .agg(total_quantity=("quantity", "sum"),
         total_revenue=("revenue", "sum"))
    .reset_index()
    .sort_values("total_revenue", ascending=False)
)
region_summary.to_csv(REPORTS / "region_summary.csv", index=False)
product_summary.to_csv(REPORTS / "product_summary.csv", index=False)

# 7. Write a short quality and KPI report.
total_revenue = cleaned["revenue"].sum()
unique_orders = cleaned["order_id"].nunique()
report = f"""# Cleaned Sales Dataset Report

- Raw rows loaded: {before}
- Exact duplicate rows removed: {duplicates_removed}
- Rows with invalid/missing quantity converted to zero: {invalid_quantity_rows}
- Cleaned rows: {len(cleaned)}
- Unique orders: {unique_orders}
- Total quantity: {cleaned['quantity'].sum()}
- Total revenue: {total_revenue:.2f}
- Rows with missing customer names: {int(cleaned['customer_name'].isna().sum())}

## Notes
- Blank sales regions were filled from the customer lookup table where possible.
- Exact duplicate rows were removed before calculating totals.
- The text quantity value could not be interpreted as a number, so it was set to zero.
- Order count uses `nunique()` so multiple product lines for one order are counted once.
- Revenue is calculated as quantity multiplied by unit price.
"""
(REPORTS / "cleaning_report.md").write_text(report, encoding="utf-8")

print("Data cleaning completed.")
print(f"Rows after cleaning: {len(cleaned)}")
print(f"Unique orders: {unique_orders}")
print(f"Total revenue: {total_revenue:.2f}")
print(f"Reports saved in: {REPORTS}")
