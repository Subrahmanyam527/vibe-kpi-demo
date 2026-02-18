# Applied Analytics Mini Project

A beginner-friendly analytics project demonstrating ETL, KPI calculations, and SQL injection protection.

## Project Structure
```
vibe-kpi-demo/
├── data/
│   ├── raw/customers_raw.csv     # Sample customer data
│   └── db/analytics.db           # SQLite database
├── src/
│   ├── etl_load_sqlite.py        # ETL script to load CSV into SQLite
│   └── kpi_city.py               # KPI calculation with SQL injection protection
├── tests/
│   └── test_kpi_city.py          # Pytest tests
├── requirements.txt              # Python dependencies
└── .gitignore                    # Git ignore rules
```

## Setup and Run Commands

1. **Install requirements:**
```bash
pip install -r requirements.txt
```

2. **Run ETL to load data into SQLite:**
```bash
python src/etl_load_sqlite.py
```

3. **Run KPI script (demonstrates SQL injection protection):**
```bash
python src/kpi_city.py
```

4. **Run tests:**
```bash
PYTHONPATH=. pytest tests/ -v
```

## File Explanations
- `data/raw/customers_raw.csv`: Sample customer data with 12 rows across 4 cities
- `src/etl_load_sqlite.py`: Loads CSV data into SQLite database table
- `src/kpi_city.py`: Calculates city-specific KPIs using parameterized SQL queries
- `tests/test_kpi_city.py`: Tests for happy path and SQL injection protection
- `requirements.txt`: Minimal dependencies (pandas, pytest)
- `.gitignore`: Ignores virtual environment, cache, and database files