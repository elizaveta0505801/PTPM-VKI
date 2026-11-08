from abc import ABC, abstractmethod


class UserInterface(ABC):
    """Абстрактный интерфейс получения данных."""

    @abstractmethod
    def get_data(self) -> tuple[str, str, str]:
        """Возвращает три стороны треугольника."""


class ConsoleUserInterface(UserInterface):
    """Получает стороны через консоль."""

    def get_data(self) -> tuple[str, str, str]:
        side_a = input("Введите сторону A: ")
        side_b = input("Введите сторону B: ")
        side_c = input("Введите сторону C: ")

        return side_a, side_b, side_c


class ExternalService(ABC):
    """Абстрактный интерфейс сторонней зависимости."""

    @abstractmethod
    def send(self, message: str) -> None:
        """Отправляет сообщение внешней системе."""


class FakeEmailService(ExternalService):
    """
    Имитирует отправку сообщения на внешний сервер.

    Настоящая отправка электронной почты не выполняется.
    """

    def __init__(self):
        self.last_message = None

    def send(self, message: str) -> None:
        self.last_message = message