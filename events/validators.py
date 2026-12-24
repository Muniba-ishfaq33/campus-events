"""Input validation rules."""

MAX_TEXT_LENGTH = 60
MAX_CAPACITY = 10_000


class RegistrationError(ValueError):
    """Raised when a request breaks a validation or business rule."""


def clean_text(value: str, label: str) -> str:
    """Return value with extra spaces removed.

    Raises RegistrationError if it is empty, too long or has control characters.
    """
    if not isinstance(value, str) or not value.strip():
        raise RegistrationError(f"{label} cannot be empty.")
    if not value.replace("\t", " ").isprintable():
        raise RegistrationError(f"{label} contains invalid characters.")
    text = " ".join(value.split())
    if len(text) > MAX_TEXT_LENGTH:
        raise RegistrationError(f"{label} is too long (max {MAX_TEXT_LENGTH}).")
    return text


def check_capacity(value: int) -> int:
    """Return value if it is a whole number from 1 to MAX_CAPACITY.

    Raises RegistrationError otherwise.
    """
    if type(value) is not int or not 1 <= value <= MAX_CAPACITY:
        raise RegistrationError(f"Capacity must be 1 to {MAX_CAPACITY}.")
    return value
