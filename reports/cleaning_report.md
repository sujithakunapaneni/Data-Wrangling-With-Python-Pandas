# Cleaned Sales Dataset Report

- Raw rows loaded: 12
- Exact duplicate rows removed: 1
- Rows with invalid/missing quantity converted to zero: 1
- Cleaned rows: 11
- Unique orders: 11
- Total quantity: 25
- Total revenue: 2495.00
- Rows with missing customer names: 0

## Notes
- Blank sales regions were filled from the customer lookup table where possible.
- Exact duplicate rows were removed before calculating totals.
- The text quantity value could not be interpreted as a number, so it was set to zero.
- Order count uses `nunique()` so multiple product lines for one order are counted once.
- Revenue is calculated as quantity multiplied by unit price.
