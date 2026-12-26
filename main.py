"""Write the meeting-doze excuse to /output/entry.txt."""

DENIAL = "Sorry, I wasn't asleep"
CAUSE = "I was buffering the Q3 chart and my eyelids installed the update without asking"
LINE = f"{DENIAL}; {CAUSE}."


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
