import hashlib
import os

from services.json_service import load_accounts, save_accounts


def hash_password(password, salt):
    # Hash the password with the salt
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt, 100000)


def register_account(email, password):
    # Create a new account
    accounts = load_accounts()

    # Emails are not case sensitive
    for account in accounts:
        if account["email"].lower() == email.lower():
            return False, "This email is already registered."

    # Make a random salt and hash the password
    salt = os.urandom(32)
    hashed_password = hash_password(password, salt)

    accounts.append({
        "email": email,
        "password": hashed_password.hex(),
        "salt": salt.hex(),
        "tickets": [],
        "used_voucher": []
    })

    # Save the accounts
    save_accounts(accounts)

    return True, "Account created successfully! Please login now."


def login_account(email, password):
    # Check the email and password
    accounts = load_accounts()

    for account in accounts:
        if account["email"].lower() == email.lower():
            salt = bytes.fromhex(account["salt"])
            hashed_password = hash_password(password, salt)

            if hashed_password == bytes.fromhex(account["password"]):
                # Return the saved email
                return True, "Login successful!", account["email"]

            return False, "Invalid email or password.", None

    return False, "Invalid email or password.", None
