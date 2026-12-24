def withdraw(balance: int | float, amount: int | float) -> int | float:
    if isinstance(balance, bool) or not isinstance(balance, (int, float)):
        raise TypeError("нужно число")
    if isinstance(amount, bool) or not isinstance(amount, (int, float)):
        raise TypeError("нужно число")
    if amount <= 0:
        raise ValueError("Сумма должна быть положительной")
    if amount > balance:
        raise ValueError("Недостаточно средств")

    return balance - amount
