# Алгоритм: сортировка пузырьком (Bubble Sort), сложность: O(n^2) в среднем и худшем случаях

def sort_numbers(values):
    result = list(values)
    n = len(result)

    # Проходим по списку и меняем соседние элементы местами, если они стоят не по порядку
    for i in range(n - 1):
        for j in range(n - 1 - i):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]

    return result