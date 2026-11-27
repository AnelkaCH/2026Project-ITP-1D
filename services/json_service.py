import json
from pathlib import Path

# Folder with the data files
DATA_DIR = Path(__file__).resolve().parent.parent / "data"

ACC_FILE = DATA_DIR / "account_info.json"
TICKET_FILE = DATA_DIR / "ticket_type.json"
VOUCHER_FILE = DATA_DIR / "valid_vouchers.json"


# Read and write the data files
def load_accounts():
    with open(ACC_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_accounts(accounts):
    with open(ACC_FILE, "w", encoding="utf-8") as file:
        json.dump(accounts, file, indent=4)


def load_ticket_types():
    with open(TICKET_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def load_valid_vouchers():
    with open(VOUCHER_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def find_account(email, accounts=None):
    # Find the account with this email
    if accounts is None:
        accounts = load_accounts()

    for account in accounts:
        if account["email"] == email:
            return account

    return None
