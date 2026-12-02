# Retail Sales SQL Analytics

A beginner-friendly project using Python, Pandas, SQLite, and SQL to summarize retail sales.

## What it does
- Loads a small CSV dataset.
- Calculates revenue from quantity × unit price.
- Stores records in a local SQLite database.
- Reports revenue by product and region.
- Includes example SQL queries for monthly revenue and units sold.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python src/analyze_sales.py
```

## Dataset note
`sales.csv` is a small synthetic demonstration dataset, not real company data. The results are for learning and should not be interpreted as business findings.

## Possible improvements
- Add charts and data validation.
- Expand the dataset and test edge cases.
- Add unit tests and a dashboard.
