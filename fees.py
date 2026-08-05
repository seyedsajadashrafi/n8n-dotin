"""محاسبات کارمزد تراکنش."""


def transaction_fee(amount):
    """کارمزد ۰.۵ درصدی هر تراکنش را حساب می‌کند."""
    # باگ عمدی: ۰.۵ درصد باید 0.005 باشد، نه 0.5
    # این یعنی به‌جای نیم درصد، پنجاه درصد کارمزد می‌گیرد!
    return amount * 0.5


def total_with_fee(amount):
    """مبلغ نهایی همراه با کارمزد."""
    return amount + transaction_fee(amount)


def split_fee(total_amount, num_people):
    """کارمزد را بین چند نفر تقسیم می‌کند."""
    # باگ دوم عمدی: اگر num_people صفر باشد، تقسیم بر صفر خطا می‌دهد
    fee = transaction_fee(total_amount)
    return fee / num_people