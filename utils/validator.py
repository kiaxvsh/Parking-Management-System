
import re


def validate_plate(plate):
    """Accepts plate numbers containing 3-12 letters, digits or hyphens."""
    return bool(re.fullmatch(r"[A-Za-z0-9-]{3,12}", plate.strip()))


def validate_name(name):
    """Validates owner names."""
    return bool(re.fullmatch(r"[A-Za-zА-Яа-яЁё ]{2,50}", name.strip()))


def validate_discount(discount):
    try:
        value = float(discount)
        return 0 <= value <= 100
    except (ValueError, TypeError):
        return False


def validate_capacity(capacity):
    return isinstance(capacity, int) and 1 <= capacity <= 1000
