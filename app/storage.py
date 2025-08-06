import sqlite3
import json
import os

DB_PATH = "app/storage.db"

if not os.path.exists(DB_PATH):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute('''
        CREATE TABLE idempotnecy (
            key TEXT PRIMARY KEY,
            response TEXT
        )
        ''')

def store_result(idempotency_key: str, response: dict):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute('''
        INSERT OR REPLACE INTO idempotnecy (key, response)
        VALUES (?, ?)
        ''', (idempotency_key, json.dumps(response)))
        conn.commit()

def get_result(idempotency_key: str):
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.execute('''
        SELECT response FROM idempotnecy WHERE key = ?
        ''', (idempotency_key,))
        row = cursor.fetchone()
        if row:
            return json.loads(row[0])
    return None