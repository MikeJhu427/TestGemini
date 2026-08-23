import unittest
import sys
import os

# Add the src directory to the Python path to allow importing string_utils
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from string_utils import to_snake_case, is_valid_email, mask_phone_number

class TestStringUtils(unittest.TestCase):

    # --- Test cases for to_snake_case ---
    def test_to_snake_case_normal_cases(self):
        self.assertEqual(to_snake_case("CamelCase"), "camel_case")
        self.assertEqual(to_snake_case("HTTPRequest"), "http_request")
        self.assertEqual(to_snake_case("SingleWord"), "single_word")
        self.assertEqual(to_snake_case("IDontKnow"), "i_dont_know")
        self.assertEqual(to_snake_case("MyURL"), "my_url")
        self.assertEqual(to_snake_case("WithNumbers123"), "with_numbers123")
        self.assertEqual(to_snake_case("FooBAR"), "foo_bar")
        self.assertEqual(to_snake_case("FOOBar"), "foo_bar")

    def test_to_snake_case_edge_cases(self):
        self.assertEqual(to_snake_case(""), "")
        self.assertEqual(to_snake_case("already_snake_case"), "already_snake_case")
        self.assertEqual(to_snake_case("lowercase"), "lowercase")
        self.assertEqual(to_snake_case("ALLCAPS"), "allcaps")
        self.assertEqual(to_snake_case("a"), "a")
        self.assertEqual(to_snake_case("A"), "a")
        self.assertEqual(to_snake_case("__leading_underscore"), "__leading_underscore")
        self.assertEqual(to_snake_case("trailing_underscore__"), "trailing_underscore__")
        self.assertEqual(to_snake_case("With Space"), "with space") # The function doesn't explicitly handle spaces, so it should preserve them
        self.assertEqual(to_snake_case("Special_Chars-Test"), "special_chars-test")

    # --- Test cases for is_valid_email ---
    def test_is_valid_email_valid_formats(self):
        self.assertTrue(is_valid_email("test@example.com"))
        self.assertTrue(is_valid_email("john.doe@sub.domain.co.uk"))
        self.assertTrue(is_valid_email("user123@mail.net"))
        self.assertTrue(is_valid_email("first-last@company.info"))
        self.assertTrue(is_valid_email("a@b.co"))
        self.assertTrue(is_valid_email("test.name+alias@example.com"))

    def test_is_valid_email_invalid_formats(self):
        self.assertFalse(is_valid_email("invalid-email"))
        self.assertFalse(is_valid_email("test@.com"))
        self.assertFalse(is_valid_email("test@domain"))
        self.assertFalse(is_valid_email("test@domain.c")) # TLD too short
        self.assertFalse(is_valid_email("test@domain..com"))
        self.assertFalse(is_valid_email("test@domain_com")) # Underscore in domain not typically allowed by standard regex
        self.assertFalse(is_valid_email("test@domain."))
        self.assertFalse(is_valid_email("test@example"))
        self.assertFalse(is_valid_email("test@example.toolongtld")) # TLD can be long, but this regex limits it to letters
        self.assertFalse(is_valid_email(""))
        self.assertFalse(is_valid_email(" test@example.com")) # Leading space
        self.assertFalse(is_valid_email("test@example.com ")) # Trailing space
        self.assertFalse(is_valid_email("user@domain_with_underscore.com")) # Underscore in domain is technically valid for some cases but not by this regex

    # --- Test cases for mask_phone_number ---
    def test_mask_phone_number_valid_10_digits(self):
        self.assertEqual(mask_phone_number("0912345678"), "0912***678")
        self.assertEqual(mask_phone_number("1234567890"), "1234***890")
        self.assertEqual(mask_phone_number("9876543210"), "9876***210")

    def test_mask_phone_number_invalid_lengths(self):
        self.assertEqual(mask_phone_number(""), "")
        self.assertEqual(mask_phone_number("123"), "123") # Too short
        self.assertEqual(mask_phone_number("12345678901"), "12345678901") # Too long
        self.assertEqual(mask_phone_number("091234567"), "091234567") # 9 digits

    def test_mask_phone_number_non_digit_characters(self):
        self.assertEqual(mask_phone_number("abcde12345"), "abcde12345")
        self.assertEqual(mask_phone_number("0912-345-678"), "0912-345-678")
        self.assertEqual(mask_phone_number("0912 345 678"), "0912 345 678")
        self.assertEqual(mask_phone_number("091234567X"), "091234567X")
        self.assertEqual(mask_phone_number("not a phone"), "not a phone")

    def test_mask_phone_number_mixed_valid_invalid(self):
        self.assertEqual(mask_phone_number("0000000000"), "0000***000")
        self.assertEqual(mask_phone_number("1111111111"), "1111***111")

if __name__ == '__main__':
    unittest.main()
