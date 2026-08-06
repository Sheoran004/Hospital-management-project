import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# ---------- Database Connection ----------
def connect_db():
    try:
        conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="root123",  # Replace with your password
            database="hospital"
        )
        return conn
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", str(err))
        return None

# ---------- Login Function ----------
def check_login():
    username = entry_username.get()
    password = entry_password.get()

    if username == "" or password == "":
        messagebox.showwarning("Login Failed", "Please enter both username and password")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
        result = cursor.fetchone()
        conn.close()
        if result:
            login_window.destroy()
            open_main_app()
        else:
            messagebox.showerror("Login Failed", "Invalid username or password")
  
# ---------- Register Patient ----------
def register_patient():
    name = entry_name.get()
    age = entry_age.get()
    gender = gender_var.get()
    preservative = preservative_var.get()

    if name == "" or age == "" or gender == "" or preservative == "":
        messagebox.showwarning("Input Error", "Please fill all fields")
        return

    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        try:
            cursor.execute(
                "INSERT INTO patients (name, age, gender, preservative) VALUES (%s, %s, %s, %s)",
                (name, age, gender, preservative)
            )
            conn.commit()
            messagebox.showinfo("Success", "Patient registered successfully")
            show_patients()
        except mysql.connector.Error as err:
            messagebox.showerror("Insert Error", str(err))
        finally:
            cursor.close()
            conn.close()

# ---------- Show Patients ----------
def show_patients():
    for row in tree.get_children():
        tree.delete(row)
    conn = connect_db()
    if conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM patients")
        for row in cursor.fetchall():
            tree.insert("", "end", values=row)
        conn.close()

# ---------- Main App GUI ----------
def open_main_app():
    global entry_name, entry_age, gender_var, preservative_var, tree

    root = tk.Tk()
    root.title("Hospital Management System")
    root.geometry("800x600")
    root.configure(bg="#e6f2ff")

    tk.Label(root, text="Hospital Management System", font=("Arial", 24, "bold"), bg="#e6f2ff", fg="darkblue").pack(pady=20)

    # Form Frame
    form_frame = tk.Frame(root, bg="white", bd=2, relief=tk.GROOVE)
    form_frame.place(x=30, y=80, width=350, height=250)

    tk.Label(form_frame, text="Patient Name:", font=("Arial", 12), bg="white").place(x=10, y=20)
    entry_name = tk.Entry(form_frame, font=("Arial", 12))
    entry_name.place(x=140, y=20)

    tk.Label(form_frame, text="Age:", font=("Arial", 12), bg="white").place(x=10, y=60)
    entry_age = tk.Entry(form_frame, font=("Arial", 12))
    entry_age.place(x=140, y=60)

    tk.Label(form_frame, text="Gender:", font=("Arial", 12), bg="white").place(x=10, y=100)
    gender_var = tk.StringVar()
    gender_combo = ttk.Combobox(form_frame, textvariable=gender_var, values=["Male", "Female", "Other"], state="readonly")
    gender_combo.place(x=140, y=100)

    tk.Label(form_frame, text="Preservative:", font=("Arial", 12), bg="white").place(x=10, y=140)
    preservative_var = tk.StringVar()
    entry_preservative = tk.Entry(form_frame, textvariable=preservative_var, font=("Arial", 12))
    entry_preservative.place(x=140, y=140)

    tk.Button(form_frame, text="Register", font=("Arial", 12, "bold"), bg="blue", fg="white", command=register_patient).place(x=120, y=180)

    # Treeview
    tree_frame = tk.Frame(root, bd=2, relief=tk.RIDGE)
    tree_frame.place(x=400, y=80, width=380, height=450)

    scroll_x = tk.Scrollbar(tree_frame, orient=tk.HORIZONTAL)
    scroll_y = tk.Scrollbar(tree_frame, orient=tk.VERTICAL)
    tree = ttk.Treeview(tree_frame, columns=("id", "name", "age", "gender", "preservative"),
                        xscrollcommand=scroll_x.set, yscrollcommand=scroll_y.set)

    scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
    scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
    scroll_x.config(command=tree.xview)
    scroll_y.config(command=tree.yview)

    tree.heading("id", text="ID")
    tree.heading("name", text="Name")
    tree.heading("age", text="Age")
    tree.heading("gender", text="Gender")
    tree.heading("preservative", text="Preservative")
    tree['show'] = 'headings'
    tree.column("id", width=30)
    tree.column("name", width=100)
    tree.column("age", width=50)
    tree.column("gender", width=80)
    tree.column("preservative", width=100)
    tree.pack(fill=tk.BOTH, expand=1)

    show_patients()
    root.mainloop()

# ---------- Login Window ----------
login_window = tk.Tk()
login_window.title("Login")
login_window.geometry("400x300")
login_window.configure(bg="#d9f0ff")

tk.Label(login_window, text="Login to Hospital management System", font=("Arial", 18, "bold"), bg="#d9f0ff").pack(pady=30)

tk.Label(login_window, text="Username:", font=("Arial", 12), bg="#d9f0ff").pack()
entry_username = tk.Entry(login_window, font=("Arial", 12))
entry_username.pack()

tk.Label(login_window, text="Password:", font=("Arial", 12), bg="#d9f0ff").pack()
entry_password = tk.Entry(login_window, font=("Arial", 12), show="*")
entry_password.pack()

tk.Button(login_window, text="Login", font=("Arial", 12), bg="green", fg="white", command=check_login).pack(pady=20)

login_window.mainloop()
