import unittest
import tempfile
import os
from unittest.mock import patch, MagicMock
from laba2 import correct_time, find_in_file, find_in_url


class TestTimeCheck(unittest.TestCase):


    def test_correct_time(self):

        valid_times = ["00:00:00", "12:34:56", "23:59:59", "01:01:01"]

        for i in valid_times:
            self.assertTrue(correct_time(i))


    def test_incorrect_time(self):

        invalid_times = ["24:00:00", "12:60:00", "12:00:60", "99:99:99", "ab:cd:ef", "123:45:67", ""]

        for i in invalid_times:
            self.assertFalse(correct_time(i))


    def test_find_in_file(self):
        text = "Время: 12:34:56\nЕще: 23:59:59\nНеправильное: 25:00:00"

        with open("text_for_test.txt", "w", encoding="utf-8") as f:
            f.write(text)

        result = find_in_file("text_for_test.txt")
        self.assertIn("12:34:56", result)
        self.assertIn("23:59:59", result)
        self.assertNotIn("25:00:00", result)


    def test_find_in_file_empty(self):

        with open("temp_empty.txt", "w", encoding="utf-8") as f:
            f.write("В этом файле нет времени")

        result = find_in_file("temp_empty.txt")
        self.assertEqual(result, [])


    @patch("urllib.request.urlopen")
    def test_find_in_url(self, mock_urlopen):

        html_content = "Время начала: 12:34:56\nВремя конца: 23:59:59"
        mock_response = MagicMock()
        mock_response.read.return_value = html_content.encode("utf-8")
        mock_urlopen.return_value.__enter__.return_value = mock_response

        result = find_in_url("http://example.com")
        self.assertIn("12:34:56", result)
        self.assertIn("23:59:59", result)


if __name__ == "__main__":
    unittest.main(verbosity=2)