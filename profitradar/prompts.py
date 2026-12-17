import datetime


def ask_text(label, allow_empty=False):
    while True:
        value = input(f"{label}: ").strip()
        if value or allow_empty:
            return value
        print("This cannot be empty.")


def ask_number(label, minimum=0, default=None):
    hint = f" [{default:g}]" if default is not None else ""
    while True:
        raw = input(f"{label}{hint}: ").strip()
        if raw == "" and default is not None:
            return default
        try:
            number = float(raw)
        except ValueError:
            print("Please enter a number.")
            continue
        if number < minimum:
            print(f"Please enter {minimum:g} or more.")
            continue
        return number


def ask_whole_number(label, minimum=1, default=None):
    while True:
        number = ask_number(label, minimum, default)
        if number == int(number):
            return int(number)
        print("Please enter a whole number.")


def ask_yes_no(label):
    while True:
        answer = input(f"{label} (y/n): ").strip().lower()
        if answer in ("y", "n"):
            return answer == "y"
        print("Please type y or n.")


def ask_date(label):
    """Returns a date string, or None when the user presses Enter (today)."""
    while True:
        raw = input(f"{label} (YYYY-MM-DD, Enter for today): ").strip()
        if not raw:
            return None
        try:
            datetime.date.fromisoformat(raw)
            return raw
        except ValueError:
            print("Use the format 2026-12-15.")