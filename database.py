import sqlite3

DB_NAME = "bot.db"


def create_database():
    with sqlite3.connect(DB_NAME) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS applications (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                phone TEXT NOT NULL,
                created_at TEXT DEFAULT CURRENT_TIMESTAMP
            )
            """
        )


def add_application(name, phone):
    with sqlite3.connect(DB_NAME) as connection:
        connection.execute(
            "INSERT INTO applications (name, phone) VALUES (?, ?)",
            (name, phone),
        )


def get_applications(limit=10):
    with sqlite3.connect(DB_NAME) as connection:
        cursor = connection.execute(
            "SELECT id, name, phone, created_at "
            "FROM applications ORDER BY id DESC LIMIT ?",
            (limit,),
        )
        return cursor.fetchall()