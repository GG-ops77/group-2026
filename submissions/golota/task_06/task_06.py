def fizzbuzz(n: int) -> list[str]:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("нужно целое число")
    if n < 0:
        raise ValueError("число не должно быть отрицательным")

    ans = []
    for num in range(1, n + 1):
        if num % 15 == 0:
            ans.append("FizzBuzz")
        elif num % 3 == 0:
            ans.append("Fizz")
        elif num % 5 == 0:
            ans.append("Buzz")
        else:
            ans.append(str(num))
    return ans
