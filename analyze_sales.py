from pathlib import Path
import sqlite3
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = ROOT / "data" / "sales.csv"
DB_PATH = ROOT / "sales.db"


def main():
    df = pd.read_csv(CSV_PATH, parse_dates=["order_date"])
    df["revenue"] = df["quantity"] * df["unit_price"]

    with sqlite3.connect(DB_PATH) as conn:
        df.to_sql("sales", conn, if_exists="replace", index=False)
        by_product = pd.read_sql_query(
            "SELECT product, SUM(quantity * unit_price) AS revenue "
            "FROM sales GROUP BY product ORDER BY revenue DESC", conn
        )
        by_region = pd.read_sql_query(
            "SELECT region, SUM(quantity * unit_price) AS revenue "
            "FROM sales GROUP BY region ORDER BY revenue DESC", conn
        )

    print("SALES ANALYTICS SUMMARY")
    print(f"Orders: {len(df)}")
    print(f"Total units sold: {int(df['quantity'].sum())}")
    print(f"Total revenue: {df['revenue'].sum():,.2f}")
    print("\nRevenue by product:")
    print(by_product.to_string(index=False))
    print("\nRevenue by region:")
    print(by_region.to_string(index=False))
    print(f"\nSQLite database created at: {DB_PATH}")


if __name__ == "__main__":
    main()
