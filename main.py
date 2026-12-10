"""Write the one-line entry for the Wi-Fi Password Punchline Sprint."""

import os

# One breath, turn at the end: wanting in means saying the word out loud.
LINE = (
    "I set the Wi-Fi password to 'commitment'—now anyone "
    "who wants in has to say it out loud."
)
assert 1 <= len(LINE) <= 140 and "\n" not in LINE


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
