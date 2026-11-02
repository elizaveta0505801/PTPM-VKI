# hello
SPECIAL_SYMBOLS = "!@#$%^&*"


def validate_password(password: str) -> bool:

    if not isinstance(password, str):
        raise TypeError("Пароль должен быть строкой")

    if " " in password:
        raise ValueError("Пароль не должен содержать пробелы")

    has_valid_length = 8 <= len(password) <= 20

    has_uppercase = any(
        symbol.isupper()
        for symbol in password
    )

    has_lowercase = any(
        symbol.islower()
        for symbol in password
    )

    has_digit = any(
        symbol.isdigit()
        for symbol in password
    )

    has_special = any(
        symbol in SPECIAL_SYMBOLS
        for symbol in password
    )

    return all(
    (
        has_valid_length,
        has_uppercase,
        has_lowercase,
        has_digit,
        has_special,
    )
)