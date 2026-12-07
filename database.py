
import sqlite3
from datetime import datetime


DB_NAME = "data/locations.db"


def create_table():

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS locations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL,
            city TEXT,
            country TEXT,
            recorded_at TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def save_location(location):

    create_table()

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO locations
        (latitude, longitude, city, country, recorded_at)
        VALUES (?, ?, ?, ?, ?)
    """, (
        float(location["latitude"]),
        float(location["longitude"]),
        location.get("city"),
        location.get("country"),
        datetime.now().isoformat(timespec="seconds")
    ))

    connection.commit()
    connection.close()


def get_location_history():

    create_table()

    connection = sqlite3.connect(DB_NAME)

    cursor = connection.cursor()

    cursor.execute("""
        SELECT id, latitude, longitude, city, country, recorded_at
        FROM locations
        ORDER BY id DESC
    """)

    records = cursor.fetchall()

    connection.close()

    return records
