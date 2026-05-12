import json
import random
import string
from pathlib import Path


class Bank:
    database = "data.json"

    # Load Data
    @classmethod
    def load_data(cls):
        if Path(cls.database).exists():
            with open(cls.database, "r") as file:
                return json.load(file)
        return []

    # Save Data
    @classmethod
    def save_data(cls, data):
        with open(cls.database, "w") as file:
            json.dump(data, file, indent=4)

    # Generate Account Number
    @staticmethod
    def generate_account_number():
        letters = ''.join(random.choices(string.ascii_uppercase, k=3))
        digits = ''.join(random.choices(string.digits, k=4))
        special = random.choice("@#$")

        return f"{letters}{digits}{special}"

    # Create Account
    @classmethod
    def create_account(cls, name, age, email, pin):

        data = cls.load_data()

        if age < 18:
            return {"status": False, "message": "Age must be 18+"}

        if len(str(pin)) != 4:
            return {"status": False, "message": "PIN must be 4 digits"}

        account = {
            "name": name,
            "age": age,
            "email": email,
            "pin": str(pin),
            "accountNo": cls.generate_account_number(),
            "balance": 0
        }

        data.append(account)

        cls.save_data(data)

        return {
            "status": True,
            "message": "Account Created Successfully",
            "data": account
        }

    # Find User
    @classmethod
    def find_user(cls, account_no, pin):

        data = cls.load_data()

        for user in data:
            if user["accountNo"] == account_no and user["pin"] == str(pin):
                return user

        return None

    # Deposit
    @classmethod
    def deposit(cls, account_no, pin, amount):

        data = cls.load_data()

        for user in data:

            if user["accountNo"] == account_no and user["pin"] == str(pin):

                if amount <= 0:
                    return "Amount should be greater than 0"

                user["balance"] += amount

                cls.save_data(data)

                return "Money Deposited Successfully"

        return "Invalid Account Details"

    # Withdraw
    @classmethod
    def withdraw(cls, account_no, pin, amount):

        data = cls.load_data()

        for user in data:

            if user["accountNo"] == account_no and user["pin"] == str(pin):

                if amount > user["balance"]:
                    return "Insufficient Balance"

                user["balance"] -= amount

                cls.save_data(data)

                return "Money Withdrawn Successfully"

        return "Invalid Account Details"

    # Update User
    @classmethod
    def update_user(cls, account_no, pin, name, email):

        data = cls.load_data()

        for user in data:

            if user["accountNo"] == account_no and user["pin"] == str(pin):

                if name:
                    user["name"] = name

                if email:
                    user["email"] = email

                cls.save_data(data)

                return "Details Updated Successfully"

        return "Invalid Account Details"

    # Delete Account
    @classmethod
    def delete_account(cls, account_no, pin):

        data = cls.load_data()

        for user in data:

            if user["accountNo"] == account_no and user["pin"] == str(pin):

                data.remove(user)

                cls.save_data(data)

                return "Account Deleted Successfully"

        return "Invalid Account Details" 

