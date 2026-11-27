#ip_check.py
# This script checks if a given IP address is valid

# File name: ip_check.py
# Purpose: Check whether an IPv4 address is valid.


def is_valid_part(part):
    """Check if a part contains only digits and its value is 255 or less."""

    if part == "":
        return False

    if not part.isdecimal():
        return False

    if int(part) > 255:
        return False

    return True


def ip_problem(address):
    """Return the first problem found in an IPv4 address."""

    # Check the number of dots.
    if address.count(".") != 3:
        return "it needs exactly 3 dots."

    # Split the address into four parts.
    parts = address.split(".")

    # Check for empty parts.
    for part in parts:
        if part == "":
            return "a part is empty."

    # Check whether each part is valid.
    for part in parts:
        if not is_valid_part(part):
            return f"{part} is not a number from 0 to 255."

    # No problems found.
    return ""


def main():
    """Ask for an IPv4 address and print the result."""

    address = input("IPv4 address: ").strip()

    problem = ip_problem(address)

    if problem == "":
        print(f"{address} is valid.")
    else:
        print(f"Invalid: {problem}")


if __name__ == "__main__":
    main()
