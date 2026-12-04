import sqlite3
from pathlib import Path 

DB_NAME = Path(__file__).resolve().parent/"service.db"

def connect_db():

    if not DB_NAME.exists():
        raise FileNotFoundError("Database file not found.")

    if DB_NAME.stat().st_size == 0:
        raise ValueError("Database file not found.")

    conn = sqlite3.connect(DB_NAME)
    conn.execute("PRAGMA foreign_keys = ON")

    return conn

def execute_query(query,parameters=()):

    conn = None
    
    try:
        conn = connect_db()

        cursor = conn.execute(query, parameters)
        conn.commit()

        return cursor.rowcount
    
    except(sqlite.Error, OSError, ValueError) as e:

        if conn is not None:
            conn.rollback()
        
        print("Database error", e)
        return None
    finally:
        if conn is not None:
            conn.close()
def fetch_data(query, parameters=()):

    conn = None

    try:
        conn = connect_db()
        cursor = conn.execute(query, parameters)

        headers = [
            column[0] for column in cursor.description
        ]

        rows = cursor.fetchall()

        print("\n" + " | ".join(headers))
        print("-" * 80)

        for row in rows:
            print(" | ".join(str(value) for value in row))

        if not rows:
            print("No records found.")

    except (sqlite3.Error, OSError, ValueError) as e:
        print("Database error:", e)

    finally:
        if conn is not None:
            conn.close()


def required_input(prompt):

    value = input(prompt).strip()

    if not value:
        raise ValueError("Required fields cannot be empty.")

    return value            