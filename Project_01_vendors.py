# Connect to the database
import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="$idr@mysql41",
    database="project_01_vendors_performance_db"
)
print("Connected successfully!")
# Create a cursor
cursor = conn.cursor()
cursor.execute("SELECT * FROM purchases")
rows = cursor.fetchall()

for row in rows:
    print(row)
    cursor.close()
conn.close()

#logging 
import logging

logging.basicConfig(
    filename="project_01.log",
    filemode="a",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
logging.debug("Debug message")
logging.info("Info message")
logging.error("Error message")

import pandas as pd
from sqlalchemy import create_engine

engine = create_engine("mysql+pymysql://root:$idr%40mysql41@localhost/project_01_vendors_performance_db")

df = pd.read_sql("SELECT * FROM purchases", engine)

print(df)

import pandas as pd

tables = pd.read_sql("SHOW TABLES;", engine)
print(tables)

# Option 2: Using SQLAlchemy's inspector

from sqlalchemy import inspect

inspector = inspect(engine)

tables = inspector.get_table_names()
print(tables)

for table in tables:
    print(f"\nTable: {table}")
    print("-" * 40)

    columns = inspector.get_columns(table)

    for column in columns:
        print(f"{column['name']} ({column['type']})")

print()

for table in tables:
    df = pd.read_sql(f"\nSELECT * FROM {table}", engine)
    print(f"{table}: {df.shape}")
   

print()
def ingest_db(df, table_name, engine):
    df.to_sql(
        table_name,
        con=engine,
        if_exists='replace',
        index=False
    )


for table in tables:
    df = pd.read_sql(f"SELECT * FROM {table}", engine)
    print(f"{table}: {df.shape}")

    ingest_db(df, table, engine)

print()
for table in tables:
    df = pd.read_sql(f"SELECT * FROM {table}", engine)
    print(f"{table}: {df.shape}")

print("Done!")
print(ingest_db)

import time

#for logging
def raw_data():
    start = time.time()
    for table in tables:
        df = pd.read_sql(f"SELECT * FROM {table}", engine)
        logging.info(f"checking logging for {table} in database" )
    end = time.time()
    total_time = ((end) - (start)) / 60
    logging.info("ingestion complete")
    logging.info(f"total time taken : {total_time} minutes")

raw_data()