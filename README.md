# CST1510 Palmer Penguins

A small Streamlit app for exploring penguin measurements from the Palmer Archipelago. Each row describes one penguin. The bundled snapshot has 344 rows and keeps species, island, bill length, flipper length and body mass. [Palmer Penguins dataset and license](https://allisonhorst.github.io/palmerpenguins/)

- **Data** shows the records with search and sorting.
- **Dashboard** shows counts and average measurements by species or island. The sidebar selects a measurement and filters the groups.
- **Manage** adds, edits and deletes records. Find the `row_id` on the Data page.
- **Ask AI** is the optional Week 12 chat page. It uses a summary of the penguin records and the current conversation.

## Run locally

Run these commands from the project folder in your Python environment.

```sh
python -m pip install -r requirements.txt
python load_data.py
streamlit run main.py
```

`load_data.py` imports `DATA/penguins.csv` into `DATA/penguins.db` and creates the accounts table in the same file. Run it when setting up a fresh database. Register and log in to open the other pages. Registration requires at least eight characters, one number and one special character. The dashboard uses records with a value for the selected measurement.

Running `python load_data.py` again replaces the penguin records with the CSV and keeps the accounts.

## Optional Ask AI setup

Set `AI_API_KEY` in your environment, or copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` and fill in `AI_API_KEY`. The rest of the app runs without an API key. [Groq console](https://console.groq.com/keys)

## Tests

```sh
python -m pytest
```

Tests use temporary SQLite databases and a fake AI client.

| File | What it does |
| --- | --- |
| `load_data.py`, `app_model/records.py` | Load the CSV into SQLite and manage the records |
| `app_model/users.py`, `app_model/session.py` | Handle account checks and protect pages |
| `main.py`, `pages/` | Provide Home with login, the data table, dashboard, edit forms and optional chat |
| `app_model/ai.py` | Summarises the dataset and sends questions to the AI provider |
