"""
LIBRARY MANAGEMENT SYSTEM — SINGLE-FILE COLAB VERSION
========================================================
Isko seedha ek Google Colab cell mein paste karo aur RUN karo.
Koi extra install / VS Code / folder upload zaroori NAHI.

sqlite3, json, pickle — ye sab Python ke built-in modules hain,
isliye "mere pass sqlite nahi hai" wali tension bilkul mat lo,
ye already Python ke andar available hota hai.

Covers: OOP, Inheritance, Polymorphism, JSON, Serialization
(pickle), SQLite, Encapsulation.
"""

import sqlite3
import json
import pickle
from datetime import date

DB_NAME = "library.db"


# ============================================================
# 1) OOP + INHERITANCE + POLYMORPHISM + ENCAPSULATION
# ============================================================
class Person:
    def __init__(self, name, age, contact):
        self._name = name
        self._age = age
        self.__contact = contact   # private attribute (encapsulation)

    @property
    def name(self):
        return self._name

    @property
    def contact(self):
        return self.__contact

    def display_info(self):
        return f"Name: {self._name}, Age: {self._age}"

    def __str__(self):
        return self.display_info()


class Member(Person):
    def __init__(self, name, age, contact, membership_id):
        super().__init__(name, age, contact)
        self.membership_id = membership_id
        self.borrowed_books = []

    def borrow_book(self, title):
        self.borrowed_books.append(title)

    def return_book(self, title):
        if title in self.borrowed_books:
            self.borrowed_books.remove(title)

    def display_info(self):   # POLYMORPHISM: overrides Person.display_info
        return (f"[Member] ID:{self.membership_id}, Name:{self._name}, "
                f"Borrowed:{len(self.borrowed_books)}")


class Librarian(Person):
    def __init__(self, name, age, contact, staff_id):
        super().__init__(name, age, contact)
        self.staff_id = staff_id

    def display_info(self):   # POLYMORPHISM: overrides differently than Member
        return f"[Librarian] Staff ID:{self.staff_id}, Name:{self._name}"


class Book:
    def __init__(self, title, author, isbn, available=True):
        self.title = title
        self.author = author
        self.isbn = isbn
        self.available = available

    def display_info(self):
        status = "Available" if self.available else "Borrowed"
        return f"'{self.title}' by {self.author} (ISBN:{self.isbn}) - {status}"

    def borrow(self):
        if self.available:
            self.available = False
            return True
        return False

    def return_book(self):
        self.available = True

    def to_dict(self):
        return {"type": "Book", "title": self.title, "author": self.author,
                "isbn": self.isbn, "available": self.available}


class PrintedBook(Book):
    def __init__(self, title, author, isbn, shelf_location, available=True):
        super().__init__(title, author, isbn, available)
        self.shelf_location = shelf_location

    def display_info(self):   # POLYMORPHISM
        return f"{super().display_info()} | Shelf:{self.shelf_location}"

    def to_dict(self):
        d = super().to_dict()
        d.update({"type": "PrintedBook", "shelf_location": self.shelf_location})
        return d


class EBook(Book):
    def __init__(self, title, author, isbn, file_size_mb, available=True):
        super().__init__(title, author, isbn, available)
        self.file_size_mb = file_size_mb

    def borrow(self):   # POLYMORPHISM: EBooks are always downloadable
        self.available = True
        return True

    def display_info(self):   # POLYMORPHISM
        return f"{super().display_info()} | Size:{self.file_size_mb}MB (digital)"

    def to_dict(self):
        d = super().to_dict()
        d.update({"type": "EBook", "file_size_mb": self.file_size_mb})
        return d


def book_from_dict(d):
    if d["type"] == "PrintedBook":
        return PrintedBook(d["title"], d["author"], d["isbn"], d["shelf_location"], d["available"])
    elif d["type"] == "EBook":
        return EBook(d["title"], d["author"], d["isbn"], d["file_size_mb"], d["available"])
    return Book(d["title"], d["author"], d["isbn"], d["available"])


# ============================================================
# 2) SQLITE (built into Python — no installation needed)
# ============================================================
def get_connection():
    return sqlite3.connect(DB_NAME)


