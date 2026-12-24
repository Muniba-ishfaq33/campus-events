"""Data model for campus events."""
from dataclasses import dataclass, field


@dataclass
class Event:
    """One campus event and the names of its registered students."""

    event_id: int
    title: str
    capacity: int
    students: list[str] = field(default_factory=list)

    @property
    def seats_left(self) -> int:
        """Return the number of free seats."""
        return self.capacity - len(self.students)
