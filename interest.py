"""محاسبات مربوط به سود و بهره."""


def simple_interest(principal, rate, years):
    """سود ساده را حساب می‌کند.

    principal: اصل مبلغ
    rate: نرخ سالانه به درصد (مثلا 18 یعنی ۱۸٪)
    years: تعداد سال
    """
    return principal * (rate / 100) * years


def total_after_simple_interest(principal, rate, years):
    """مبلغ نهایی بعد از افزودن سود ساده."""
    return principal + simple_interest(principal, rate, years)
