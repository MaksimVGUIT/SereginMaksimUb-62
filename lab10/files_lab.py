from pathlib import Path
import csv

def read_matrix(path):
    path = Path(path)

    with open(path, "r", encoding="utf-8") as file:
        text = file.read()

    if not text:
        raise ValueError("Файл пуст")

    lines = text.splitlines()

    # Проверка заголовка
    header = lines[0].split()

    if len(header) != 2:
        raise ValueError("Строка 1: ожидались два числа")

    try:
        rows, columns = map(int, header)
    except ValueError:
        raise ValueError(
            "Строка 1: размеры должны быть целыми числами"
        )

    if rows <= 0 or columns <= 0:
        raise ValueError(
            "Строка 1: размеры должны быть положительными"
        )

    # Проверка количества строк данных
    if len(lines) != rows + 1:
        raise ValueError(
            f"Ожидалось {rows} строк данных, "
            f"получено {len(lines) - 1}"
        )

    matrix = []

    for line_number in range(2, rows + 2):
        parts = lines[line_number - 1].split()

        if len(parts) != columns:
            raise ValueError(
                f"Строка {line_number}: "
                f"ожидалось {columns} чисел"
            )

        try:
            row = [int(part) for part in parts]
        except ValueError:
            raise ValueError(
                f"Строка {line_number}: "
                "элементы должны быть целыми числами"
            )

        matrix.append(row)

    return matrix


def selected_sum(matrix):
    total = 0

    for row in matrix:
        for number in row:
            if number % 2 == 0:
                total += number

    return total


def export_csv(matrix, path):
    with open(path, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(matrix)