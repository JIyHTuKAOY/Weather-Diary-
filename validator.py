import re
from datetime import datetime


def validate_date(date_str: str) -> bool:
    """
    Проверяет, что строка является датой в формате YYYY-MM-DD.

    Args:
        date_str: Строка с датой.

    Returns:
        bool: True если формат корректен.
    """
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_str.strip()):
        return False
    try:
        datetime.strptime(date_str.strip(), "%Y-%m-%d")
        return True
    except ValueError:
        return False


def validate_temperature(temp_str: str) -> bool:
    """
    Проверяет, что строка является числом (температура может быть отрицательной).

    Args:
        temp_str: Строка с температурой.

    Returns:
        bool: True если строка является числом.
    """
    try:
        float(temp_str.strip().replace(",", "."))
        return True
    except ValueError:
        return False
