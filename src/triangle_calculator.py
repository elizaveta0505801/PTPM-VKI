import math


class TriangleCalculator:

    def calculate(
        self,
        side_a: str,
        side_b: str,
        side_c: str
    ) -> dict:

        result = {
            "length1": side_a,
            "length2": side_b,
            "length3": side_c,
            "triangle_type": "",
            "error_message": "",
        }


        try:
            a = float(side_a)
            b = float(side_b)
            c = float(side_c)
        except (TypeError, ValueError):
            result["error_message"] = "Введены нечисловые данные"
            return result

        if not all(
            math.isfinite(side) and side > 0
            for side in (a, b, c)
        ):
            result["triangle_type"] = "не треугольник"
            result["error_message"] = (
            "Стороны должны быть положительными числами"
            )
            return result

        # Проверяем неравенство треугольника.
        if a + b <= c or a + c <= b or b + c <= a:
            result["triangle_type"] = "не треугольник"
            result["error_message"] = (
                "Из введённых длин нельзя составить треугольник"
            )
            return result

        # Определяем тип треугольника.
        if a == b == c:
            result["triangle_type"] = "равносторонний"
        elif a == b or a == c or b == c:
            result["triangle_type"] = "равнобедренный"
        else:
            result["triangle_type"] = "разносторонний"

        return result