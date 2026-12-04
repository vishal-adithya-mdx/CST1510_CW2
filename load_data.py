from pathlib import Path

from app_model.db import connect_database
from app_model.records import count_records, load_csv
from app_model.schema import create_user_table
from app_model.users import migrate_users_file

COMPUTING_DATA_FOLDER = Path(__file__).parent/ "Computing" / "DATA"
EARTHQUAKES_DATA_FOLDER = Path(__file__).parent/ "Earthquakes" / "DATA"
HEALTH_DATA_FOLDER = Path(__file__).parent/ "Health" / "DATA"


if __name__ == "__main__":
    conn = connect_database()
    create_user_table(conn)

    csv_file = COMPUTING_DATA_FOLDER / "raw.csv"
    if csv_file.exists():
        load_csv(conn, csv_file)
        print(f"Loaded {count_records(conn)} rows into the records table.")
    else:
        print("DATA/raw.csv not found - run fetch_data.py first.")

    moved = migrate_users_file(conn, COMPUTING_DATA_FOLDER / "users.txt")
    print(f"Moved {moved} user(s) from users.txt into the users table.")
    conn.close()
