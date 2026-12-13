import sqlite3
import pandas as pd
import os

DB_PATH = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "data", "sales_data.db")
)

def get_connection():
    return sqlite3.connect(DB_PATH)

def run_query(query, params=None):
    conn = get_connection()
    try:
        return pd.read_sql_query(query, conn, params=params)
    finally:
        conn.close()

def execute_query(query, params=None):
    conn = get_connection()
    try:
        cursor = conn.cursor()
        cursor.execute(query, params or ())
        conn.commit()
    finally:
        conn.close()