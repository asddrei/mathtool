"""Точка входа mathtool: выбор команды, ввод-вывод, коды возврата."""
import sys
import time

import cli
from calc import arrays, equation, integration, series, sorting, stats


# ---------- вспомогательные функции ----------
def fmt(value):
    """Число с тремя знаками после запятой; без «-0.000»."""
    text = f"{value:.3f}"
    return "0.000" if text == "-0.000" else text


def measure(name, operation, parameters):
    """Измеряет время операции и возвращает её результат."""
    start = time.perf_counter()
    result = operation(*parameters)
    elapsed = time.perf_counter() - start

    print(
        f"Время операции {name}: {elapsed:.6f} с",
        file=sys.stderr,
    )

    return result


def read_array(path=None):
    """Читает массив из файла или с клавиатуры и проверяет данные."""
    if path is not None:
        with open(path, encoding="utf-8-sig") as handle:
            text = handle.read()
    else:
        print(
            "Введите целые числа. Для завершения — пустая строка:",
            file=sys.stderr,
        )
        lines = []

        # Пустая строка, строка из пробелов или EOF завершают ввод массива.
        while True:
            try:
                line = input()
            except EOFError:
                break

            if not line.strip():
                break

            lines.append(line)

        text = " ".join(lines)

    values = []

    # После замены запятых одинаково разбираем все допустимые разделители.
    for word in text.replace(",", " ").split():
        try:
            values.append(int(word))
        except ValueError:
            raise ValueError(
                f"{word} не является целым числом"
            ) from None

    arrays.check_values(values)
    return values

def write_array(path, values):
    """Записывает массив одной строкой в файл UTF-8."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(" ".join(str(value) for value in values) + "\n")

def output_array(values, path=None):
    """Выводит массив на экран или записывает его в файл."""
    if path is None:
        print(" ".join(str(value) for value in values))
    else:
        write_array(path, values)
        print(f"Записано элементов: {len(values)} в файл {path}")

# ---------- команда solve ----------
def read_coefficient(name):
    """Запрашивает с клавиатуры целый коэффициент."""
    try:
        return int(input(f"Введите {name}: "))
    except ValueError:
        raise ValueError("коэффициент не является целым числом") from None


def handle_solve(args):
    """Команда solve: возвращает код завершения."""
    given = [args.a is not None, args.b is not None, args.c is not None]
    if any(given) and not all(given):
        raise ValueError("укажите все три коэффициента либо ни одного")
    if not any(given):  # режим ввода с клавиатуры
        args.a = read_coefficient("A")
        args.b = read_coefficient("B")
        args.c = read_coefficient("C")

    equation.check_coefficients({"A": args.a, "B": args.b, "C": args.c})
    kind, d, roots = equation.solve(args.a, args.b, args.c)

    print(f"Уравнение {kind}")
    if d is not None:
        print(f"Дискриминант: {d}")
    if len(roots) == 2:
        print(f"x1 = {fmt(roots[0])}")
        print(f"x2 = {fmt(roots[1])}")
    elif len(roots) == 1:
        print(f"x = {fmt(roots[0])}")
    else:
        print("Действительных корней нет")
    return 0


# ---------- команда stats ----------
def read_numbers(source):
    """Читает числа из источника (файл или стандартный ввод)."""
    values = []
    for line in source:
        for word in line.split():
            try:
                values.append(float(word))
            except ValueError:
                raise ValueError(f"{word} не является числом") from None
    return values


def handle_stats(args):
    """Команда stats: возвращает код завершения."""
    if args.input is not None:
        with open(args.input, encoding="utf-8-sig") as handle:
            values = read_numbers(handle)
    else:
        values = read_numbers(sys.stdin)
    stats.check_values(values)

    for label, function, form in stats.REPORT:
        value = function(values)
        if value is None:
            print(f"{label}: НЕ СУЩЕСТВУЕТ")
        else:
            print(f"{label}: {value:{form}}")
    return 0


# ---------- команда series ----------
def handle_series(args):
    """Команда series: возвращает код завершения."""
    term, formula = series.FORMULAS[args.func]
    if args.terms is not None:
        series.check_terms(args.terms)
        count = args.terms
        result = series.sum_by_terms(term, count)
    else:
        series.check_eps(args.eps)
        result, count = series.sum_by_eps(term, args.eps)

    print(formula)
    print(f"Слагаемых: {count}")
    print(f"Сумма ряда: {result:.{series.DIGITS}f}")
    return 0


# ---------- команда integrate ----------
def handle_integrate(args):
    """Команда integrate: возвращает код завершения."""
    integration.check_params(args.func, args.start, args.end, args.steps)
    function, formula, _, _, _ = integration.FUNCTIONS[args.func]
    result = integration.integrate(function, args.start, args.end, args.steps)

    print(formula)
    print(f"Значение интеграла: {result:.{series.DIGITS}f}")
    return 0

# ---------- команды обработки массивов ----------
def handle_fill(args):
    """Создаёт массив и выводит его на экран или записывает в файл."""
    arrays.check_fill_params(args.count, args.min, args.max)

    values = arrays.fill(
        args.count, args.min, args.max, args.seed
    )

    output_array(values, args.output)
    return 0


def handle_sort(args):
    """Читает массив, сортирует его и выводит результат."""
    values = read_array(args.input)

    method = sorting.METHODS[args.method]
    descending = args.order == "desc"

    measure(
        f"sort ({args.method})",
        method,
        [values, descending],
    )

    output_array(values, args.output)
    print("Массив отсортирован.")
    return 0


def handle_search(args):
    """Ищет значение в массиве, упорядоченном по возрастанию."""
    arrays.check_search_value(args.value)

    values = read_array(args.input)
    # Двоичный поиск требует массива, упорядоченного по возрастанию.
    arrays.check_ascending(values)

    index = arrays.binary_search(values, args.value)

    # Индекс 0 означает найденный первый элемент; отсутствие обозначает None.
    if index is None:
        print(
            f"Значение {args.value} не найдено.",
            file=sys.stderr,
        )
        return 1

    # Пользователю показываем позицию с единицы, как требует методичка.
    print(
        f"Значение {args.value} имеет элемент "
        f"с индексом {index + 1}."
    )
    return 0

HANDLERS = {
    "solve": handle_solve,
    "stats": handle_stats,
    "series": handle_series,
    "integrate": handle_integrate,
    "fill": handle_fill,
    "sort": handle_sort,
    "search": handle_search,
}


def main(argv):
    """Разбирает параметры, вызывает обработчик, возвращает код завершения."""
    parser = cli.build_parser()
    args = parser.parse_args(argv)
    if args.command is None:
        parser.print_help()
        return 0
    try:
        return HANDLERS[args.command](args)
    except OSError as error:
        print(f"ОШИБКА: файл не открывается: {error.filename}", file=sys.stderr)
        return 1
    except ValueError as error:
        print(f"ОШИБКА: {error}", file=sys.stderr)
        return 1


# запуск: код возврата main() становится кодом завершения программы
if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
