# username_policy.py
#   This script checks if a given username is valid based on specific criteria.

from py_compile import main


MIN_LENGTH = 3
MAX_LENGTH = 12


def clean(username):
    """Remove spaces and convert the username to lowercase."""
    return username.strip().lower()


def bad_character(username):
    """Return the first character that is not allowed."""

    for char in username:
        if not char.isalpha() and not char.isdigit() and char != "_":
            return char

    return ""


def policy_problem(username):
    """Return the first problem found in the username."""

    if len(username) < MIN_LENGTH or len(username) > MAX_LENGTH:
        return "length must be 3 to 12."

   
    if not username[0].isalpha():
        return "it must start with a letter."

   
    char = bad_character(username)

    if char != "":
        return f"the character {char} is not allowed."

    # No problems found.
    return ""


def main():
    """Ask for a username, clean it, and print the result."""

    username = input("New username: ")

    username = clean(username)

    problem = policy_problem(username)

    if problem == "":
        print(f"Accepted [{username}].")
    else:
        print(f"Rejected [{username}]: {problem}")


if __name__ == "__main__":
    main()
