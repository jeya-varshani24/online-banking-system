import ttkbootstrap as ttk
from ttkbootstrap.constants import *
from tkinter import messagebox
from backend.models import Account

class DashboardWindow:
    def __init__(self, root, user):
        self.root = root
        self.user = user
        self.root.title("Banking Dashboard")
        self.root.geometry("650x450")

        style = ttk.Style(theme="darkly")  # themes: darkly, cyborg, flatly, journal, superhero, vapor, etc.

        self.account = Account.get_account(self.user.user_id)

        # HEADER LABEL
        header = ttk.Label(self.root, text=f"Welcome {self.user.name}", font=("Segoe UI", 20, "bold"))
        header.pack(pady=15)

        # BALANCE CARD
        balance_frame = ttk.Frame(self.root, padding=20, bootstyle="info")
        balance_frame.pack(fill=X, padx=25, pady=10)
        self.balance_label = ttk.Label(balance_frame, text=f"Balance: ₹{self.account.balance}", font=("Segoe UI", 16, "bold"))
        self.balance_label.pack()

        # BUTTON GROUP
        btn_frame = ttk.Frame(self.root)
        btn_frame.pack(pady=25)

        ttk.Button(btn_frame, text="Deposit", bootstyle="success-outline", width=18, command=self.deposit_window).grid(row=0, column=0, padx=15, pady=10)
        ttk.Button(btn_frame, text="Withdraw", bootstyle="warning-outline", width=18, command=self.withdraw_window).grid(row=0, column=1, padx=15, pady=10)
        ttk.Button(btn_frame, text="Transactions", bootstyle="primary-outline", width=18, command=self.show_history).grid(row=1, column=0, padx=15, pady=10)
        ttk.Button(btn_frame, text="Logout", bootstyle="danger-outline", width=18, command=self.logout).grid(row=1, column=1, padx=15, pady=10)

        # FOOTER
        footer = ttk.Label(self.root, text="Online Banking System © 2026", font=("Segoe UI", 9), foreground="gray")
        footer.pack(side="bottom", pady=10)

    def deposit_window(self):
        win = ttk.Toplevel(self.root)
        win.title("Deposit Money")
        win.geometry("300x200")
        ttk.Label(win, text="Enter Amount:", font=("Segoe UI", 12)).pack(pady=10)
        amount = ttk.Entry(win)
        amount.pack(pady=10)
        ttk.Button(win, text="Deposit", bootstyle="success", command=lambda:self.deposit(amount.get(), win)).pack(pady=10)

    def deposit(self, amt, win):
        try:
            self.account.deposit(float(amt))
            self.balance_label.config(text=f"Balance: ₹{self.account.balance}")
            win.destroy()
        except:
            messagebox.showerror("Error", "Invalid Amount")

    def withdraw_window(self):
        win = ttk.Toplevel(self.root)
        win.title("Withdraw Money")
        win.geometry("300x200")
        ttk.Label(win, text="Enter Amount:", font=("Segoe UI", 12)).pack(pady=10)
        amount = ttk.Entry(win)
        amount.pack(pady=10)
        ttk.Button(win, text="Withdraw", bootstyle="warning", command=lambda:self.withdraw(amount.get(), win)).pack(pady=10)

    def withdraw(self, amt, win):
        try:
            if not self.account.withdraw(float(amt)):
                messagebox.showerror("Error", "Insufficient Funds")
            else:
                self.balance_label.config(text=f"Balance: ₹{self.account.balance}")
            win.destroy()
        except:
            messagebox.showerror("Error", "Invalid Amount")

    def show_history(self):
        win = ttk.Toplevel(self.root)
        win.title("Transaction History")
        win.geometry("450x350")
        rows = self.account.get_history()
        if len(rows) == 0:
            ttk.Label(win, text="No Transactions Yet", font=("Segoe UI", 12)).pack(pady=10)
        else:
            for row in rows:
                ttk.Label(win, text=f"{row[0]} ₹{row[1]} — {row[2]}", font=("Segoe UI", 10)).pack(anchor="w", padx=10, pady=3)

    def logout(self):
        from ui.login import LoginWindow
        self.root.destroy()
        login = ttk.Window(themename="darkly")
        LoginWindow(login)
        login.mainloop()
