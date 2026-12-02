from collections.abc import Sequence


def max_subarray(numbers: Sequence[int]) -> tuple[int, int, int]:
    """Find the contiguous subarray with the greatest sum in one pass.

    Returns (sum, start_index, end_index). Indices are zero-based and the
    end index is inclusive. For equal maximum sums, keeps the first found.
    """
    if not numbers:
        raise ValueError("Массив не должен быть пустым")

    current_sum = numbers[0]
    maximum_sum = numbers[0]
    current_start = 0
    best_start = 0
    best_end = 0

    for index in range(1, len(numbers)):
        # A negative prefix only lowers the sum, so start a new segment.
        if current_sum < 0:
            current_sum = numbers[index]
            current_start = index
        else:
            current_sum += numbers[index]

        if current_sum > maximum_sum:
            maximum_sum = current_sum
            best_start = current_start
            best_end = index

    return maximum_sum, best_start, best_end


def main() -> None:
    raw = input("Введите целые числа через пробел: ").strip()
    if not raw:
        print("Ошибка: массив не должен быть пустым.")
        return

    try:
        numbers = [int(value) for value in raw.split()]
    except ValueError:
        print("Ошибка: вводите только целые числа, разделённые пробелами.")
        return

    total, start, end = max_subarray(numbers)
    print(f"Максимальная сумма: {total}")
    print(f"Подмассив: {numbers[start:end + 1]}")
    print(f"Индексы начала и конца: с {start} по {end}")


if __name__ == "__main__":
    main()
