from pathlib import Path

from table import row_sums, column_sums
from files_lab import read_matrix, selected_sum


FOLDER = Path(__file__).resolve().parent
MATRIX_FILE = FOLDER / "matrix.txt"
REPORT_FILE = FOLDER / "report.txt"


def read_positive_integer():
    while True:
        value = input("Введите положительное целое число: ")

        try:
            number = int(value)
        except ValueError:
            print("Ошибка: нужно ввести целое число.")
            continue

        if number <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue

        return number


def main():
    print("ввод")
    number = read_positive_integer()
    print("Получено число:", number)

    try:
        matrix = read_matrix(MATRIX_FILE)

        # Все вычисления выполняются до открытия отчёта
        sums_rows = row_sums(matrix)
        sums_columns = column_sums(matrix)
        result = selected_sum(matrix)

        report = (
            f"Суммы строк: {' '.join(map(str, sums_rows))}\n"
            f"Суммы столбцов: {' '.join(map(str, sums_columns))}\n"
            f"Результат варианта: {result}\n"
        )

        with open(REPORT_FILE, "w", encoding="utf-8") as file:
            file.write(report)

        print("\nМатрица:")
        for row in matrix:
            print(*row)

        print("\n" + report)
        print("Отчёт сохранён.")

    except FileNotFoundError:
        print("Ошибка: файл matrix.txt не найден.")

    except ValueError as error:
        print("Ошибка формата файла:", error)

    except UnicodeError:
        print("Ошибка: неправильная кодировка файла.")

    except OSError as error:
        print("Ошибка доступа к файлу:", error)


if __name__ == "__main__":
    main()