import sqlite3
import pandas as pd

conn = sqlite3.connect(
    "data/db/bluestock_mf.db"
)

query = """
SELECT fund_name,
COUNT(*) as records
FROM nav_history
GROUP BY fund_name
"""

df = pd.read_sql(query, conn)

print(df)

conn.close()