# Library Management System

Final semester project — Python.

## Topics Covered & Where

| Topic | Where in the project |
|---|---|
| OOP Part 1 & 2 | `library_system/models.py` — classes, encapsulation via `_` and `__` attributes, `@property` |
| Inheritance | `Person → Member, Librarian` and `Book → PrintedBook, EBook` |
| Polymorphism | Every subclass overrides `display_info()` (and `EBook` overrides `borrow()`) differently |
| Modules & Packages | `library_system/` is a proper Python package (`__init__.py`, `models.py`, `database.py`, `data_io.py`) |
| Virtual Environment & Requirements | `requirements.txt` + instructions inside it |
| Publishing on PyPI & GitHub | `setup.py` (packaging) + this `README.md` (GitHub docs) |
| JSON with Python | `library_system/data_io.py` → `export_books_to_json()` / `import_books_from_json()` |
| Serialization & Data Persistence | `library_system/data_io.py` → `serialize_books()` / `deserialize_books()` using `pickle` |
| SQLite with Python | `library_system/database.py` — full CRUD with `sqlite3` (books, members, transactions tables) |

## How to Run

### Option A — Google Colab (recommended for you)
1. Upload the whole `library_management_system` folder to Colab (or unzip it there).
2. In a Colab cell, run:
   ```python
   %cd library_management_system
   !python main.py
   ```
3. Follow the on-screen menu (type numbers 1–10, 0 to exit).

> Note: `sqlite3` and `json` and `pickle` are all **built into Python** —
> you do NOT need to `pip install` anything for this project to work.

### Option B — Local machine
```bash
python -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## Project Structure
```
library_management_system/
├── library_system/
│   ├── __init__.py
│   ├── models.py       # OOP, Inheritance, Polymorphism
│   ├── database.py      # SQLite
│   └── data_io.py       # JSON + Serialization
├── main.py               # Entry point / menu
├── requirements.txt
├── setup.py
└── README.md
```

## How to Publish to GitHub
```bash
git init
git add .
git commit -m "Initial commit - Library Management System"
git branch -M main
git remote add origin <your-empty-github-repo-url>
git push -u origin main
```
