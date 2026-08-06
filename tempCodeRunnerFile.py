import tkinter as tk
tk.Label(login_window, text="Username:", font=("Arial", 12), bg="#d9f0ff").pack()
entry_username = tk.Entry(login_window, font=("Arial", 12))
entry_username.pack()

tk.Label(login_window, text="Password:", font=("Arial", 12), bg="#d9f0ff").pack()
entry_password = tk.Entry(login_window, font=("Arial", 12), show="*")
entry_password.pack()

tk.Button(login_window, text="Login", font=("Arial", 12), bg="green", fg="white", command=check_login).pack(pady=20)

login_window.mainloop()
