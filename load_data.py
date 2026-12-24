from pathlib import Path

from app_model.db import connect_database
from app_model.records import count_records, load_csv
from app_model.schema import create_user_table

if __name__ == "__main__":
    conn = connect_database()
    create_user_table(conn)

    csv_file = "DATA/penguins.csv"
    if csv_file.exists():
        load_csv(conn, csv_file)
        print(f"Loaded {count_records(conn)} rows into the records table.")
    else:
        print("DATA/penguins.csv not found.")

    conn.close()
