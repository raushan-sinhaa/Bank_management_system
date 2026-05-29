import json
import random
import string
from pathlib import Path


class Bank:
    database = "data.json"

    def __init__(self):
        self.data = self.load_data()

    # Load existing data
    def load_data(self):
        if Path(self.database).exists():

            # Check if file is empty
            if Path(self.database).stat().st_size == 0:
                return []

            try:
                with open(self.database, "r") as fs:
                    return json.load(fs)

            except json.JSONDecodeError:
                return []

        return []

    # Save data
    def save_data(self):
        with open(self.database, "w") as fs:
            json.dump(self.data, fs, indent=4)

    # Generate account number
    def generate_account_number(self):
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

    # Create account
    def create_account(self, name, age, email, pin):
        if age < 18:
            return False, "Age must be 18+"

        if len(str(pin)) != 4:
            return False, "PIN must be 4 digits"

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": str(pin),
            "account_no": self.generate_account_number(),
            "balance": 0
        }

        self.data.append(account)
        self.save_data()

        return True, account

    # Find user
    def find_user(self, account_no, pin):
        for user in self.data:
            if user["account_no"] == account_no and user["pin"] == str(pin):
                return user
        return None

    # Deposit
    def deposit(self, account_no, pin, amount):
        user = self.find_user(account_no, pin)

        if not user:
            return False, "Invalid account details"

        if amount <= 0:
            return False, "Amount must be greater than 0"

        user["balance"] += amount
        self.save_data()

        return True, f"₹{amount} deposited successfully"

    # Withdraw
    def withdraw(self, account_no, pin, amount):
        user = self.find_user(account_no, pin)

        if not user:
            return False, "Invalid account details"

        if amount > user["balance"]:
            return False, "Insufficient balance"

        user["balance"] -= amount
        self.save_data()

        return True, f"₹{amount} withdrawn successfully"

    # Get details
    def get_details(self, account_no, pin):
        user = self.find_user(account_no, pin)

        if not user:
            return False, "Invalid account details"

        return True, user

    # Update details
    def update_details(self, account_no, pin, name, email, new_pin):
        user = self.find_user(account_no, pin)

        if not user:
            return False, "Invalid account details"

        if name:
            user["name"] = name

        if email:
            user["email"] = email

        if new_pin:
            if len(str(new_pin)) != 4:
                return False, "PIN must be 4 digits"

            user["pin"] = str(new_pin)

        self.save_data()

        return True, "Details updated successfully"

    # Delete account
    def delete_account(self, account_no, pin):
        user = self.find_user(account_no, pin)

        if not user:
            return False, "Invalid account details"

        self.data.remove(user)
        self.save_data()

        return True, "Account deleted successfully"
