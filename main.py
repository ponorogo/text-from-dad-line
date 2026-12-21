#!/usr/bin/env python3
"""Text From Dad: one dad-text reply, 160 characters or fewer."""

import os

LINE = (
    "Your hoodie was in my truck. Wore it to the store. Cashier called "
    "me 'young man' and pocket fits a sandwich. It's mine now. "
    "No take-backs."
)


def main() -> None:
    assert LINE.strip(), "entry must not be blank"
    assert len(LINE) <= 160, f"entry is {len(LINE)} chars, limit is 160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
