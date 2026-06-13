import pandas as pd
from sqlalchemy import create_engine

# Create SQLite database connection
engine = create_engine(
    "sqlite:///data/db/bluestock_mf.db"
)

# Read CSV
df = pd.read_csv(
    "data/processed/nav_history.csv"
)

print(df.columns)

# Load into SQLite
df.to_sql(
    "nav_history",
    engine,
    if_exists="replace",
    index=False
)

print("Loaded Successfully")