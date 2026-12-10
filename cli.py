"""Разбор параметров командной строки (argparse)."""
import argparse

from calc import arrays, integration, series, sorting


def build_parser():
    """Создаёт и возвращает разборщик параметров."""
    parser = argparse.ArgumentParser(
        prog="mathtool",
        description="mathtool — расчёты над уравнениями и числовыми последовательностями",
        allow_abbrev=False,
    )
    commands = parser.add_subparsers(dest="command")

    # solve: коэффициенты не обязательны (без них — ввод с клавиатуры)
    solve = commands.add_parser(
        "solve", help="решение уравнения A*x^2 + B*x + C = 0", allow_abbrev=False)
    solve.add_argument("-a", type=int, help="коэффициент A (целое, по модулю не более 10000)")
    solve.add_argument("-b", type=int, help="коэффициент B")
    solve.add_argument("-c", type=int, help="коэффициент C")

    # stats: --input не обязателен (без него числа читаются из стандартного ввода)
    stats = commands.add_parser(
        "stats", help="показатели числовой последовательности", allow_abbrev=False)
    stats.add_argument("--input", help="файл с числами (без него — стандартный ввод)")

    # series: ровно один из --terms и --eps
    ser = commands.add_parser("series", help="сумма ряда", allow_abbrev=False)
    ser.add_argument("--func", required=True, choices=sorted(series.FORMULAS),
                     help="какой ряд суммировать")
    stop = ser.add_mutually_exclusive_group(required=True)
    stop.add_argument("--terms", type=int, help="остановка по количеству слагаемых (1..10000)")
    stop.add_argument("--eps", type=float, help="остановка по точности (больше 0, не грубее 0.0001)")

    # integrate: все параметры обязательны
    integ = commands.add_parser(
        "integrate", help="численное интегрирование (левые прямоугольники)", allow_abbrev=False)
    integ.add_argument("--func", required=True, choices=sorted(integration.FUNCTIONS),
                       help="какую функцию интегрировать")
    integ.add_argument("--from", dest="start", type=float, required=True,
                       help="нижний предел интегрирования")
    integ.add_argument("--to", dest="end", type=float, required=True,
                       help="верхний предел интегрирования (больше нижнего)")
    integ.add_argument("--steps", type=int, required=True,
                       help="число прямоугольников (1..100000)")
        
        # fill: создание массива случайных целых чисел
    fill = commands.add_parser(
        "fill", help="генерация массива", allow_abbrev=False)
    fill.add_argument(
        "-c", "--count", type=int, required=True,
        help="количество элементов (1..1000000)")
    fill.add_argument(
        "--min", type=int, default=arrays.MIN_VALUE,
        help="нижняя граница значений (по умолчанию -100)")
    fill.add_argument(
        "--max", type=int, default=arrays.MAX_VALUE,
        help="верхняя граница значений (по умолчанию 100)")
    fill.add_argument(
        "--seed", type=int,
        help="начальное значение генератора")
    fill.add_argument(
        "-o", "--output",
        help="выходной файл (без него — вывод на экран)")

    # sort: сортировка массива выбранным методом
    sort = commands.add_parser(
        "sort", help="сортировка массива", allow_abbrev=False)
    sort.add_argument(
        "-m", "--method", required=True, choices=sorting.METHODS,
        help="метод сортировки")
    sort.add_argument(
        "--order", choices=("asc", "desc"), default="asc",
        help="направление сортировки (по умолчанию asc)")
    sort.add_argument(
        "-i", "--input",
        help="входной файл (без него — ввод с клавиатуры)")
    sort.add_argument(
        "-o", "--output",
        help="выходной файл (без него — вывод на экран)")

    # search: поиск значения в массиве по возрастанию
    search = commands.add_parser(
        "search", help="двоичный поиск значения", allow_abbrev=False)
    search.add_argument(
        "-v", "--value", type=int, required=True,
        help="искомое целое число, модуль не больше 1000")
    search.add_argument(
        "-i", "--input",
        help="входной файл (без него — ввод с клавиатуры)")
    return parser