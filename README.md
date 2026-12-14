# Library Management System (Python)

A small library management application in Python that keeps all of its data in local JSON files. It ships two front ends over the same data: a Tkinter desktop application (`gui_finaly.py`) and a console application (`maincode.py`).

## What it does

Both front ends share the same three data files and the same rules:

- Members log in with an email and password stored in `users.json`. Accounts with the role `admin` open the admin side, every other account opens the member side.
- A title can be borrowed by one member at a time. Availability is worked out from `borrowed_books.json`, so a book that is out does not appear in the available list.
- Borrowing asks for a duration in days and records the borrow date together with the expected return date (`borrow_date + duration`).
- Returning a book removes that member's record from `borrowed_books.json`.

### Desktop application (`gui_finaly.py`)

- Login and self-registration, where registration always creates a member account.
- Admin dashboard: add a book (title, author, year, type), edit a book's details, delete a book.
- Member dashboard: search the catalogue by part of a title, borrow a book for a number of days, return a book.

### Console application (`maincode.py`)

- Admin menu: view all books, add a book, delete a book, view users, add a user, delete a user (an admin cannot delete their own account), and view every borrowed book with its expected return date.
- Member menu: list the books that are currently available, borrow a book for a number of days, return a book.

The console version covers more admin work, including user management and the borrowing register; the desktop version is the easier one to use day to day.

## Data files

| File | Contents |
|---|---|
| `users.json` | Accounts: name, email, password and role. Three demo accounts ship with the repository. |
| `borrowed_books.json` | Active loans: member name, book title, borrow date, expected return date |
| `books.json` | Catalogue. It is created empty on first run because it is not committed. |

## Technology stack

- Python 3
- Tkinter for the desktop interface
- `json` and `datetime` from the standard library only, so there is nothing to install

## Run it

```bash
# desktop application
python gui_finaly.py

# console version
python maincode.py
```

Both programs read and write the JSON files in the working directory, so start them from the repository root.

## Limitations

This is a learning project. Passwords are stored in plain text, the JSON files have no locking, books are identified by title rather than by an ID, and due dates are recorded but not enforced (there is no fine and no automatic overdue status). A real deployment would need password hashing, a proper database and stable record IDs.

## Author

Mohamed Halmey - AI & Data Science student at Elsewedy University of Technology.
