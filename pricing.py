"""محاسبات قیمت، تخفیف و مالیات."""


def apply_discount(price, discount_percent):
    """قیمت بعد از اعمال تخفیف را برمی‌گرداند.

    discount_percent: درصد تخفیف (مثلا 20 یعنی ۲۰٪)
    """
    # باگ عمدی: discount_percent باید تقسیم بر ۱۰۰ شود
    return price - (price * discount_percent)


def apply_tax(amount, tax_rate):
    """مالیات را به مبلغ اضافه می‌کند.

    tax_rate: نرخ مالیات به درصد (مثلا 9 یعنی ۹٪)
    """
    return amount + (amount * tax_rate / 100)


def final_price(price, discount_percent, tax_rate):
    """قیمت نهایی: اول تخفیف، بعد مالیات."""
    discounted = apply_discount(price, discount_percent)
    return apply_tax(discounted, tax_rate)
