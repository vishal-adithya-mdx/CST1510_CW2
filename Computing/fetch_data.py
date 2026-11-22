from pathlib import Path

import pandas as pd
import requests


URL = "https://api.github.com/orgs/python/repos"
PARAMS = {"per_page": 100}     
RECORDS_KEY = None

RENAME = {}
KEEP = ["name", "stargazers_count", "description", "language", "forks_count",
        "open_issues_count", "size", "created_at", "pushed_at", "archived"]
MUST_HAVE = ["created_at","pushed_at"]

RAW_FILE = Path(__file__).parent / "DATA" / "raw.csv"



def get_data(url, params):
    """Ask the API for data. Returns the JSON reply, or None if something went wrong."""
    try:
        response = requests.get(url, params=params, timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException as error:
        print("Could not get the data:", error)
        return None


def make_table(data, records_key):
    """Turn the JSON reply into a pandas table."""
    records = data[records_key] if records_key else data
    return pd.json_normalize(records, sep="_")


def tidy_data(df):
    """Rename, keep and clean the columns."""
    df = df.rename(columns=RENAME)
    df = df[KEEP]
    df = df.dropna(subset=MUST_HAVE)

    df["created_at"] = pd.to_datetime(df["created_at"])
    df["pushed_at"] = pd.to_datetime(df["pushed_at"])

    return df


def save_data(df, path):
    """Save the table as a CSV file."""
    path.parent.mkdir(exist_ok=True)
    df.to_csv(path, index=False)
    print(f"Saved {len(df)} rows to {path}")


if __name__ == "__main__":
    data = get_data(URL, PARAMS)
    if data is not None:
        table = make_table(data, RECORDS_KEY)
        table = tidy_data(table)
        print(table.head())
        save_data(table, RAW_FILE)

