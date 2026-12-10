"""Операции над массивами целых чисел."""

import random

MIN_VALUE = -100
MAX_VALUE = 100
MAX_COUNT = 1_000_000
MAX_SEARCH = 1000

def check_count(count):
    """Проверяет допустимое количество элементов."""
    if not 1 <= count <= MAX_COUNT:
        raise ValueError(
            f"количество элементов вне диапазона 1..{MAX_COUNT}"
        )


def check_values(values):
    """Проверяет количество элементов и диапазон значений массива."""
    check_count(len(values))

    for value in values:
        if not MIN_VALUE <= value <= MAX_VALUE:
            raise ValueError(
                f"значение {value} вне диапазона "
                f"{MIN_VALUE}..{MAX_VALUE}"
            )

def check_fill_params(count, low, high):
    """Проверяет количество элементов и границы генерации."""
    check_count(count)

    if not MIN_VALUE <= low <= MAX_VALUE:
        raise ValueError(
            f"нижняя граница вне диапазона {MIN_VALUE}..{MAX_VALUE}"
        )

    if not MIN_VALUE <= high <= MAX_VALUE:
        raise ValueError(
            f"верхняя граница вне диапазона {MIN_VALUE}..{MAX_VALUE}"
        )

    if low > high:
        raise ValueError("нижняя граница больше верхней")

def fill(count, low=MIN_VALUE, high=MAX_VALUE, seed=None):
    """Возвращает список случайных целых чисел в заданных границах."""
    # Начальное состояние задаём один раз перед генерацией всего списка.
    random.seed(seed)
    values = []

    for _ in range(count):
        values.append(random.randint(low, high))

    return values

def check_search_value(value):
    """Проверяет допустимый диапазон искомого значения."""
    if abs(value) > MAX_SEARCH:
        raise ValueError(
            f"модуль искомого значения больше {MAX_SEARCH}"
        )

def check_ascending(values):
    """Проверяет, что массив упорядочен по возрастанию."""
    # Равные соседи допустимы; порядок нарушает только строгое убывание.
    for i in range(len(values) - 1):
        if values[i] > values[i + 1]:
            raise ValueError(
                "массив не упорядочен по возрастанию"
            )

def binary_search(values, target):
    """Возвращает индекс найденного значения или None."""
    # Обе границы области поиска включены.
    left = 0
    right = len(values) - 1

    while left <= right:
        middle = (left + right) // 2

        if values[middle] == target:
            return middle

        # Исключаем проверенную середину и неподходящую половину.
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle - 1

    return None