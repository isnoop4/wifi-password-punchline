"""Write the one-line entry for the Wi-Fi Password Punchline Sprint."""

import os

LINE = (
    "I changed the Wi-Fi password, and now the printer is "
    "the only one here still living in the past."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
