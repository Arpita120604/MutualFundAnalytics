import sqlite3

conn = sqlite3.connect(
    "data/db/bluestock_mf.db"
)

cursor = conn.cursor()

cursor.execute(
    "SELECT COUNT(*) FROM nav_history"
)

print("Total Rows:", cursor.fetchone()[0])

conn.close()