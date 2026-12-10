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

METHODS = {
    "bubble": bubble,
}