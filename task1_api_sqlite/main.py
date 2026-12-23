
import requests
import sqlite3


def fetch_books():
    url = "https://openlibrary.org/search.json?q=the+three+body+problem+liu+cixin&limit=5"

    response = requests.get(url, timeout=15)
    response.raise_for_status()

    data = response.json()
    return data["docs"]


def store_books(books):
    connection = sqlite3.connect("books.db")
    cursor = connection.cursor()

    cursor.execute("DROP TABLE IF EXISTS books")

    cursor.execute("""
        CREATE TABLE books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT,
            publish_year INTEGER
        )
    """)

    for book in books:
        title = book.get("title") or "Unknown"
        author = ", ".join(book.get("author_name") or [])
        year = book.get("first_publish_year")

        cursor.execute("""
            INSERT INTO books (title, author, publish_year)
            VALUES (?, ?, ?)
        """, (title, author, year))

    connection.commit()
    connection.close()


def display_books():
    connection = sqlite3.connect("books.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM books")
    records = cursor.fetchall()

    print("\nBooks stored in database:")

    for record in records:
        print(record)

    print("\nTotal books stored:", len(records))

    connection.close()


if __name__ == "__main__":
    books = fetch_books()

    print("Books retrieved:", len(books))

    store_books(books)

    print("Books stored successfully!")

    display_books()
