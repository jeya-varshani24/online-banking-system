from backend.models import User, Account

class AuthService:
    @staticmethod
    def register_user(name, email, password):
        return User.register(name, email, password)

    @staticmethod
    def login_user(email, password):
        return User.login(email, password)


class AccountService:
    @staticmethod
    def get_account(user_id):
        return Account.get_account(user_id)

    @staticmethod
    def deposit(account, amount):
        if amount <= 0:
            return False, "Amount must be positive"
        account.deposit(amount)
        return True, "Deposit Successful"

    @staticmethod
    def withdraw(account, amount):
        if amount <= 0:
            return False, "Amount must be positive"
        if not account.withdraw(amount):
            return False, "Insufficient Funds"
        return True, "Withdrawal Successful"

    @staticmethod
    def get_history(account):
        return account.get_history()
