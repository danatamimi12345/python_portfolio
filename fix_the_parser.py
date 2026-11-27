
# fix_the_parser.py

LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    """Return the time: the first 5 characters."""

    # Semantic Error: Changed 4 to 5 to get the full time.
    return line[0:5]


def get_user(line):
    """Return the user name in lowercase."""

    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]

    # Semantic Error: Stored the lowercase result in user.
    user = user.lower()

    return user


def is_failed(line):
    """Return True if the line reports a failed login."""

    # Semantic Error: Changed failed to FAILED.
    return "FAILED" in line


def hide_first(user):
    """Return user with its first letter replaced by *."""

    # Runtime Error: Created a new string instead of changing a character.
    return "*" + user[1:]


# Runtime Error: Used len() to calculate the string length.
print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
print(f"Length: {len(LINE)}")
