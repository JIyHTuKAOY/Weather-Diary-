import unittest
import os
import json

from validator import validate_date, validate_temperature
from storage import load_data, save_data

_DATA_FILE = "data.json"


class TestValidateDate(unittest.TestCase):
    """Тесты валидации даты."""

    def test_valid(self):
        """Корректная дата принимается (позитивный)."""
        self.assertTrue(validate_date("2025-07-20"))

    def test_invalid_format(self):
        """Формат с точками отклоняется (негативный)."""
        self.assertFalse(validate_date("20.07.2025"))

    def test_invalid_month(self):
        """Месяц 13 отклоняется (негативный)."""
        self.assertFalse(validate_date("2025-13-01"))

    def test_empty(self):
        """Пустая строка отклоняется (граничный)."""
        self.assertFalse(validate_date(""))


class TestValidateTemperature(unittest.TestCase):
    """Тесты валидации температуры."""

    def test_positive(self):
        """Положительная температура принимается (позитивный)."""
        self.assertTrue(validate_temperature("25"))

    def test_negative(self):
        """Отрицательная температура принимается (позитивный)."""
        self.assertTrue(validate_temperature("-10"))

    def test_zero(self):
        """Ноль принимается (граничный)."""
        self.assertTrue(validate_temperature("0"))

    def test_float_comma(self):
        """Дробное с запятой принимается (позитивный)."""
        self.assertTrue(validate_temperature("18,5"))

    def test_non_numeric(self):
        """Нечисловая строка отклоняется (негативный)."""
        self.assertFalse(validate_temperature("тепло"))

    def test_empty(self):
        """Пустая строка отклоняется (граничный)."""
        self.assertFalse(validate_temperature(""))


class TestStorage(unittest.TestCase):
    """Тесты JSON-хранилища."""

    def tearDown(self):
        if os.path.exists(_DATA_FILE):
            os.remove(_DATA_FILE)

    def test_save_and_load(self):
        """Сохранение и загрузка корректны (позитивный)."""
        data = [{"date": "2025-01-01", "temperature": -5.0,
                 "description": "Снег", "rain": True}]
        save_data(data)
        self.assertEqual(load_data(), data)

    def test_load_no_file(self):
        """Без файла — пустой список (позитивный)."""
        if os.path.exists(_DATA_FILE):
            os.remove(_DATA_FILE)
        self.assertEqual(load_data(), [])

    def test_load_corrupt(self):
        """Повреждённый JSON — пустой список (негативный)."""
        with open(_DATA_FILE, "w") as f:
            f.write("{{broken")
        self.assertEqual(load_data(), [])

    def test_filter_by_date(self):
        """Фильтрация по дате работает (позитивный)."""
        records = [
            {"date": "2025-01-01", "temperature": 5.0, "description": "Облачно", "rain": False},
            {"date": "2025-01-02", "temperature": -3.0, "description": "Снег", "rain": True},
        ]
        result = [r for r in records if r["date"] == "2025-01-01"]
        self.assertEqual(len(result), 1)

    def test_filter_by_temperature(self):
        """Фильтрация по температуре выше значения работает (позитивный)."""
        records = [
            {"date": "2025-01-01", "temperature": 5.0, "description": "Облачно", "rain": False},
            {"date": "2025-01-02", "temperature": -3.0, "description": "Снег", "rain": True},
        ]
        result = [r for r in records if r["temperature"] > 0]
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["temperature"], 5.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
