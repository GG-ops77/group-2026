def bin_to_dec(bin_str: str) -> int:
    if not isinstance(bin_str, str):
        raise TypeError("нужна строка")
    if not bin_str:
        raise ValueError("пустая строка")

    value = 0
    for ch in bin_str:
        if ch == "0":
            bit = 0
        elif ch == "1":
            bit = 1
        else:
            raise ValueError("неверный символ")
        value = value * 2 + bit
    return value
