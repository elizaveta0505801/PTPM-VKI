from src.database import TriangleDatabase
from src.interfaces import ExternalService, UserInterface
from src.triangle_calculator import TriangleCalculator


class Controller:
    """Управляет полным сценарием работы программы."""

    def __init__(
        self,
        user_interface: UserInterface,
        calculator: TriangleCalculator,
        database: TriangleDatabase,
        external_service: ExternalService,
    ):
        self.user_interface = user_interface
        self.calculator = calculator
        self.database = database
        self.external_service = external_service

    def run(self) -> str:
        """Выполняет полный сценарий программы."""

        # Получаем данные от пользователя.
        side_a, side_b, side_c = self.user_interface.get_data()

        # Ищем готовый результат в базе данных.
        record = self.database.get(side_a, side_b, side_c)

        # Если записи нет, выполняем вычисление и сохраняем результат.
        if record is None:
            record = self.calculator.calculate(
                side_a,
                side_b,
                side_c
            )

            self.database.add(record)

        # Формируем строку результата.
        if record["error_message"]:
            result = f'Ошибка: {record["error_message"]}'
        else:
            result = (
                f'Тип треугольника: {record["triangle_type"]}'
            )

        # Передаём строку сторонней зависимости.
        self.external_service.send(result)

        return result