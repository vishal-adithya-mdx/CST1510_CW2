import auth
from pathlib import Path
import tempfile
import importlib
importlib.reload(auth)

# test_file = "Data/users.txt"

def show_checks(checks):
    """Print PASS or FAIL for each (passed, description) pair."""
    for passed, description in checks:
        print("PASS" if passed else "FAIL", "-", description)
    print("\nAll checks passed." if all(p for p, _ in checks) else "\nFix the lines marked FAIL, save, and run again.")


# show_checks([
#     (auth.login_user_safe("nobody", "whatever1", test_file)[0] is False,       "login before any user exists does not crash"),
#     (auth.register_user("anna", "short", test_file)[0] is False,          "a password under 8 characters is refused"),
#     (auth.register_user("anna", "longenough1@", test_file)[0] is True,     "register works"),
#     (auth.register_user("Anna", "longenough1@", test_file)[0] is False,    "a duplicate username is refused (even with a capital)"),
#     (auth.login_user_safe("anna", "longenough1@", test_file)[0] is True,        "the right password is accepted"),
#     (auth.login_user_safe("anna", "wrong-password", test_file)[0] is False,    "the wrong password is refused"),
#     # ("longenough1" not in test_file.read_text(),                          "the plain password is not in the file"),
# ])


# import importlib, tempfile
# import app_model.db, app_model.schema, app_model.users, app_model.records
# for module in (app_model.db, app_model.schema, app_model.users, app_model.records):
#     importlib.reload(module)
# from app_model.db import connect_database
# from app_model.schema import create_user_table
# from app_model.users import register_user, login_user, get_user
# from app_model.records import load_csv, count_records, get_columns, get_all_records, search_records, add_record, update_record, delete_record

# test_db = connect_database(Path(tempfile.mkdtemp()) / "test.db")
# create_user_table(test_db)

# rows = load_csv(test_db, "Computing/DATA/raw.csv")
# columns = get_columns(test_db)
# text_col = get_all_records(test_db).select_dtypes(exclude="number").columns[0]
# sample = str(get_all_records(test_db)[text_col].dropna().iloc[0])[:3]
# number_col = [c for c in get_all_records(test_db).select_dtypes("number").columns if c != "row_id"][0]

# add_record(test_db, {text_col: "TEST ROW"})
# new_id = int(get_all_records(test_db).iloc[-1]["row_id"])
# update_record(test_db, new_id, number_col, 123)
# changed = get_all_records(test_db).query("row_id == @new_id").iloc[0][number_col]
# delete_record(test_db, new_id)

# try:
#     search_records(test_db, "not_a_column; DROP TABLE users", "x")
#     blocked = False
# except ValueError:
#     blocked = True

# show_checks([
#     (register_user(test_db, "anna", "short")[0] is False,           "a short password is refused"),
#     (register_user(test_db, "anna", "longenough1@")[0] is True,      "register works"),
#     (register_user(test_db, "Anna", "longenough1@")[0] is False,     "a duplicate username is refused"),
#     (login_user(test_db, "anna", "longenough1@")[0] is True,         "the right password is accepted"),
#     (login_user(test_db, "anna", "wrong-password")[0] is False,     "the wrong password is refused"),
#     (get_user(test_db, "anna")[2] != "longenough1@",                 "the stored value is a hash, not the password"),
#     (rows == count_records(test_db) and rows >= 50, f"{rows} rows loaded from raw.csv"),
#     (len(search_records(test_db, text_col, sample)) >= 1,           f"search found rows with '{sample}' in {text_col}"),
#     (changed == 123,                                                f"update changed {number_col}"),
#     (count_records(test_db) == rows,                                "delete put the row count back"),
#     (blocked,                                                       "a made-up column name is refused"),
# ])

from app_model.db import connect_database
from app_model.schema import create_user_table
from app_model.users import register_user, login_user, get_user
from app_model.records import load_csv, count_records, get_columns, get_all_records, search_records, add_record, update_record, delete_record
import pandas as pd
conn = connect_database()
print("Users:", pd.read_sql("SELECT id, username, role FROM users", conn))
print("Rows in records:", count_records(conn))

pd.read_sql("SELECT * FROM records", conn)
conn.close()