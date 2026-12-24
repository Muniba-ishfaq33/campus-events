"""Business rules for event registration."""
from events.models import Event
from events.validators import RegistrationError, check_capacity, clean_text


class EventService:
    """Add events, list them, register and cancel students."""

    def __init__(self, repository) -> None:
        self.repository = repository
        self.events = {e.event_id: e for e in repository.load()}

    def add_event(self, title: str, capacity: int) -> Event:
        """Create, save and return an event.

        Raises RegistrationError for an invalid title or capacity.
        """
        title = clean_text(title, "Event title")
        check_capacity(capacity)
        event = Event(max(self.events, default=0) + 1, title, capacity)
        self.events[event.event_id] = event
        self._save()
        return event

    def list_events(self) -> list[Event]:
        """Return all events ordered by ID."""
        return [self.events[key] for key in sorted(self.events)]

    def register(self, event_id: int, student_name: str) -> None:
        """Register a student and save.

        Raises RegistrationError for an unknown ID, bad name,
        duplicate registration or full event.
        """
        event = self._find(event_id)
        name = clean_text(student_name, "Student name")
        if self._match(event, name) is not None:
            raise RegistrationError("This student is already registered.")
        if len(event.students) >= event.capacity:
            raise RegistrationError("This event is full.")
        event.students.append(name)
        self._save()

    def cancel(self, event_id: int, student_name: str) -> None:
        """Remove a registration and save.

        Raises RegistrationError if the event or registration does not exist.
        """
        event = self._find(event_id)
        name = clean_text(student_name, "Student name")
        stored = self._match(event, name)
        if stored is None:
            raise RegistrationError("No registration found for this student.")
        event.students.remove(stored)
        self._save()

    def _find(self, event_id: int) -> Event:
        if event_id not in self.events:
            raise RegistrationError("Invalid event ID.")
        return self.events[event_id]

    @staticmethod
    def _match(event: Event, name: str) -> str | None:
        """Return the stored name equal to name, ignoring letter case."""
        return next((s for s in event.students if s.casefold() == name.casefold()), None)

    def _save(self) -> None:
        self.repository.save(list(self.events.values()))
