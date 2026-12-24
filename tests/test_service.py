import pytest

from events.repository import JsonRepository, MemoryRepository
from events.service import EventService
from events.validators import RegistrationError


@pytest.fixture
def service():
    s = EventService(MemoryRepository())
    s.add_event("AI Seminar", 2)
    return s


def test_create_and_list_events(service):
    service.add_event("Sports Day", 10)
    assert [e.title for e in service.list_events()] == ["AI Seminar", "Sports Day"]


def test_successful_registration(service):
    service.register(1, "Ali")
    assert service.events[1].students == ["Ali"]


def test_duplicate_registration_rejected(service):
    service.register(1, "Ali")
    with pytest.raises(RegistrationError, match="already"):
        service.register(1, "Ali")


def test_invalid_event_id(service):
    with pytest.raises(RegistrationError, match="Invalid event ID"):
        service.register(99, "Ali")


def test_capacity_limit(service):
    service.register(1, "Ali")
    service.register(1, "Sara")
    with pytest.raises(RegistrationError, match="full"):
        service.register(1, "Ahmed")
    assert len(service.events[1].students) == 2


def test_cancellation(service):
    service.register(1, "Ali")
    service.cancel(1, "Ali")
    assert service.events[1].students == []


@pytest.mark.parametrize("name", ["", "   ", "a" * 61, "Ali\x1b[2J"])
def test_bad_names_rejected(service, name):
    with pytest.raises(RegistrationError):
        service.register(1, name)


# Boundary tests added after the first suite
def test_duplicate_ignores_case_and_spaces(service):
    service.register(1, "Ali Khan")
    with pytest.raises(RegistrationError, match="already"):
        service.register(1, "  ali   KHAN ")


def test_cancel_frees_a_seat_in_full_event(service):
    service.register(1, "Ali")
    service.register(1, "Sara")
    service.cancel(1, "ali")
    service.register(1, "Ahmed")
    assert service.events[1].seats_left == 0


def test_cancel_unknown_student(service):
    with pytest.raises(RegistrationError, match="No registration"):
        service.cancel(1, "Nobody")


@pytest.mark.parametrize("capacity", [0, -1, 10_001, True])
def test_bad_capacity_rejected(service, capacity):
    with pytest.raises(RegistrationError):
        service.add_event("Bad", capacity)


def test_data_survives_restart(tmp_path):
    path = tmp_path / "data.json"
    first = EventService(JsonRepository(path))
    first.add_event("Expo", 5)
    first.register(1, "Ali")
    assert EventService(JsonRepository(path)).events[1].students == ["Ali"]


def test_damaged_file_reported(tmp_path):
    path = tmp_path / "data.json"
    path.write_text("{broken", encoding="utf-8")
    with pytest.raises(ValueError, match="damaged"):
        EventService(JsonRepository(path))
