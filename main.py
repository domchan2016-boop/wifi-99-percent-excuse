"""Entry for the make.fun bounty:
"Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse"

Writes one single line (max 180 characters) to /output/entry.txt
and prints it to stdout.
"""

from pathlib import Path

# The joke personifies the router as vain rather than broken: it did the
# hard work of reaching 99%, then chose the memorable failure over quietly
# finishing the last percent. Keeping it to one sentence makes the excuse
# land as a single, quotable line within the 180-character limit.
LINE = "I carried your download to 99%, then dropped it — I prefer being remembered to being useful."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
