def read_number(text: object) -> int | None:
    try:
        if isinstance(text, bool):
            raise TypeError("bool не подходит")
        num = int(text)
    except (TypeError, ValueError):
        print("ошибка")
        return None
    else:
        print("успех")
        return num
    finally:
        print("готово")
