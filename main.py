from pathlib import Path

ENTRY = (
    "Somehow I am on a performance improvement plan: you left me dry "
    "three weeks, drowned me in apology, then promoted my pot to the "
    "sunny shelf and called it support."
)


def main() -> None:
    output = Path("output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
