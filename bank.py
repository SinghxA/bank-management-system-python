import json
import random
import string
from pathlib import Path


class Bank:
    DATABASE = Path("data.json")

    def __init__(self):
        self.data = self.load_data()

   
    def load_data(self):
        if not self.DATABASE.exists():
            return []

        try:
            with open(self.DATABASE, "r") as file:
                data = json.load(file)

                if isinstance(data, list):
                    return data

                return []

        except (json.JSONDecodeError, OSError):
            return []

    # -----------------------------
    # Save data to JSON
    # -----------------------------
    def save_data(self):
        with open(self.DATABASE, "w") as file:
            json.dump(self.data, file, indent=4)

    
    def generate_account_number(self):

        while True:
            letters = random.choices(string.ascii_uppercase, k=3)
            numbers = random.choices(string.digits, k=3)
            special = random.choice("!@#$%^&*")

            account_number = "".join(
                letters + numbers + [special]
            )

            if not self.find_by_account(account_number):
                return account_number

    # -----------------------------
    # Find account
    # -----------------------------
    def find_by_account(self, account_number):
        for account in self.data:
            if account["account_number"] == account_number:
                return account

        return None

    # -----------------------------
    # Authenticate user
    # -----------------------------
    def authenticate(self, account_number, pin):

        account = self.find_by_account(account_number)

        if account and account["pin"] == pin:
            return account

        return None

    # -----------------------------
    # Create account
    # -----------------------------
    def create_account(self, name, age, email, pin):

        if age < 18:
            return False, "You must be at least 18 years old."

        if len(str(pin)) != 4:
            return False, "PIN must contain exactly 4 digits."

        if not str(pin).isdigit():
            return False, "PIN must contain only digits."

        account_number = self.generate_account_number()

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": int(pin),
            "account_number": account_number,
            "balance": 0
        }

        self.data.append(account)
        self.save_data()

        return True, account

    
    def deposit_money(self, account_number, pin, amount):

        account = self.authenticate(account_number, pin)

        if not account:
            return False, "Invalid account number or PIN."

        if amount <= 0:
            return False, "Deposit amount must be greater than 0."

        if amount > 10000:
            return False, "Maximum deposit allowed is ₹10,000."

        account["balance"] += amount

        self.save_data()

        return True, account["balance"]

   
    def withdraw_money(self, account_number, pin, amount):

        account = self.authenticate(account_number, pin)

        if not account:
            return False, "Invalid account number or PIN."

        if amount <= 0:
            return False, "Withdrawal amount must be greater than 0."

        if amount > account["balance"]:
            return False, "Insufficient balance."

        account["balance"] -= amount

        self.save_data()

        return True, account["balance"]

   
    def get_details(self, account_number, pin):

        account = self.authenticate(account_number, pin)

        if not account:
            return None

        return account

   
    def update_account(
        self,
        account_number,
        pin,
        name,
        email,
        new_pin
    ):

        account = self.authenticate(account_number, pin)

        if not account:
            return False, "Invalid account number or PIN."

        if name:
            account["name"] = name

        if email:
            account["email"] = email

        if new_pin:

            if not new_pin.isdigit() or len(new_pin) != 4:
                return False, "New PIN must contain exactly 4 digits."

            account["pin"] = int(new_pin)

        self.save_data()

        return True, account

   
    def delete_account(self, account_number, pin):

        account = self.authenticate(account_number, pin)

        if not account:
            return False, "Invalid account number or PIN."

        self.data.remove(account)
        self.save_data()

        return True, "Account deleted successfully."