import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from backend.models import User

class RegisterWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Register")
        self.root.geometry("400x300")
        ttk.Style(theme="darkly")

        ttk.Label(root, text="Name", font=("Segoe UI", 12)).pack(pady=5)
        self.name = ttk.Entry(root, width=30)
        self.name.pack(pady=5)

        ttk.Label(root, text="Email", font=("Segoe UI", 12)).pack(pady=5)
        self.email = ttk.Entry(root, width=30)
        self.email.pack(pady=5)

        ttk.Label(root, text="Password", font=("Segoe UI", 12)).pack(pady=5)
        self.password = ttk.Entry(root, show="*", width=30)
        self.password.pack(pady=5)

        ttk.Button(root, text="Register", bootstyle="info", width=20, command=self.register_user).pack(pady=10)

    def register_user(self):
        from ui.login import LoginWindow
        if User.register(self.name.get(), self.email.get(), self.password.get()):
            messagebox.showinfo("Success", "Registration Successful! Please login.")
            self.root.destroy()
            login = ttk.Window(themename="darkly")
            LoginWindow(login)
            login.mainloop()
        else:
            messagebox.showerror("Error", "Email already exists!")
