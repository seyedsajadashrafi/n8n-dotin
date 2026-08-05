"""توابع اعتبارسنجی ساده."""


def is_valid_amount(amount):
    """مبلغ باید عددی مثبت باشد."""
    return isinstance(amount, (int, float)) and amount > 0


def is_valid_card_length(card_number):
    """شماره کارت باید دقیقا ۱۶ رقم باشد."""
    digits = str(card_number).replace(" ", "")
    return len(digits) == 16 and digits.isdigit()
