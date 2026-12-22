import os
from pathlib import Path

TEXT = (
    "Still got your height marks in pencil on the garage door, 7 through 16. "
    "Painted around every one Saturday. "
    "Everything else can look new."
)


def main() -> None:
    if "\n" in TEXT or "\r" in TEXT:
        raise ValueError("Entry must be a single line.")
    if len(TEXT) > 160:
        raise ValueError("Entry exceeds 160 characters.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