def create_tables():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS books (
        isbn TEXT PRIMARY KEY, title TEXT, author TEXT,
        type TEXT, extra TEXT, available INTEGER)""")
    cur.execute("""CREATE TABLE IF NOT EXISTS members (
        membership_id TEXT PRIMARY KEY, name TEXT, age INTEGER, contact TEXT)""")
    cur.execute("""CREATE TABLE IF NOT EXISTS transactions (
        id INTEGER PRIMARY KEY AUTOINCREMENT, membership_id TEXT,
        isbn TEXT, action TEXT, txn_date TEXT)""")
    conn.commit()
    conn.close()


def insert_book(book):
    d = book.to_dict()
    extra = d.get("shelf_location") or d.get("file_size_mb") or ""
    conn = get_connection()
    conn.execute("INSERT OR REPLACE INTO books VALUES (?,?,?,?,?,?)",
                 (d["isbn"], d["title"], d["author"], d["type"], str(extra), int(d["available"])))
    conn.commit()
    conn.close()


def insert_member(member):
    conn = get_connection()
    conn.execute("INSERT OR REPLACE INTO members VALUES (?,?,?,?)",
                 (member.membership_id, member.name, member._age, member.contact))
    conn.commit()
    conn.close()


def log_transaction(membership_id, isbn, action):
    conn = get_connection()
    conn.execute("INSERT INTO transactions (membership_id, isbn, action, txn_date) VALUES (?,?,?,?)",
                 (membership_id, isbn, action, str(date.today())))
    conn.commit()
    conn.close()


def update_book_availability(isbn, available):
    conn = get_connection()
    conn.execute("UPDATE books SET available=? WHERE isbn=?", (int(available), isbn))
    conn.commit()
    conn.close()


def fetch_all_books():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM books").fetchall()
    conn.close()
    return rows


def fetch_all_members():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM members").fetchall()
    conn.close()
    return rows


def fetch_all_transactions():
    conn = get_connection()
    rows = conn.execute("SELECT * FROM transactions ORDER BY id DESC").fetchall()
    conn.close()
    return rows


# ============================================================
# 3) JSON + SERIALIZATION (pickle) — Data Persistence
# ============================================================
def export_books_to_json(books, filename="books_backup.json"):
    with open(filename, "w") as f:
        json.dump([b.to_dict() for b in books], f, indent=4)
    print(f"[JSON] {len(books)} books exported -> {filename}")


def import_books_from_json(filename="books_backup.json"):
    with open(filename) as f:
        data = json.load(f)
    books = [book_from_dict(d) for d in data]
    print(f"[JSON] {len(books)} books imported <- {filename}")
    return books


def serialize_books(books, filename="books.pkl"):
    with open(filename, "wb") as f:
        pickle.dump(books, f)
    print(f"[Pickle] {len(books)} objects serialized -> {filename}")


def deserialize_books(filename="books.pkl"):
    with open(filename, "rb") as f:
        books = pickle.load(f)
    print(f"[Pickle] {len(books)} objects loaded <- {filename}")
    return books


# ============================================================
# 4) DEMO / MENU
# ============================================================
def seed_demo_data():
    books = [
        PrintedBook("Python Crash Course", "Eric Matthes", "ISBN001", "Rack A1"),
        PrintedBook("Clean Code", "Robert Martin", "ISBN002", "Rack B2"),
        EBook("Automate the Boring Stuff", "Al Sweigart", "ISBN003", 12.5),
    ]
    members = [
        Member("Ali Raza", 20, "ali@example.com", "M001"),
        Member("Sara Khan", 22, "sara@example.com", "M002"),
    ]
    librarian = Librarian("Mr. Ahmed", 40, "ahmed@example.com", "L001")
    for b in books:
        insert_book(b)
    for m in members:
        insert_member(m)
    print(f"[Setup] Demo data loaded. {librarian.display_info()}")
    return books, members


def view_books():
    print("\n--- All Books (SQLite) ---")
    for isbn, title, author, btype, extra, available in fetch_all_books():
        status = "Available" if available else "Borrowed"
        print(f"[{btype}] '{title}' by {author} (ISBN:{isbn}) - {status} | {extra}")


def view_members():
    print("\n--- All Members (SQLite) ---")
    for row in fetch_all_members():
        print(f"ID:{row[0]} Name:{row[1]} Age:{row[2]} Contact:{row[3]}")


def view_transactions():
    print("\n--- Transactions ---")
    for row in fetch_all_transactions():
        # row = (id, membership_id, isbn, action, txn_date)
        _id, membership_id, isbn, action, txn_date = row
        print(f"Member:{membership_id} Book:{isbn} Action:{action} Date:{txn_date}")


def main_menu():
    create_tables()
    demo_books = None

    menu = """
========== LIBRARY MANAGEMENT SYSTEM ==========
1. Load demo data
2. View all books
3. View all members
4. Borrow a book
5. Return a book
6. View transaction history
7. Export books to JSON
8. Import books from JSON
9. Serialize books (pickle)
10. Deserialize books (pickle)
0. Exit
================================================
"""
    while True:
        print(menu)
        choice = input("Enter choice: ").strip()

        if choice == "1":
            demo_books, _ = seed_demo_data()
        elif choice == "2":
            view_books()
        elif choice == "3":
            view_members()
        elif choice == "4":
            mid = input("Membership ID: ").strip()
            isbn = input("Book ISBN: ").strip()
            rows = fetch_all_books()
            match = next((r for r in rows if r[0] == isbn), None)
            if not match:
                print("Book not found.")
            elif match[5] == 0:
                print("Already borrowed.")
            else:
                update_book_availability(isbn, False)
                log_transaction(mid, isbn, "BORROW")
                print(f"[OK] {mid} borrowed {isbn}")
        elif choice == "5":
            mid = input("Membership ID: ").strip()
            isbn = input("Book ISBN: ").strip()
            update_book_availability(isbn, True)
            log_transaction(mid, isbn, "RETURN")
            print(f"[OK] {mid} returned {isbn}")
        elif choice == "6":
            view_transactions()
        elif choice == "7":
            if demo_books is None:
                print("Load demo data first (option 1).")
            else:
                export_books_to_json(demo_books)
        elif choice == "8":
            for b in import_books_from_json():
                print(" -", b.display_info())
        elif choice == "9":
            if demo_books is None:
                print("Load demo data first (option 1).")
            else:
                serialize_books(demo_books)
        elif choice == "10":
            for b in deserialize_books():
                print(" -", b.display_info())
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main_menu()
