# Data Wrangling with Python & Pandas

## Project Overview
This beginner-friendly project demonstrates how to inspect, clean, combine, and summarize small business sales tables using Python and Pandas. The sample data intentionally includes blank regions, an exact duplicate sale row, and a quantity stored as text.

## Objectives
- Load and inspect CSV files with Pandas.
- Detect and remove duplicate records.
- Convert columns to appropriate data types.
- Fill missing regions using a customer lookup table.
- Combine sales and customer data using a left join.
- Calculate revenue and business KPIs.
- Export cleaned data and summary reports.

## Project Structure
```text
data_wrangling_python_pandas/
├── data/
│   ├── sales_raw.csv
│   └── customers.csv
├── reports/
│   └── (generated output files)
├── src/
│   └── clean_sales.py
├── requirements.txt
└── README.md
```

## Requirements
- Python 3.9+
- pandas

Install dependencies:
```bash
pip install -r requirements.txt
```

## Run the Project
Run this command from the project root:
```bash
python src/clean_sales.py
```

The script creates these files inside `reports/`:
- `cleaned_sales.csv` — cleaned sales joined with customer details.
- `region_summary.csv` — order, quantity, and revenue summary by region.
- `product_summary.csv` — quantity and revenue by product.
- `cleaning_report.md` — data-quality notes and overall KPIs.

## Cleaning Steps
1. Standardize column names and trim region text.
2. Convert quantity to numeric values; invalid text is identified and handled.
3. Remove exact duplicate rows.
4. Fill blank sales regions from the customer table.
5. Convert dates and prices to suitable data types.
6. Calculate revenue as `quantity × unit_price`.
7. Merge customer details while retaining sales rows.
8. Group the cleaned data to create business summaries.

## Important KPI Note
The project counts distinct orders with `nunique()` rather than counting sale rows. This matters because one order can contain multiple product lines. The sample invalid quantity is set to zero for the demonstration; in a real business report, it should be reviewed and corrected at source before final approval.

## Concepts Practised
Pandas DataFrames, CSV input/output, missing-value handling, duplicate removal, type conversion, `merge()`, `groupby()`, aggregation, and data validation.

## Weekly Deliverable
**Cleaned Sales Dataset Report**

## Conclusion
This project shows that reliable business reporting starts with accurate and consistent data. It provides practical beginner-level experience in preparing sales data for further analysis.
