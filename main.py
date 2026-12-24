"""Command-line interface for Campus Event Registration."""
import hmac
import os
from getpass import getpass

from events.repository import JsonRepository
from events.service import EventService
from events.validators import RegistrationError

MENU = """
1. List events
2. Register
3. Cancel registration
4. Add event (admin)
0. Exit"""


def read_number(prompt: str) -> int:
    """Ask for a whole number. Raises RegistrationError for other input."""
    try:
        return int(input(prompt))
    except ValueError:
        raise RegistrationError("Please enter a whole number.") from None


def is_admin() -> bool:
    """Check the typed PIN against the ADMIN_PIN environment variable."""
    expected = os.environ.get("ADMIN_PIN")
    if not expected:
        print("Admin is disabled. Set the ADMIN_PIN environment variable.")
        return False
    if not hmac.compare_digest(getpass("Admin PIN: ").encode(), expected.encode()):
        print("Wrong PIN.")
        return False
    return True


def run_choice(choice: str, service: EventService) -> None:
    """Run one menu action and print the result."""
    if choice == "1":
        if not service.list_events():
            print("No events yet.")
        for e in service.list_events():
            print(f"[{e.event_id}] {e.title} - {e.seats_left}/{e.capacity} seats left")
    elif choice == "2":
        service.register(read_number("Event ID: "), input("Your name: "))
        print("Registration successful.")
    elif choice == "3":
        service.cancel(read_number("Event ID: "), input("Your name: "))
        print("Registration cancelled.")
    elif choice == "4":
        if is_admin():
            event = service.add_event(input("Title: "), read_number("Capacity: "))
            print(f"Event added with ID {event.event_id}.")
    else:
        print("Invalid choice.")


def main() -> None:
    """Show the menu until the user exits."""
    try:
        service = EventService(JsonRepository("data.json"))
        while True:
            print(MENU)
            choice = input("Choose: ").strip()
            if choice == "0":
                break
            try:
                run_choice(choice, service)
            except RegistrationError as error:
                print(f"Error: {error}")
    except (ValueError, OSError) as error:
        print(f"Cannot continue: {error}")
    except (KeyboardInterrupt, EOFError):
        print("\nGoodbye.")


if __name__ == "__main__":
    main()
