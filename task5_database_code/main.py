
import sqlite3

conn = sqlite3.connect("library.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    author TEXT NOT NULL,
    status TEXT DEFAULT 'Available'
)
""")
conn.commit()


def add_book():
    try:
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        cursor.execute(
            "INSERT INTO books (id, title, author) VALUES (?, ?, ?)",
            (book_id, title, author)
        )
        conn.commit()
        print("Book added successfully!")

    except sqlite3.IntegrityError:
        print("Book ID already exists!")

    except ValueError:
        print("Please enter a valid ID!")


def view_books():
    cursor.execute("SELECT * FROM books")
    books = cursor.fetchall()

    if books:
        print("\nID | Title | Author | Status")
        for book in books:
            print(book)
    else:
        print("No books available.")


def search_book():
    try:
        book_id = int(input("Enter Book ID: "))
        cursor.execute("SELECT * FROM books WHERE id = ?", (book_id,))
        book = cursor.fetchone()

        if book:
            print("Book Details:", book)
        else:
            print("Book not found!")

    except ValueError:
        print("Invalid ID!")


def update_book():
    try:
        book_id = int(input("Enter Book ID: "))
        status = input("Enter status (Available/Issued): ").strip().title()

        if status not in ("Available", "Issued"):
            print("Invalid status!")
            return

        cursor.execute(
            "UPDATE books SET status = ? WHERE id = ?",
            (status, book_id)
        )
        conn.commit()

        if cursor.rowcount:
            print("Book status updated!")
        else:
            print("Book not found!")

    except ValueError:
        print("Invalid ID!")


def delete_book():
    try:
        book_id = int(input("Enter Book ID: "))
        cursor.execute("DELETE FROM books WHERE id = ?", (book_id,))
        conn.commit()

        if cursor.rowcount:
            print("Book deleted!")
        else:
            print("Book not found!")

    except ValueError:
        print("Invalid ID!")


while True:
    print("\n--- LIBRARY MANAGEMENT SYSTEM ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Update Book Status")
    print("5. Delete Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_book()
    elif choice == "2":
        view_books()
    elif choice == "3":
        search_book()
    elif choice == "4":
        update_book()
    elif choice == "5":
        delete_book()
    elif choice == "6":
        print("Thank you!")
        break
    else:
        print("Invalid choice!")

conn.close()
