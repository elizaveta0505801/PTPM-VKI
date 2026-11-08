import unittest
from unittest.mock import Mock, patch

from src.controller import Controller
from src.database import TriangleDatabase
from src.interfaces import (
    ConsoleUserInterface,
    ExternalService,
    FakeEmailService,
    UserInterface,
)
from src.triangle_calculator import TriangleCalculator


class TestTriangleIntegration(unittest.TestCase):
    """Интеграционные тесты приложения."""

    def setUp(self):
        # Для каждого теста создаётся новая база данных в памяти.
        self.database = TriangleDatabase(":memory:")

    def tearDown(self):
        # После каждого теста соединение закрывается.
        self.database.close()

    def create_controller(
        self,
        sides: tuple[str, str, str],
        calculator=None
    ):
        """
        Создаёт контроллер с заглушками пользовательского интерфейса
        и внешнего сервиса.
        """

        user_interface = Mock(spec=UserInterface)
        user_interface.get_data.return_value = sides

        external_service = Mock(spec=ExternalService)

        if calculator is None:
            calculator = TriangleCalculator()

        controller = Controller(
            user_interface,
            calculator,
            self.database,
            external_service,
        )

        return controller, external_service

    # Интеграционный тест №1:
    # Controller + Calculator + Database + заглушки.
    def test_new_triangle_is_calculated_saved_and_sent(self):
        controller, external_service = self.create_controller(
            ("3", "4", "5")
        )

        result = controller.run()

        self.assertEqual(
            result,
            "Тип треугольника: разносторонний"
        )

        saved_record = self.database.get("3", "4", "5")

        self.assertEqual(
            saved_record["triangle_type"],
            "разносторонний"
        )

        external_service.send.assert_called_once_with(result)

    # Интеграционный тест №2:
    # Controller берёт существующую запись из Database.
    def test_existing_triangle_is_loaded_from_database(self):
        self.database.add(
            {
                "length1": "5",
                "length2": "5",
                "length3": "5",
                "triangle_type": "равносторонний",
                "error_message": "",
            }
        )

        calculator = Mock(spec=TriangleCalculator)

        controller, external_service = self.create_controller(
            ("5", "5", "5"),
            calculator
        )

        result = controller.run()

        self.assertEqual(
            result,
            "Тип треугольника: равносторонний"
        )

        # Вычисление не должно выполняться,
        # потому что результат уже находится в БД.
        calculator.calculate.assert_not_called()

        external_service.send.assert_called_once_with(result)

    # Интеграционный тест №3:
    # Проверяем ошибочный треугольник и сохранение ошибки в БД.
    def test_invalid_triangle_is_saved_to_database(self):
        controller, external_service = self.create_controller(
            ("1", "2", "3")
        )

        result = controller.run()

        self.assertEqual(
            result,
            "Ошибка: Из введённых длин нельзя составить треугольник"
        )

        saved_record = self.database.get("1", "2", "3")

        self.assertEqual(
            saved_record["triangle_type"],
            "не треугольник"
        )

        external_service.send.assert_called_once_with(result)

    # Интеграционная проверка нечисловых данных.
    def test_non_numeric_data_is_processed_and_saved(self):
        controller, _ = self.create_controller(
            ("abc", "2", "3")
        )

        result = controller.run()

        self.assertEqual(
            result,
            "Ошибка: Введены нечисловые данные"
        )

        saved_record = self.database.get("abc", "2", "3")

        self.assertEqual(
            saved_record["error_message"],
            "Введены нечисловые данные"
        )

    # Интеграционная проверка равностороннего треугольника.
    def test_equilateral_triangle(self):
        controller, _ = self.create_controller(
            ("5", "5", "5")
        )

        result = controller.run()

        self.assertEqual(
            result,
            "Тип треугольника: равносторонний"
        )

    # Интеграционная проверка равнобедренного треугольника.
    def test_isosceles_triangle(self):
        controller, _ = self.create_controller(
            ("5", "5", "6")
        )

        result = controller.run()

        self.assertEqual(
            result,
            "Тип треугольника: равнобедренный"
        )

    # Интеграционная проверка отрицательной стороны.
    def test_negative_side_is_processed_and_saved(self):
        controller, _ = self.create_controller(
            ("-1", "5", "6")
        )

        result = controller.run()

        self.assertEqual(
            result,
            "Ошибка: Стороны должны быть положительными числами"
        )


class TestProjectComponents(unittest.TestCase):
    """Тесты отдельных компонентов проекта."""

    # Проверяем удаление записи из базы данных.
    def test_database_deletes_record(self):
        database = TriangleDatabase(":memory:")

        database.add(
            {
                "length1": "3",
                "length2": "4",
                "length3": "5",
                "triangle_type": "разносторонний",
                "error_message": "",
            }
        )

        database.delete("3", "4", "5")

        self.assertIsNone(
            database.get("3", "4", "5")
        )

        database.close()

        # Заглушка имитирует ввод пользователя.
    @patch(
        "builtins.input",
        side_effect=["3", "4", "5"]
        )
    def test_console_interface_gets_user_data(self, input_mock):
        user_interface = ConsoleUserInterface()

        result = user_interface.get_data()

        self.assertEqual(
            result,
            ("3", "4", "5")
        )

        self.assertEqual(input_mock.call_count, 3)

    # Проверяем имитацию отправки на внешний сервер.
    def test_fake_email_service_saves_last_message(self):
        service = FakeEmailService()

        service.send("Тестовое сообщение")

        self.assertEqual(
            service.last_message,
            "Тестовое сообщение"
        )


if __name__ == "__main__":
    unittest.main()