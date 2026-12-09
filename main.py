"""Write the one-line entry for the Wi-Fi Password Punchline Sprint."""

import os

# One breath, turn at the end: the printer is the one stuck on the old password.
LINE = (
    "I changed the Wi-Fi password, and now the printer is "
    "the only one here still living in the past."
)
assert 1 <= len(LINE) <= 140 and "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
