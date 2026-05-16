import tkinter as tk
from tkinter import messagebox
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

# ================== GUI ==================
root = tk.Tk()
root.title("Library Management System")
root.geometry("800x600")
root.config(bg="#1e1e2f")

# ================== User Dashboard ==================
def user_dashboard(current_user):
    dashboard = tk.Toplevel(root)
    dashboard.title("User Dashboard")
    dashboard.geometry("600x400")
    dashboard.config(bg="#0b3c5d")

    tk.Label(dashboard, text=f"Welcome {current_user['name']}", font=("Arial", 18, "bold"), bg="#0b3c5d", fg="white").pack(pady=20)

    def search_book():
        win = tk.Toplevel(dashboard); win.title("Search Book"); win.geometry("450x300"); win.config(bg="#2d2d44")
        tk.Label(win, text="Enter book title:", bg="#2d2d44", fg="white").pack(pady=10)
        entry = tk.Entry(win, width=30); entry.pack(pady=5)
        result_label = tk.Label(win, text="", bg="#2d2d44", fg="yellow"); result_label.pack(pady=10)
        def do_search():
            title = entry.get().strip()
            found = [b for b in books if title.lower() in b["title"].lower()]
            if found:
                result_label.config(text="\n".join([f"{b['title']} by {b['author']}" for b in found]))
            else:
                result_label.config(text="Book not found")
        tk.Button(win, text="Search", command=do_search).pack(pady=10)

    def borrow_book():
        win = tk.Toplevel(dashboard); win.title("Borrow Book"); win.geometry("450x350"); win.config(bg="#2d2d44")
        tk.Label(win, text="Book title:", bg="#2d2d44", fg="white").pack(pady=5)
        title_entry = tk.Entry(win, width=30); title_entry.pack(pady=5)
        tk.Label(win, text="Borrow duration (days):", bg="#2d2d44", fg="white").pack(pady=5)
        duration_entry = tk.Entry(win, width=30); duration_entry.pack(pady=5)
        def do_borrow():
            title = title_entry.get().strip()
            try:
                duration = int(duration_entry.get().strip())
                if duration <= 0:
                    raise ValueError
            except:
                messagebox.showerror("Error", "Invalid duration")
                return
            for item in borrowed_books:
                if item["book"] == title:
                    messagebox.showerror("Error", "Book already borrowed")
                    return
            borrow_date = date.today()
            borrowed_books.append({
                "user": current_user["name"],
                "book": title,
                "borrow_date": str(borrow_date),
                "expected_return_date": str(borrow_date + timedelta(days=duration))
            })
            save_file("borrowed_books.json", borrowed_books)
            messagebox.showinfo("Success", f"Book borrowed for {duration} days")
        tk.Button(win, text="Borrow", command=do_borrow).pack(pady=20)

    def return_book():
        win = tk.Toplevel(dashboard); win.title("Return Book"); win.geometry("450x300"); win.config(bg="#2d2d44")
        tk.Label(win, text="Book title:", bg="#2d2d44", fg="white").pack(pady=5)
        title_entry = tk.Entry(win, width=30); title_entry.pack(pady=5)
        def do_return():
            title = title_entry.get().strip()
            for item in borrowed_books:
                if item["book"] == title and item["user"] == current_user["name"]:
                    borrowed_books.remove(item)
                    save_file("borrowed_books.json", borrowed_books)
                    messagebox.showinfo("Success", "Book returned successfully")
                    return
            messagebox.showerror("Error", "You didn't borrow this book")
        tk.Button(win, text="Return", command=do_return).pack(pady=20)

    tk.Button(dashboard, text="Search Book", width=20, height=2, bg="#2196F3", fg="white", command=search_book).pack(pady=5)
    tk.Button(dashboard, text="Borrow Book", width=20, height=2, bg="#2196F3", fg="white", command=borrow_book).pack(pady=5)
    tk.Button(dashboard, text="Return Book", width=20, height=2, bg="#2196F3", fg="white", command=return_book).pack(pady=5)

