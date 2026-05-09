from backend.database import db

class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email

    @staticmethod
    def register(name, email, password):
        try:
            db.execute("INSERT INTO users (name, email, password) VALUES (?,?,?)", (name, email, password))
            user = db.execute("SELECT user_id FROM users WHERE email=?", (email,)).fetchone()
            db.execute("INSERT INTO accounts (user_id, balance) VALUES (?, ?)", (user[0], 0))
            return True
        except:
            return False

    @staticmethod
    def login(email, password):
        user = db.execute("SELECT * FROM users WHERE email=? AND password=?", (email, password)).fetchone()
        if user:
            return User(user[0], user[1], user[2])
        return None


class Account:
    def __init__(self, account_id, user_id, balance):
        self.account_id = account_id
        self.user_id = user_id
        self.balance = balance

    @staticmethod
    def get_account(user_id):
        row = db.execute("SELECT * FROM accounts WHERE user_id=?", (user_id,)).fetchone()
        return Account(row[0], row[1], row[2])

    def deposit(self, amount):
        self.balance += amount
        db.execute("UPDATE accounts SET balance=? WHERE account_id=?", (self.balance, self.account_id))
        db.execute("INSERT INTO transactions (account_id, type, amount) VALUES (?,?,?)",
                   (self.account_id, 'DEPOSIT', amount))

    def withdraw(self, amount):
        if amount > self.balance:
            return False
        self.balance -= amount
        db.execute("UPDATE accounts SET balance=? WHERE account_id=?", (self.balance, self.account_id))
        db.execute("INSERT INTO transactions (account_id, type, amount) VALUES (?,?,?)",
                   (self.account_id, 'WITHDRAW', amount))
        return True

    def get_history(self):
        return db.execute("SELECT type, amount, timestamp FROM transactions WHERE account_id=?",
                          (self.account_id,)).fetchall()
