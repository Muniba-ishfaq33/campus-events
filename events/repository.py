"""Storage classes (Repository pattern): the service does not know where data lives."""
import json
from dataclasses import asdict
from pathlib import Path

from events.models import Event


class MemoryRepository:
    """Keep events in memory (used by tests)."""

    def load(self) -> list[Event]:
        """Return the starting list of events (empty)."""
        return []

    def save(self, events: list[Event]) -> None:
        """Do nothing: memory data needs no saving."""


class JsonRepository:
    """Keep events in a JSON file."""

    def __init__(self, path: str | Path) -> None:
        self.path = Path(path)

    def load(self) -> list[Event]:
        """Read events from the file.

        Return an empty list if the file does not exist.
        Raises ValueError if the file is damaged.
        """
        if not self.path.exists():
            return []
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            return [Event(**item) for item in data]
        except (json.JSONDecodeError, TypeError) as error:
            raise ValueError(f"Data file is damaged: {self.path}") from error

    def save(self, events: list[Event]) -> None:
        """Overwrite the file using a temporary file, so a crash cannot half-write it."""
        temp = self.path.with_suffix(".tmp")
        temp.write_text(json.dumps([asdict(e) for e in events], indent=2), encoding="utf-8")
        temp.replace(self.path)
