"""
main.py
--------
Library Management System — Final Project
Yeh file saare modules ko istemal karke ek menu-driven program chalati hai.

RUN (Google Colab mein):
    Colab cell mein simply:  !python main.py
    (agar tum poora folder Colab par upload kar chuke ho)
"""

from library_system import Member, Librarian, PrintedBook, EBook
from library_system import database
from library_system import data_io


def seed_demo_data():
    """Kuch demo books/members bana deta hai taake test karna aasan ho."""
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
        database.insert_book(b)
    for m in members:
        database.insert_member(m)

    print(f"[Setup] Demo data loaded. Librarian on duty: {librarian.display_info()}")
    return books, members


def view_books():
    print("\n--- All Books (from SQLite) ---")
    for row in database.fetch_all_books():
        isbn, title, author, btype, extra, available = row
        status = "Available" if available else "Borrowed"
        print(f"[{btype}] '{title}' by {author} (ISBN:{isbn}) - {status} | extra: {extra}")


def view_members():
    print("\n--- All Members (from SQLite) ---")
    for row in database.fetch_all_members():
        print(f"ID:{row[0]} Name:{row[1]} Age:{row[2]} Contact:{row[3]}")


def borrow_flow(membership_id, isbn):
    books_rows = database.fetch_all_books()
    match = next((r for r in books_rows if r[0] == isbn), None)
    if not match:
        print("Book not found.")
        return
    if match[5] == 0:
        print("Book already borrowed.")
        return
    database.update_book_availability(isbn, False)
    database.log_transaction(membership_id, isbn, "BORROW")
    print(f"[OK] Member {membership_id} borrowed book {isbn}")


def return_flow(membership_id, isbn):
    database.update_book_availability(isbn, True)
    database.log_transaction(membership_id, isbn, "RETURN")
    print(f"[OK] Member {membership_id} returned book {isbn}")


def view_transactions():
    print("\n--- Transaction History ---")
    for row in database.fetch_all_transactions():
        # row = (membership_id, isbn, action, txn_date) - see database.fetch_all_transactions
        membership_id, isbn, action, txn_date = row
        print(f"Member:{membership_id} Book:{isbn} Action:{action} Date:{txn_date}")


def main_menu():
    database.create_tables()
    demo_books, demo_members = None, None

    menu = """
========== LIBRARY MANAGEMENT SYSTEM ==========
1. Load demo data (books + members)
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
=================================================
"""
    while True:
        print(menu)
        choice = input("Enter choice: ").strip()

        if choice == "1":
            demo_books, demo_members = seed_demo_data()
        elif choice == "2":
            view_books()
        elif choice == "3":
            view_members()
        elif choice == "4":
            mid = input("Membership ID: ").strip()
            isbn = input("Book ISBN: ").strip()
            borrow_flow(mid, isbn)
        elif choice == "5":
            mid = input("Membership ID: ").strip()
            isbn = input("Book ISBN: ").strip()
            return_flow(mid, isbn)
        elif choice == "6":
            view_transactions()
        elif choice == "7":
            if demo_books is None:
                print("Load demo data first (option 1).")
            else:
                data_io.export_books_to_json(demo_books)
        elif choice == "8":
            loaded = data_io.import_books_from_json()
            for b in loaded:
                print(" -", b.display_info())   # POLYMORPHISM in action
        elif choice == "9":
            if demo_books is None:
                print("Load demo data first (option 1).")
            else:
                data_io.serialize_books(demo_books)
        elif choice == "10":
            loaded = data_io.deserialize_books()
            for b in loaded:
                print(" -", b.display_info())
        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")


if __name__ == "__main__":
    main_menu()
