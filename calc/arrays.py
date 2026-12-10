"""Операции над массивами целых чисел."""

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