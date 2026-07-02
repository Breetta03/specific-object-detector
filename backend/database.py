import sqlite3
import os

DB_PATH = "database/detections.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():

    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS detections (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            object_name TEXT NOT NULL,

            original_image TEXT NOT NULL,

            output_image TEXT NOT NULL,

            ymin INTEGER,
            xmin INTEGER,
            ymax INTEGER,
            xmax INTEGER,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    conn.commit()
    conn.close()


create_table()