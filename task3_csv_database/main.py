
import csv
import sqlite3
import os

CSV_FILE = "users.csv"
DB_FILE = "users.db"


def import_users():
    if not os.path.exists(CSV_FILE):
        raise FileNotFoundError("users.csv not found")

    connection = sqlite3.connect(DB_FILE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE
        )
    """)

    inserted = 0

    with open(CSV_FILE, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        if not reader.fieldnames or not {"name", "email"}.issubset(reader.fieldnames):
            raise ValueError("CSV must contain name and email columns")

        for row in reader:
            try:
                cursor.execute(
                    "INSERT INTO users (name, email) VALUES (?, ?)",
                    (row["name"].strip(), row["email"].strip())
                )
                inserted += 1
            except sqlite3.IntegrityError:
                print(f"Skipping duplicate email: {row['email']}")

    connection.commit()

    cursor.execute("SELECT id, name, email FROM users")
    users = cursor.fetchall()

    print(f"\nSuccessfully inserted: {inserted}")
    print("\nUsers stored in database:")

    for user in users:
        print(user)

    connection.close()


if __name__ == "__main__":
    import_users()
