def validate_hex_color(color: str) -> bool:
    if not isinstance(color, str):
        return False
    if len(color) != 7 or color[0] != '#':
        return False
    hex_digits = set('0123456789ABCDEFabcdef')
    return all(char in hex_digits for char in color[1:])

def validate_percent(percent: int) -> bool:
    return isinstance(percent, int) and 0 <= percent <= 100

def math_round(value: float) -> int:
    return int(value + 0.5)


def darken(color: str, percent: int) -> str:
    if not validate_hex_color(color) or not validate_percent(percent):
        raise ValueError("Некорректные входные данные")

    r = int(color[1:3], 16)
    g = int(color[3:5], 16)
    b = int(color[5:7], 16)

    r = math_round(r + (255 - r) * percent / 100)
    g = math_round(g + (255 - g) * percent / 100)
    b = math_round(b + (255 - b) * percent / 100)

    r = max(0, min(r, 255))
    g = max(0, min(g, 255))
    b = max(0, min(b, 255))

    return f"#{r:02X}{g:02X}{b:02X}"