# ================== Admin Dashboard ==================
def admin_dashboard():
    dashboard = tk.Toplevel(root)
    dashboard.title("Admin Dashboard")
    dashboard.geometry("600x400")
    dashboard.config(bg="#2d2d44")

    def add_book():
        win = tk.Toplevel(dashboard); win.title("Add Book"); win.geometry("400x300"); win.config(bg="#2d2d44")
        tk.Label(win, text="Title:", bg="#2d2d44", fg="white").pack(pady=5)
        title_entry = tk.Entry(win); title_entry.pack(pady=5)
        tk.Label(win, text="Author:", bg="#2d2d44", fg="white").pack(pady=5)
        author_entry = tk.Entry(win); author_entry.pack(pady=5)
        tk.Label(win, text="Year:", bg="#2d2d44", fg="white").pack(pady=5)
        year_entry = tk.Entry(win); year_entry.pack(pady=5)
        tk.Label(win, text="Type:", bg="#2d2d44", fg="white").pack(pady=5)
        type_entry = tk.Entry(win); type_entry.pack(pady=5)
        def save_book():
            books.append({
                "title": title_entry.get(),
                "author": author_entry.get(),
                "year": year_entry.get(),
                "type": type_entry.get()
            })
            save_file("books.json", books)
            messagebox.showinfo("Success", "Book added")
        tk.Button(win, text="Save", command=save_book).pack(pady=10)

    def edit_book():
        win = tk.Toplevel(dashboard); win.title("Edit Book"); win.geometry("400x400"); win.config(bg="#2d2d44")
        tk.Label(win, text="Search Book Title:", bg="#2d2d44", fg="white").pack(pady=5)
        search_entry = tk.Entry(win); search_entry.pack(pady=5)
        tk.Label(win, text="New Title:", bg="#2d2d44", fg="white").pack(pady=5)
        title_entry = tk.Entry(win); title_entry.pack(pady=5)
        tk.Label(win, text="New Author:", bg="#2d2d44", fg="white").pack(pady=5)
        author_entry = tk.Entry(win); author_entry.pack(pady=5)
        tk.Label(win, text="New Year:", bg="#2d2d44", fg="white").pack(pady=5)
        year_entry = tk.Entry(win); year_entry.pack(pady=5)
        def save_edit():
            title = search_entry.get().strip()
            for book in books:
                if book["title"].lower() == title.lower():
                    book["title"] = title_entry.get()
                    book["author"] = author_entry.get()
                    book["year"] = year_entry.get()
                    save_file("books.json", books)
                    messagebox.showinfo("Success", "Book edited")
                    return
            messagebox.showerror("Error", "Book not found")
        tk.Button(win, text="Save Edit", command=save_edit).pack(pady=10)

    def delete_book():
        win = tk.Toplevel(dashboard); win.title("Delete Book"); win.geometry("400x250"); win.config(bg="#2d2d44")
        tk.Label(win, text="Book Title:", bg="#2d2d44", fg="white").pack(pady=5)
        entry = tk.Entry(win); entry.pack(pady=5)
        def do_delete():
            title = entry.get().strip()
            for book in books:
                if book["title"].lower() == title.lower():
                    books.remove(book)
                    save_file("books.json", books)
                    messagebox.showinfo("Success", "Book deleted")
                    return
            messagebox.showerror("Error", "Book not found")
        tk.Button(win, text="Delete", command=do_delete).pack(pady=10)

    tk.Button(dashboard, text="Add Book", width=20, height=2, bg="#4CAF50", fg="white", command=add_book).pack(pady=5)
    tk.Button(dashboard, text="Edit Book", width=20, height=2, bg="#2196F3", fg="white", command=edit_book).pack(pady=5)
    tk.Button(dashboard, text="Delete Book", width=20, height=2, bg="#f44336", fg="white", command=delete_book).pack(pady=5)

# ================== Main Window ==================
tk.Label(root, text="Library Management System", font=("Arial", 20, "bold"), bg="#1e1e2f", fg="white").pack(pady=20)

def login_window():
    win = tk.Toplevel(root); win.title("Login"); win.geometry("400x300"); win.config(bg="#2d2d44")
    tk.Label(win, text="Email:", bg="#2d2d44", fg="white").pack(pady=5)
    email_entry = tk.Entry(win); email_entry.pack(pady=5)
    tk.Label(win, text="Password:", bg="#2d2d44", fg="white").pack(pady=5)
    password_entry = tk.Entry(win, show="*"); password_entry.pack(pady=5)
    def do_login():
        email = email_entry.get().strip()
        password = password_entry.get().strip()
        for user in users:
            if user["email"] == email and user["password"] == password:
                if user["role"] == "admin":
                    admin_dashboard()
                else:
                    user_dashboard(user)
                win.destroy()
                return
        messagebox.showerror("Error", "Invalid email or password")
    tk.Button(win, text="Login", command=do_login).pack(pady=20)

def register_window():
    win = tk.Toplevel(root); win.title("Register"); win.geometry("400x350"); win.config(bg="#2d2d44")
    tk.Label(win, text="Name:", bg="#2d2d44", fg="white").pack(pady=5)
    name_entry = tk.Entry(win); name_entry.pack(pady=5)
    tk.Label(win, text="Email:", bg="#2d2d44", fg="white").pack(pady=5)
    email_entry = tk.Entry(win); email_entry.pack(pady=5)
    tk.Label(win, text="Password:", bg="#2d2d44", fg="white").pack(pady=5)
    password_entry = tk.Entry(win, show="*"); password_entry.pack(pady=5)
    def do_register():
        name = name_entry.get().strip()
        email = email_entry.get().strip()
        password = password_entry.get().strip()
        if not name or not email or not password:
            messagebox.showerror("Error", "Please fill all fields")
            return
        for user in users:
            if user["email"] == email:
                messagebox.showerror("Error", "Email already exists")
                return
        users.append({"name": name, "email": email, "password": password, "role": "user"})
        save_file("users.json", users)
        messagebox.showinfo("Success", f"User {name} registered")
        win.destroy()
    tk.Button(win, text="Register", command=do_register).pack(pady=20)

tk.Button(root, text="Login", width=20, height=2, bg="#4CAF50", fg="white", command=login_window).pack(pady=10)
tk.Button(root, text="Register", width=20, height=2, bg="#2196F3", fg="white", command=register_window).pack(pady=10)

root.mainloop()