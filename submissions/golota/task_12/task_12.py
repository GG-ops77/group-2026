def analyze_clubs(first: list[str], second: list[str], roster: list[str]) -> dict[str, set[str]]:
    klub_1 = set(first)
    klub_2 = set(second)
    vse = set(roster)

    return {
        "any": klub_1 | klub_2,
        "both": klub_1 & klub_2,
        "only_first": klub_1 - klub_2,
        "none": vse - (klub_1 | klub_2),
    }
