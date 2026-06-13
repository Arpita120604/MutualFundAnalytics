import pandas as pd
from sqlalchemy import create_engine

engine = create_engine(
    "sqlite:///data/db/bluestock_mf.db"
)

df = pd.read_csv(
    "data/processed/nav_history.csv"
)

df.to_sql(
    "fact_nav",
    engine,
    if_exists="replace",
    index=False
)

print("Loaded Successfully")
