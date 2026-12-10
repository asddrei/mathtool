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

    # После каждого прохода крайний элемент занимает своё место справа.
    for i in range(n - 1):
        swapped = False

        for j in range(n - 1 - i):
            if out_of_order(values[j], values[j + 1], descending):
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True

        # Проход без обменов означает, что весь список уже упорядочен.
        if not swapped:
            break

def selection(values, descending=False):
    """Сортирует список выбором на месте в заданном направлении."""
    n = len(values)

    for i in range(n - 1):
        # Ищем индекс лучшего элемента в оставшейся части списка.
        best = i

        for j in range(i + 1, n):
            if out_of_order(values[best], values[j], descending):
                best = j

        # Ставим найденный элемент на очередную позицию.
        values[i], values[best] = values[best], values[i]

def insertion(values, descending=False):
    """Сортирует список вставками на месте в заданном направлении."""
    n = len(values)

    for i in range(1, n):
        # Сохраняем вставляемое значение перед сдвигами.
        current = values[i]
        j = i

        # Освобождаем место, сдвигая элементы упорядоченной части вправо.
        while j > 0 and out_of_order(values[j - 1], current, descending):
            values[j] = values[j - 1]
            j -= 1

        # Записываем сохранённое значение на найденное место.
        values[j] = current

def counting(values, descending=False):
    """Сортирует список подсчётом на месте в заданном направлении."""
    # Подсчитываем количество каждого допустимого значения.
    counts = [0] * (MAX_VALUE - MIN_VALUE + 1)

    # Смещение превращает значение MIN_VALUE в индекс 0.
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