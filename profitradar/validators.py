def parse_number(value, label):
    try:
        return float(value)
    except (ValueError, TypeError):
        raise ValueError(f"{label} must be a number")

def non_negative_number(value, label):
    number = parse_number(value, label)
    if number < 0:
        raise ValueError(f"{label} cannot be negative")
    return number

def positive_number(value, label):
    number = parse_number(value, label)
    if number <= 0:
        raise ValueError(f"{label} must be greater than zero")
    return number