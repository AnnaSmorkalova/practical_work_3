def validate_hex_color(color: str) -> bool:
    """Проверяет, является ли строка шестнадцатеричным кодом в
    формате #RRGGBB
    """
    if not isinstance(color, str):
        return False
    if len(color) != 7 or color[0] != '#':
        return False
    hex_digits = set('0123456789ABCDEFabcdef')
    return all(char in hex_digits for char in color[1:])


def validate_percent(percent: int) -> bool:
    """Проверяет, является ли процент целым числом от 0 до 100"""
    return isinstance(percent, int) and 0 <= percent <= 100


def math_round(value: float) -> int:
    """Классическое математическое округление"""
    return int(value + 0.5)


def adjust_color(color: str, percent: int, is_darken: bool) -> str:
    """
    Основная функция для осветления или затемнения цвета.

    Args:
        color: шестнадцатеричный код цвета в формате #RRGGBB
        percent: процент изменения (0-100)
        is_darken: True для затемнения, False для осветления

    Returns:
        Изменённый шестнадцатеричный код цвета
    """
    if not validate_hex_color(color) or not validate_percent(percent):
        raise ValueError("Некорректные входные данные")

    # Преобразуем шестнадцатеричные значения в десятичные
    r = int(color[1:3], 16)
    g = int(color[3:5], 16)
    b = int(color[5:7], 16)

    # Применяем формулу в зависимости от типа операции
    if is_darken:
        r = math_round(r + (255 - r) * percent / 100)
        g = math_round(g + (255 - g) * percent / 100)
        b = math_round(b + (255 - b) * percent / 100)
    else:
        r = math_round(r - r * percent / 100)
        g = math_round(g - g * percent / 100)
        b = math_round(b - b * percent / 100)

    # Гарантируем границы [0, 255]
    r = max(0, min(r, 255))
    g = max(0, min(g, 255))
    b = max(0, min(b, 255))

    # Преобразуем обратно в шестнадцатеричный формат
    return f"#{r:02X}{g:02X}{b:02X}"


def darken(color: str, percent: int) -> str:
    """Затемняет цвет на указанный процент"""
    return adjust_color(color, percent, is_darken=True)


def lighten(color: str, percent: int) -> str:
    """Осветляет цвет на указанный процент"""
    return adjust_color(color, percent, is_darken=False)


def main():
    """Основной цикл программы для взаимодействия с пользователем"""
    print("Программа для осветления (lighten) и затемнения (darken) цветов.")
    print("Введите команды в формате: <функция> <цвет> <процент>")
    print("Пример: darken #000000 100")
    print("Для выхода введите 'exit'.\n")

    while True:
        try:
            user_input = input("Введите команду: ").strip()

            if user_input.lower() == 'exit':
                print("Выход из программы.")
                break

            parts = user_input.split()
            if len(parts) != 3:
                print("Ошибка: неверное количество аргументов. Нужно 3.")
                continue

            func_name, color_str, percent_str = parts
            color_str = color_str.upper()  # Приводим к верхнему

            try:
                percent = int(percent_str)
            except ValueError:
                print("Ошибка: процент должен быть целым числом.")
                continue

            if func_name == 'lighten':
                result = lighten(color_str, percent)
                print(f"Осветлённый цвет: {result}")
            elif func_name == 'darken':
                result = darken(color_str, percent)
                print(f"Затемнённый цвет: {result}")
            else:
                print("Ошибка: неизвестная функция. Используйте 'lighten' "
                      "или 'darken'.")

        except ValueError as e:
            print(f"Ошибка: {e}")
        except Exception as e:
            print(f"Неожиданная ошибка: {e}")

        print()


if __name__ == "__main__":
    main()