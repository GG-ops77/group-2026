def roman_list(text: str) -> list[int]:
    if not isinstance(text, str):
        raise TypeError("нужна строка")

    nums = {
        "I": 1,
        "V": 5,
        "X": 10,
        "L": 50,
        "C": 100,
        "D": 500,
        "M": 1000,
    }

    words = []
    word = ""
    for letter in text:
        if letter == "!":
            if word:
                words.append(word)
                word = ""
        else:
            if letter not in nums:
                raise ValueError("неизвестный символ")
            word += letter
    if word:
        words.append(word)

    ans = []
    for word in words:
        total = 0
        for i in range(len(word)):
            now = nums[word[i]]
            if i + 1 < len(word) and now < nums[word[i + 1]]:
                total -= now
            else:
                total += now
        ans.append(total)
    return ans
