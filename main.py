"""Worst advice ever actually followed."""

ENTRY = (
    "'Just wing the presentation'—I did, and my slides "
    "became modern art while my boss became a historian."
)


CHAR_LIMIT = 140


def validate(entry: str) -> str:
    if len(entry) > CHAR_LIMIT:
        raise SystemExit(f"confession too long: {len(entry)}/{CHAR_LIMIT} chars")
    if "\n" in entry:
        raise SystemExit("one line only")
    return entry


def main() -> None:
    import os
    from pathlib import Path

    out = Path(os.getenv("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(validate(ENTRY) + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
