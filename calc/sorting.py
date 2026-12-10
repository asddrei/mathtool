"""Алгоритмы сортировки массивов."""

from calc.arrays import MAX_VALUE, MIN_VALUE


def out_of_order(left, right, descending):
    """Проверяет, нарушают ли два значения заданный порядок."""
    if descending:
        return left < right

    return left > right

def bubble(values, descending=False):
    """Сортирует список пузырьком на месте в заданном направлении."""
    n = len(values)

    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        if not swapped:
            break

def selection(values, descending=False):
    """Сортирует список выбором на месте в заданном направлении."""
    n = len(values)

    for i in range(n - 1):
        best = i

        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j

        values[i], values[best] = values[best], values[i]

def insertion(values, descending=False):
    """Сортирует список вставками на месте в заданном направлении."""
    n = len(values)

    for i in range(1, n):
        current = values[i]
        j = i

        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1

        values[j] = current

def counting(values, descending=False):
    """Сортирует список подсчётом на месте в заданном направлении."""
    # Подсчитываем количество каждого допустимого значения.
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)

    for value in values:
        counts[value - MIN_VALUE] += 1

    # Выбираем порядок обхода счётчиков.
    indices = range(len(counts))

    if descending:
        indices = reversed(indices)

    # Восстанавливаем массив по количеству повторений значений.
    position = 0

    for index in indices:
        for _ in range(counts[index]):
            values[position] = index + MIN_VALUE
            position += 1

METHODS = {
    "bubble": bubble,
    "selection": selection,
    "insertion": insertion,
    "counting": counting,
}