# Enterprise Risk Quantification Engine

Estimate annual financial exposure for business scenarios.

## Getting started

Requires Python 3.11 or newer. The application uses the standard library and SQLite.

```sh
python app.py --seed
```

Open `http://127.0.0.1:8000`. The `--seed` flag adds an illustrative example to an empty workspace. Omit it to start without sample data.

## Workflow

1. Enter the expected number of events per year and loss per event.
2. Set the annual appetite threshold in the same currency.
3. Compare annual exposure with the threshold and revise assumptions as needed.

Records can be edited, archived and restored. Use the JSON export to retain active records. To choose a database location or port, run `python app.py --database workspace.sqlite3 --port 8001`.

## Project structure

`app.py` contains the local web interface, record storage and calculations. `project_config.py` defines the workspace fields and metric. `test_app.py` exercises the main workflow. The local database is created on first run.

## Tests

```sh
python -m unittest -v
```

## Scope and assumptions

This is a single-user local prototype. Example values and scoring scales are illustrative. Currency amounts must use a consistent currency. Users supply the applicable obligations and review judgments. Enterprise deployment, multi-user collaboration and regulatory certification are outside the current implementation.
