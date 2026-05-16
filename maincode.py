import json
from datetime import date, timedelta
import os

# ================== Functions ==================
def load_file(filename):
    if not os.path.exists(filename):
        with open(filename, "w") as f:
            json.dump([], f)
    with open(filename, "r") as f:
        return json.load(f)

def save_file(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

# ================== Load Data ==================
books = load_file("books.json")
users = load_file("users.json")
borrowed_books = load_file("borrowed_books.json")

# ================== Login ==================
current_user = None

while current_user is None:
    email = input("Enter email: ")
    password = input("Enter password: ")

    for user in users:
        if user.get("email") == email and user.get("password") == password:
            current_user = user
            break

    if current_user is None:
        print("Login failed, try again!\n")

print("\nLogin successful")
print("Welcome", current_user.get("name", "User"))
print("Role:", current_user.get("role", "user"))

# ================== Admin Menu ==================
def admin_menu():
    global users, books, borrowed_books

    while True:
        print("""
Admin Menu
1. View books
2. Add book
3. Delete book
4. View users
5. Add user
6. Delete user
7. View borrowed books
8. Exit
""")
        choice = input("Choose: ")

        if choice == "1":
            if not books:
                print("No books available")
            for book in books:
                print(
                    book.get("title", "Unknown Title"), "-", 
                    book.get("author", "Unknown Author"), "-", 
                    book.get("year", "Unknown Year"), "-", 
                    book.get("type", "Unknown Type")
                )

        elif choice == "2":
            title = input("Title: ")
            author = input("Author: ")
            year = input("Year: ")
            book_type = input("Type: ")

            books.append({
                "title": title,
                "author": author,
                "year": year,
                "type": book_type
            })
            save_file("books.json", books)
            print("Book added")

        elif choice == "3":
            title = input("Book title: ")

            for book in books:
                if book.get("title") == title:
                    books.remove(book)
                    save_file("books.json", books)
                    print("Book deleted")
                    break
            else:
                print("Book not found")

        elif choice == "4":
            if not users:
                print("No users available")
            for user in users:
                print(
                    user.get("name", "Unknown Name"), "-", 
                    user.get("role", "user"), "-", 
                    user.get("email", "Unknown Email")
                )

        elif choice == "5":
            name = input("Name: ")
            email = input("Email: ")
            password = input("Password: ")
            role = input("Role (admin/user): ")

            users.append({
                "name": name,
                "role": role,
                "email": email,
                "password": password
            })
            save_file("users.json", users)
            print("User added")

        elif choice == "6":
            email = input("User email to delete: ")

            if email == current_user.get("email"):
                print("You cannot delete yourself")
                continue

            for user in users:
                if user.get("email") == email:
                    users.remove(user)
                    save_file("users.json", users)
                    print("User deleted")
                    break
            else:
                print("User not found")

        elif choice == "7":
            if not borrowed_books:
                print("No borrowed books")
            else:
                for item in borrowed_books:
                    print(
                        item.get("user", "Unknown User"), "-", 
                        item.get("book", "Unknown Book"), 
                        "- Borrowed:", item.get("borrow_date", "Unknown Date"),
                        "- Expected Return:", item.get("expected_return_date", "Unknown Date")
                    )

        elif choice == "8":
            print("Goodbye Admin")
            break

        else:
            print("Wrong choice")

# ================== User Menu ==================
def user_menu():
    while True:
        print("""
User Menu
1. View available books
2. Borrow book
3. Return book
4. Exit
""")
        choice = input("Choose: ")

        if choice == "1":  # View available books
            borrowed_titles = [item.get("book","") for item in borrowed_books]
            available_books = [book.get("title","Unknown Title") for book in books if book.get("title","") not in borrowed_titles]

            if not available_books:
                print("No books available")
            else:
                for title in available_books:
                    print(title)

        elif choice == "2":  # Borrow Book
            title = input("Enter book title to borrow: ")

            for book in books:
                if book.get("title") == title:
                    for item in borrowed_books:
                        if item.get("book") == title:
                            print("Book already borrowed")
                            break
                    else:
                        # طلب مدة الاستعارة بعد اسم الكتاب
                        while True:
                            duration = input("Enter borrow duration in days: ")
                            try:
                                duration_days = int(duration)
                                if duration_days <= 0:
                                    print("Duration must be positive")
                                    continue
                                break
                            except ValueError:
                                print("Invalid input, please enter a number")

                        borrow_date = date.today()
                        expected_return_date = borrow_date + timedelta(days=duration_days)

                        borrowed_books.append({
                            "user": current_user.get("name","Unknown User"),
                            "book": title,
                            "borrow_date": str(borrow_date),
                            "expected_return_date": str(expected_return_date)
                        })
                        save_file("borrowed_books.json", borrowed_books)
                        print(f"Book borrowed for {duration_days} days. Expected return date: {expected_return_date}")
                        print("DEBUG: borrowed_books.json updated:", borrowed_books)  # للتأكيد

                    break
            else:
                print("Book not found")

        elif choice == "3":  # Return Book
            title = input("Enter book title to return: ")

            for item in borrowed_books:
                if item.get("book") == title and item.get("user") == current_user.get("name"):
                    borrowed_books.remove(item)  # حذف السجل بعد الترجيع
                    save_file("borrowed_books.json", borrowed_books)
                    print(f"Book '{title}' returned successfully and removed from borrowed records")
                    print("DEBUG: borrowed_books.json updated:", borrowed_books)  # للتأكيد
                    break
            else:
                print("You didn't borrow this book or it has been returned already")

        elif choice == "4":
            print("Goodbye")
            break

        else:
            print("Wrong choice")

# ================== Run Menu ==================
if current_user.get("role") == "admin":
    admin_menu()
else:
    user_menu()