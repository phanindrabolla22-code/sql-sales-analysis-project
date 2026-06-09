import pandas as pd
from sqlalchemy import create_engine

# Load CSV
df = pd.read_csv(
    r"C:\Users\phani\OneDrive\Desktop\sql_project\sales_data_sample.csv",
    encoding="latin1"
)

# MySQL connection
engine = create_engine("mysql+pymysql://root:root123@localhost/sales_project")

# Send to MySQL
df.to_sql("sales_data", con=engine, if_exists="replace", index=False)

print("Data loaded successfully")