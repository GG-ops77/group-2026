def student_report(students):
    if not isinstance(students, list):
        raise TypeError("нужен список")

    averages = {}
    best_name = None
    best_avg = -1.0
    with_two = []

    for item in students:
        if not isinstance(item, tuple) or len(item) != 2:
            raise ValueError("нужна пара из имени и списка оценок")

        name, grades = item
        if not isinstance(name, str) or not name.strip():
            raise ValueError("некорректное имя")
        if not isinstance(grades, list) or not grades:
            raise ValueError("нужен непустой список оценок")

        for g in grades:
            if isinstance(g, bool) or not isinstance(g, int):
                raise TypeError("оценка должна быть целым числом")
            if g < 2 or g > 5:
                raise ValueError("оценка должна быть от 2 до 5")

        avg = round(sum(grades) / len(grades), 2)
        averages[name] = avg

        if avg > best_avg:
            best_avg = avg
            best_name = name

        if 2 in grades:
            with_two.append(name)

    return {
        "averages": averages,
        "best": best_name,
        "with_two": with_two,
    }
