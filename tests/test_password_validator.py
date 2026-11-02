import unittest

from src.password_validator import validate_password


class TestPasswordValidator(unittest.TestCase):



    def test_valid_latin_password(self):
        self.assertTrue(
        validate_password("SecurePass1!")
    )


    def test_valid_cyrillic_password(self):
        self.assertTrue(
        validate_password("ПарольТест9#")
    )

    def test_boundary_length_7(self):
        self.assertFalse(
        validate_password("Aa1!bbb")
    )


    def test_boundary_length_8(self):
        self.assertTrue(
        validate_password("Aa1!bbbb")
    )

    def test_boundary_length_20(self):
        password = "Aa1!" + "b" * 16

        self.assertTrue(
        validate_password(password)
    )

    def test_boundary_length_21(self):
        password = "Aa1!" + "b" * 17

        self.assertFalse(
        validate_password(password)
    )

    def test_missing_uppercase_letter(self):
        self.assertFalse(
        validate_password("securepass1!")
    )


    def test_missing_lowercase_letter(self):
        self.assertFalse(
        validate_password("SECUREPASS1!")
    )

    def test_missing_digit(self):
        self.assertFalse(
        validate_password("SecurePassword!")
    )

    def test_missing_special_symbol(self):
        self.assertFalse(
        validate_password("SecurePassword1")
    )

    def test_underscore_is_not_allowed_special_symbol(self):
        self.assertFalse(
        validate_password("SecurePass1_")
    )


    def test_question_mark_is_not_allowed_special_symbol(self):
        self.assertFalse(
        validate_password("SecurePass1?")
    )

    def test_empty_password(self):
        self.assertFalse(
        validate_password("")
    )

    def test_space_inside_password_raises_value_error(self):
        with self.assertRaises(ValueError):
            validate_password("Pass 1234!")

    def test_space_at_beginning_raises_value_error(self):
        with self.assertRaises(ValueError):
            validate_password(" Pass1234!")


    def test_space_at_end_raises_value_error(self):
        with self.assertRaises(ValueError):
            validate_password("Pass1234! ")


    def test_none_raises_type_error(self):
        with self.assertRaises(TypeError):
            validate_password(None)

    def test_integer_raises_type_error(self):
        with self.assertRaises(TypeError):
            validate_password(12345678)


    def test_list_raises_type_error(self):
        with self.assertRaises(TypeError):
            validate_password(
            ["P", "a", "s", "s", "1", "!"]
        )


if __name__ == "__main__":
    unittest.main()