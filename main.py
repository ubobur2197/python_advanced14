class CustomException(Exception):
    def __init__(self, message, error_code):
        self.message = message
        self.error_code = error_code
        super().__init__(message)

class BankAccount:
    def __init__(self, account_number, balance):
        self.account_number = account_number
        self.balance = balance

    def withdraw(self, amount):
        if amount > self.balance:
            raise CustomException("Insufficient funds", 1001)
        self.balance -= amount
        return self.balance

    def deposit(self, amount):
        if amount < 0:
            raise CustomException("Invalid deposit amount", 1002)
        self.balance += amount
        return self.balance

class ATM:
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number, initial_balance):
        self.accounts[account_number] = BankAccount(account_number, initial_balance)

    def get_account(self, account_number):
        return self.accounts.get(account_number)

    def process_transaction(self, account_number, transaction_type, amount):
        account = self.get_account(account_number)
        if account is None:
            raise CustomException("Account not found", 1003)
        if transaction_type == "withdraw":
            try:
                return account.withdraw(amount)
            except CustomException as e:
                raise CustomException(e.message, e.error_code)
        elif transaction_type == "deposit":
            try:
                return account.deposit(amount)
            except CustomException as e:
                raise CustomException(e.message, e.error_code)
        else:
            raise CustomException("Invalid transaction type", 1004)

atm = ATM()
atm.create_account("123456789", 1000)
try:
    print(atm.process_transaction("123456789", "withdraw", 500))
except CustomException as e:
    print(f"Error {e.error_code}: {e.message}")
try:
    print(atm.process_transaction("123456789", "deposit", -100))
except CustomException as e:
    print(f"Error {e.error_code}: {e.message}")
try:
    print(atm.process_transaction("1234567890", "withdraw", 500))
except CustomException as e:
    print(f"Error {e.error_code}: {e.message})
try:
    print(atm.process_transaction("123456789", "unknown", 500))
except CustomException as e:
    print(f"Error {e.error_code}: {e.message})
atm.create_account("987654321", 500)
try:
    print(atm.process_transaction("987654321", "withdraw", 1000))
except CustomException as e:
    print(f"Error {e.error_code}: {e.message})