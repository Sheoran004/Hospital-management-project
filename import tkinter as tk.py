import tkinter as tk
from tkinter import messagebox
import mysql.connector

# MySQL Connection
def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",        # ← apne hisaab se change karein agar root nahi hai
        password="root",        # ← agar password hai to yahaan likhein
        database="hospital_db"
    )

# Login Function
def login():
    uname = username_entry.get()
    pwd = password_entry.get()

    if uname == "" or pwd == "":
        messagebox.showerror("Error", "All fields are required")
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()
        query = "SELECT * FROM users WHERE username=%s AND password=%s"
        cursor.execute(query, (uname, pwd))
        result = cursor.fetchone()

        if result:
            messagebox.showinfo("Success", f"Welcome, {uname}!")
            root.destroy()
            open_dashboard(uname)
        else:
            messagebox.showerror("Error", "Invalid username or password")

        conn.close()

    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error: {err}")

# Dummy dashboard after login
def open_dashboard(user):
    dash = tk.Tk()
    dash.title("Hospital Management Dashboard")
    dash.geometry("400x200")
    tk.Label(dash, text=f"Hello, {user}!", font=("Arial", 18)).pack(pady=20)
    tk.Label(dash, text="Hospital Management System Dashboard").pack()
    dash.mainloop()

# GUI Design
root = tk.Tk()
root.title("Hospital Login System")
root.geometry("400x300")

tk.Label(root, text="Hospital Management Login", font=("Arial", 16)).pack(pady=20)

tk.Label(root, text="Username").pack()
username_entry = tk.Entry(root)
username_entry.pack(pady=5)

tk.Label(root, text="Password").pack()
password_entry = tk.Entry(root, show="*")
password_entry.pack(pady=5)

tk.Button(root, text="Login", command=login, bg="green", fg="white", width=15).pack(pady=20)

root.mainloop()

