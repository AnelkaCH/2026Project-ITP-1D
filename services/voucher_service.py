from services.json_service import find_account, load_valid_vouchers
from datetime import date


def find_voucher(code):
    # Find the voucher with this code
    code = code.strip().lower()

    for voucher in load_valid_vouchers():
        if voucher["voucher_name"].strip().lower() == code:
            return voucher

    return None


def check_voucher(voucher, ticket, email, visit_date):
    # Get the ticket types this voucher works on
    allowed_ids = []
    for allowed_type in voucher.get("valid_type_for_voucher", []):
        allowed_ids.append(str(allowed_type.get("ticket_type_id")))

    if str(ticket["id"]) not in allowed_ids:
        return "This voucher is not applicable to the selected ticket type."

    if not is_voucher_date_valid(voucher, visit_date):
        return f"This voucher is only valid from {voucher['valid_from']} to {voucher['valid_until']}."

    if is_voucher_used(email, voucher["voucher_id"]):
        return "This voucher has already been used by your account."

    return None


def apply_voucher(voucher_input, ticket, email, visit_date):
    # Check the code and return the voucher
    if not voucher_input or not voucher_input.strip():
        return False, None, "Please input a voucher code."

    voucher = find_voucher(voucher_input)
    if voucher is None:
        return False, None, "Invalid voucher code."

    error = check_voucher(voucher, ticket, email, visit_date)
    if error:
        return False, None, error

    return True, voucher, None


def is_voucher_date_valid(voucher, visit_date):
    # Check the visit date is in range
    try:
        valid_from = date.fromisoformat(voucher["valid_from"])
        valid_until = date.fromisoformat(voucher["valid_until"])
    except (KeyError, ValueError):
        return False

    return valid_from <= visit_date <= valid_until


def is_voucher_used(email, voucher_id):
    account = find_account(email)

    # Unknown account counts as used
    if account is None:
        return True

    # Check the user's used vouchers
    for used_id in account.get("used_voucher", []):
        if str(used_id) == str(voucher_id):
            return True

    return False


def calculate_discount(voucher, total_price):
    # Apply the discount
    if voucher is None:
        return round(total_price, 2)

    discount = voucher["amount_discounted"]

    if voucher.get("is_percentage", False):
        total_price = total_price * (1 - discount)
    else:
        total_price = max(0, total_price - discount)

    return round(total_price, 2)


def format_discount(voucher):
    # Discount text for the page
    amount = voucher["amount_discounted"]
    if voucher.get("is_percentage", False):
        return f"{amount:.0%} off"
    return f"${amount:.2f} off"