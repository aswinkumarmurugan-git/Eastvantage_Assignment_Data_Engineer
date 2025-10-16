import sqlite3
import pandas as pd
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "Data Engineer_ETL Assignment.db")
OUTPUT_CSV = "output_pandas.csv"

def run():
    conn = sqlite3.connect(DB_PATH)

    query = """
    SELECT s.customer_id AS customer_id,
           c.age         AS age,
           i.item_name   AS item_name,
           o.quantity    AS quantity
    FROM Orders o
    JOIN Sales  s ON o.sales_id   = s.sales_id
    JOIN Customers c ON s.customer_id = c.customer_id
    JOIN Items  i ON o.item_id    = i.item_id
    WHERE c.age BETWEEN 18 AND 35
    """
    df = pd.read_sql_query(query, conn)
    conn.close()

    df['quantity'] = df['quantity'].fillna(0)

    grouped = (df
               .groupby(['customer_id', 'age', 'item_name'], as_index=False)['quantity']
               .sum())

    result = grouped[grouped['quantity'] > 0].copy()
    result['quantity'] = result['quantity'].astype(int)

    result = result.rename(columns={
        'customer_id': 'Customer',
        'age': 'Age',
        'item_name': 'Item',
        'quantity': 'Quantity'
    })

    result.to_csv(OUTPUT_CSV, sep=';', index=False)

    print(f"Wrote {len(result)} rows to {OUTPUT_CSV}")

if __name__ == "__main__":
    run()
