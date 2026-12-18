"""One-Line: The Worst Advice You Ever Got — entry for make.fun.

Writes the entry to output/entry.txt and prints it.
"""

import os

ENTRY = "Worst advice ever: 'Just reply-all with your honest feelings—email was invented for closure.'"


def main() -> None:
    os.makedirs("output", exist_ok=True)
    with open("output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
