import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from backend.models import User
from ui.dashboard import DashboardWindow

class LoginWindow:
    def __init__(self, root):
        self.root = root
        self.root.title("Bank Login")
        self.root.geometry("400x300")
        style = ttk.Style(theme="darkly")

        ttk.Label(root, text="Email", font=("Segoe UI", 12)).pack(pady=5)
        self.email = ttk.Entry(root, width=30)
        self.email.pack(pady=5)

        ttk.Label(root, text="Password", font=("Segoe UI", 12)).pack(pady=5)
        self.password = ttk.Entry(root, show="*", width=30)
        self.password.pack(pady=5)

        ttk.Button(root, text="Login", bootstyle="success", width=20, command=self.login_user).pack(pady=10)
        ttk.Button(root, text="Register", bootstyle="info-outline", width=20, command=self.open_register).pack()

    def login_user(self):
        user = User.login(self.email.get().strip(), self.password.get().strip())
        if user:
            messagebox.showinfo("Success", "Login Successful")
            self.root.destroy()
            dash = ttk.Window(themename="darkly")
            DashboardWindow(dash, user)
            dash.mainloop()
        else:
            messagebox.showerror("Error", "Invalid Credentials")

    def open_register(self):
        from ui.register import RegisterWindow
        self.root.destroy()
        reg = ttk.Window(themename="darkly")
        RegisterWindow(reg)
        reg.mainloop()
