# log_analyzer.py
# Analyze login records and display login information.
ALERT_LIMIT = 3
LOG = """09:01 OK user=sara ip=192.0.2.5
09:02 FAILED user=admin ip=192.0.2.7
09:02 FAILED user=admin ip=192.0.2.7
09:03 FAILED user=root ip=192.0.2.7
09:04 OK user=omar ip=198.51.100.4
09:06 FAILED user=Sara ip=203.0.113.9
09:07 FAILED user=test ip=192.0.2.7
09:09 OK user=admin ip=192.0.2.5
09:12 FAILED user=guest ip=203.0.113.9
09:15 OK user=lina ip=198.51.100.8"""


def get_field(line, name):
    """Get a value from the line."""

    start = line.find(name + "=")

    if start == -1:
        return ""

    start = start + len(name) + 1
    end = line.find(" ", start)

    if end == -1:
        return line[start:]

    return line[start:end]


def get_status(line):
    """Get the login status."""


    return line.split()[1]


def count_status(status):
    """Count how many lines have this status."""

    count = 0

    for line in LOG.splitlines():
        if get_status(line) == status:
            count += 1

    return count


def show_summary():
    """Print the login summary."""

    lines = LOG.splitlines()

    print(f"Lines: {len(lines)}")
    print(f"Failed: {count_status('FAILED')}")
    print(f"OK: {count_status('OK')}")


def search(keyword):
    """Search for a keyword in the log."""

    matches = 0

    for number, line in enumerate(LOG.splitlines(), start=1):
        if keyword.lower() in line.lower():
            print(f"{number}: {line}")
            matches += 1

    print(f"Matches: {matches}")


def ip_report(ip):
    """Show failed logins from a specific IP."""

    count = 0

    for line in LOG.splitlines():
        if get_status(line) == "FAILED" and get_field(line, "ip") == ip:
            time = line[:5]
            user = get_field(line, "user")

            print(f"{time} {user}")
            count += 1

    print(f"Failed logins from {ip}: {count}")

    if count >= ALERT_LIMIT:
        print("ALERT: possible password guessing.")


def mask(word):
    """Hide the middle letters of a word."""

    if len(word) <= 2:
        return "*"

    return word[0] + "*" * (len(word) - 2) + word[-1]


def show_masked():
    """Print the log with masked usernames."""

    for line in LOG.splitlines():
        user = get_field(line, "user")
        masked_user = mask(user)

        new_line = line.replace(
            "user=" + user,
            "user=" + masked_user
        )

        print(new_line)


def show_menu():
    """Print the main menu."""

    print("AUTH LOG ANALYZER")
    print("1. Summary")
    print("2. Search")
    print("3. IP report")
    print("4. Masked log")
    print("q. Quit")


show_menu()

while True:
    choice = input("Choice: ").strip().lower()

    if choice == "1":
        show_summary()

    elif choice == "2":
        keyword = input("Keyword: ").strip()
        search(keyword)

    elif choice == "3":
        ip = input("IP: ").strip()
        ip_report(ip)

    elif choice == "4":
        show_masked()

    elif choice == "q":
        print("Bye.")
        break

    else:
        print("Unknown choice.")