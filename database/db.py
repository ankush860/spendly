import sqlite3
import os
from werkzeug.security import generate_password_hash

DATABASE_PATH = os.path.join(os.path.dirname(__file__), '..', 'expense_tracker.db')


def get_db():
    """Returns a SQLite connection with row_factory and foreign_keys enabled."""
    db = sqlite3.connect(DATABASE_PATH)
    db.row_factory = sqlite3.Row
    db.execute('PRAGMA foreign_keys = ON')
    return db


def get_user_by_email(email):
    """Returns the user row for the given email, or None if not found."""
    db = get_db()
    cursor = db.cursor()
    cursor.execute(
        "SELECT * FROM users WHERE email = ?",
        (email,)
    )
    user = cursor.fetchone()
    db.close()
    return user


def init_db():
    """Creates all tables using CREATE TABLE IF NOT EXISTS."""
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            password TEXT NOT NULL,
            created_at TEXT DEFAULT 'now'
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS expenses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            amount REAL NOT NULL,
            category TEXT NOT NULL,
            date TEXT NOT NULL,
            description TEXT,
            created_at TEXT DEFAULT 'now',
            FOREIGN KEY (user_id) REFERENCES users (id) ON DELETE CASCADE
        )
    """)

    db.commit()
    db.close()


def seed_db():
    """Inserts sample data for development."""
    db = get_db()
    cursor = db.cursor()

    # Check if users table already contains data (prevent duplicates)
    cursor.execute('SELECT COUNT(*) FROM users')
    if cursor.fetchone()[0] > 0:
        db.close()
        return

    # Create demo user with hashed password
    hashed_password = generate_password_hash('demo123')

    cursor.execute("""
        INSERT INTO users (name, email, password)
        VALUES (?, ?, ?)
    """, ('Demo User', 'demo@spendly.com', hashed_password))

    user_id = cursor.lastrowid

    # Insert 8 sample expenses covering multiple categories
    expenses = [
        (user_id, 50.00, 'Food', '2024-01-10', 'Groceries'),
        (user_id, 25.00, 'Transport', '2024-01-12', 'Taxi'),
        (user_id, 120.00, 'Bills', '2024-01-08', 'Electricity'),
        (user_id, 35.00, 'Health', '2024-01-15', 'Medicine'),
        (user_id, 200.00, 'Entertainment', '2024-01-14', 'Movie tickets'),
        (user_id, 150.00, 'Shopping', '2024-01-16', 'Clothes'),
        (user_id, 8.50, 'Transport', '2024-01-18', 'Bus fare'),
        (user_id, 25.00, 'Other', '2024-01-20', 'Gift'),
    ]

    for expense in expenses:
        cursor.execute("""
            INSERT INTO expenses (user_id, amount, category, date, description)
            VALUES (?, ?, ?, ?, ?)
        """, expense)

    db.commit()
    db.close()