import pytest
import sqlite3
import pandas as pd
import os
import sys
sys.path.append('..')
from src.kpi_city import city_kpi

@pytest.fixture
def setup_test_db():
    test_db_path = 'data/db/test_analytics.db'
    os.makedirs(os.path.dirname(test_db_path), exist_ok=True)
    
    test_data = pd.DataFrame({
        'customer_id': [1, 2, 3, 4],
        'city': ['Mumbai', 'Mumbai', 'Delhi', 'Mumbai'],
        'monthly_spend': [1000.0, 2000.0, 1500.0, 3000.0],
        'churned': [0, 1, 0, 0]
    })
    
    conn = sqlite3.connect(test_db_path)
    test_data.to_sql('customers_raw', conn, if_exists='replace', index=False)
    conn.close()
    
    original_db = 'data/db/analytics.db'
    if os.path.exists(original_db):
        os.rename(original_db, original_db + '.backup')
    os.rename(test_db_path, original_db)
    
    yield
    
    if os.path.exists(original_db + '.backup'):
        os.remove(original_db)
        os.rename(original_db + '.backup', original_db)

def test_city_kpi_happy_path(setup_test_db, capsys):
    city_kpi("Mumbai")
    captured = capsys.readouterr()
    assert "Total Customers: 3" in captured.out
    assert "Avg Monthly Spend: $2000.00" in captured.out
    assert "Churned Customers: 1" in captured.out
    assert "Churn Rate: 33.33%" in captured.out

def test_city_kpi_injection_attempt(setup_test_db, capsys):
    city_kpi("Mumbai' OR 1=1 --")
    captured = capsys.readouterr()
    assert "No data found for city: Mumbai' OR 1=1 --" in captured.out
