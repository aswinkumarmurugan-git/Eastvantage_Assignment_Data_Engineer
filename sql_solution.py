import sqlite3
import csv
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "Data Engineer_ETL Assignment.db")
OUTPUT_CSV = "output_sql.csv"

SQL = """
SELECT
  s.customer_id   AS Customer,
  c.age           AS Age,
  i.item_name     AS Item,
  CAST(SUM(COALESCE(o.quantity,0)) AS INTEGER) AS Quantity
FROM Orders o
JOIN Sales  s ON o.sales_id   = s.sales_id
JOIN Customers c ON s.customer_id = c.customer_id
JOIN Items  i ON o.item_id    = i.item_id
WHERE c.age BETWEEN 18 AND 35
GROUP BY s.customer_id, c.age, i.item_name
HAVING SUM(COALESCE(o.quantity,0)) > 0
ORDER BY s.customer_id, i.item_name;
"""

def run():
    conn = sqlite3.connect(DB_PATH)
    cur = conn.cursor()
    cur.execute(SQL)
    rows = cur.fetchall()
    header = ["Customer", "Age", "Item", "Quantity"]
    with open(OUTPUT_CSV, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(header)
        for r in rows:
            writer.writerow([r[0], r[1], r[2], int(r[3])])
    conn.close()
    print(f"Wrote {len(rows)} rows to {OUTPUT_CSV}")

if __name__ == "__main__":
    run()
