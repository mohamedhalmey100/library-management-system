# Python Library Management System

An educational library management application built with Python and Tkinter. It supports both administrators and library users, with local JSON files used for lightweight data persistence.

## Features

### Administrator

- Secure login screen
- View, add, edit, and delete books
- View, add, and delete users
- Review borrowed-book records

### Library User

- Register and log in
- Search for books
- Borrow a book for a selected number of days
- Track expected return dates
- Return borrowed books

## Technology Stack

- Python 3
- Tkinter
- JSON file storage
- Object-oriented and modular programming concepts

## Run the GUI

```bash
python gui_finaly.py
```

The project uses only Python standard-library modules, so no additional packages are required.

## Alternative CLI Version

The repository also includes a terminal-based version:

```bash
python maincode.py
```

## Data Files

- `users.json` - local demonstration accounts
- `borrowed_books.json` - active borrowing records
- `books.json` - created automatically if it does not exist

## Important Note

This project is intended for learning and demonstration. Credentials are stored in local JSON files and must be replaced with password hashing and a proper database before any production use.

## Author

Mohamed Halmey - AI & Data Science student at Elsewedy University of Technology.
