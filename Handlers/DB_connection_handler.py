import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DB_PATH = os.path.join(BASE_DIR, "Database", "BookieDB.db")

def connect_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # print("Database path:", os.path.abspath(DB_PATH))
    #
    # cursor.execute(
    #     "SELECT * FROM members limit 10"
    # )
    # #
    # print(cursor.fetchall())

    return conn