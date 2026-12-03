import sqlite3
import os

DATABASE_PATH = os.path.join(os.path.dirname(__file__), '..', 'expense_tracker.db')


def get_db():
    """Returns a SQLite connection with row_factory and foreign_keys enabled."""
    db = sqlite3.connect(DATABASE_PATH)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys = ON')
    return db


def init_db():
    """Creates all tables using CREATE TABLE IF NOT EXISTS."""
    db = get_db()
    cursor = db.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL
        )
    ''')

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            description TEXT NOT NULL,
            date TEXT NOT NULL,
            category TEXT NOT NULL DEFAULT 'General',
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
    ''')

    db.commit()
    db.close()


def seed_db():
    """Inserts sample data for development."""
    db = get_db()
    cursor = db.cursor()

    # Sample users
    cursor.execute('''
        INSERT OR IGNORE INTO users (name, email, password)
        VALUES ('John Doe', 'john@example.com', 'password123')
    ''')

    cursor.execute('''
        INSERT OR IGNORE INTO users (name, email, password)
        VALUES ('Jane Smith', 'jane@example.com', 'password456')
    ''')

    # Sample expenses for John Doe (user_id = 1)
    cursor.execute('''
        INSERT OR IGNORE INTO expenses (user_id, amount, description, date, category)
        VALUES (1, 50.00, 'Groceries', '2024-01-15', 'Food')
    ''')

    cursor.execute('''
        INSERT OR IGNORE INTO expenses (user_id, amount, description, date, category)
        VALUES (1, 25.50, 'Gas', '2024-01-16', 'Transportation')
    ''')

    cursor.execute('''
        INSERT OR IGNORE INTO expenses (user_id, amount, description, date, category)
        VALUES (1, 15.00, 'Coffee', '2024-01-17', 'Food')
    ''')

    # Sample expenses for Jane Smith (user_id = 2)
    cursor.execute('''
        INSERT OR IGNORE INTO expenses (user_id, amount, description, date, category)
        VALUES (2, 100.00, 'Electricity Bill', '2024-01-15', 'Utilities')
    ''')

    cursor.execute('''
        INSERT OR IGNORE INTO expenses (user_id, amount, description, date, category)
        VALUES (2, 500.00, 'Salary', '2024-01-20', 'Income')
    ''')

    db.commit()
    db.close()