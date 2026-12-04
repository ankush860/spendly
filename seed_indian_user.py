import random
from datetime import datetime
from werkzeug.security import generate_password_hash
from database.db import get_db, init_db

# Make sure tables exist
init_db()

FIRST_NAMES = [
    "Aarav", "Priya", "Rahul", "Ananya", "Vikram", "Neha", "Rajesh", "Kavita",
    "Arjun", "Pooja", "Siddharth", "Riya", "Aditya", "Sneha", "Rohan", "Meera",
    "Amit", "Divya", "Suresh", "Lakshmi"
]

LAST_NAMES = [
    "Sharma", "Patel", "Singh", "Kumar", "Verma", "Iyer", "Nair", "Gupta",
    "Rao", "Das", "Joshi", "Kulkarni", "Reddy", "Chatterjee", "Deshmukh"
]

DOMAINS = ["gmail.com", "yahoo.co.in", "outlook.com", "hotmail.com"]

db = get_db()
cursor = db.cursor()

while True:
    first_name = random.choice(FIRST_NAMES)
    last_name = random.choice(LAST_NAMES)
    name = f"{first_name} {last_name}"

    num_suffix = random.randint(10, 999)
    domain = random.choice(DOMAINS)
    email = f"{first_name.lower()}.{last_name.lower()}{num_suffix}@{domain}"

    cursor.execute("SELECT id FROM users WHERE email = ?", (email,))
    if not cursor.fetchone():
        break

hashed_password = generate_password_hash("password123")
created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

cursor.execute("""
    INSERT INTO users (name, email, password, created_at)
    VALUES (?, ?, ?, ?)
""", (name, email, hashed_password, created_at))

db.commit()
user_id = cursor.lastrowid
db.close()

print(f"ID: {user_id}")
print(f"Name: {name}")
print(f"Email: {email}")
