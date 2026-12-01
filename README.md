# Flask Notes

A small Flask starter: app factory, blueprint, SQLite, templates and tests.

## Setup
```bash
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python run.py                  # http://127.0.0.1:5000
pytest                         # run tests
```

## Structure
- `run.py` – entry point
- `config.py` – settings (use env vars `SECRET_KEY`, `DATABASE`)
- `app/` – factory (`__init__.py`), routes, db helper, templates, static
- `tests/` – pytest tests

