def make_counter(start: int = 0, step: int = 1):
    if isinstance(start, bool) or not isinstance(start, int):
        raise TypeError("нужно целое число")
    if isinstance(step, bool) or not isinstance(step, int):
        raise TypeError("нужно целое число")

    now = start

    def counter() -> int:
        nonlocal now
        now += step
        return now

    return counter
