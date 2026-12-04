
def validate_input(value, min_value, max_value, field_name):
    """Проверяет, что значение является целым числом в допустимом диапазоне."""

    if type(value) is not int:
        raise ValueError(f"{field_name}: необходимо ввести целое число.")

    if not min_value <= value <= max_value:
        raise ValueError(
            f"{field_name}: допустимые значения от {min_value} до {max_value}."
        )


def calculate_priority(severity, reproducibility):
    """Рассчитывает балл и приоритет дефекта."""

    validate_input(severity, 1, 4, "Серьёзность")
    validate_input(reproducibility, 1, 3, "Частота воспроизведения")

    score = severity * reproducibility

    if score <= 3:
        priority = "Низкий"
    elif score <= 7:
        priority = "Средний"
    else:
        priority = "Высокий"

    return score, priority


def read_integer(prompt, field_name):
    """Считывает целое число и указывает поле при ошибке ввода."""

    try:
        return int(input(prompt).strip())
    except ValueError:
        raise ValueError(f"{field_name}: необходимо ввести целое число.") from None


def main():
    """Организует взаимодействие с пользователем."""

    print("=== QA Bug Priority Calculator ===")
    print("Серьёзность: 1 — Minor, 2 — Moderate, 3 — Major, 4 — Critical")
    print("Частота: 1 — Rarely, 2 — Often, 3 — Always")

    try:
        severity = read_integer(
            "Введите серьёзность дефекта (1-4): ", "Серьёзность"
        )
        reproducibility = read_integer(
            "Введите частоту воспроизведения (1-3): ", "Частота воспроизведения"
        )

        score, priority = calculate_priority(severity, reproducibility)

        print("\nРезультат:")
        print(f"Итоговый балл: {score}")
        print(f"Приоритет: {priority}")

    except ValueError as error:
        print(f"\nОшибка: {error}")


if __name__ == "__main__":
    main()
