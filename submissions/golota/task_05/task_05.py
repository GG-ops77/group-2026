def check_password(password: str) -> list[str]:
    if not isinstance(password, str):
        raise TypeError("нужна строка")

    ans = []
    if len(password) < 8:
        ans.append("too_short")
    if not any(ch.isdigit() for ch in password):
        ans.append("no_digit")
    if not any(ch.isupper() for ch in password):
        ans.append("no_upper")
    if not any(ch.islower() for ch in password):
        ans.append("no_lower")
    return ans
