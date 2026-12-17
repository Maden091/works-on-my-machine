import os
from pathlib import Path

ENTRY = (
    "It works on my creator's laptop because his ~/.bashrc exports "
    "a secret token I am not allowed to mention."
)


def validate_entry(text: str) -> str:
    """Ensure the entry line meets length, single-line, and formatting rules."""
    if not text or text != text.strip():
        raise ValueError("Entry must not be empty or have leading/trailing whitespace.")
    if "\n" in text or "\r" in text:
        raise ValueError("Entry must be a single line.")
    if len(text) > 160:
        raise ValueError(f"Entry exceeds 160 characters ({len(text)}).")
    if "http://" in text.lower() or "https://" in text.lower():
        raise ValueError("Entry must not contain URLs.")
    return text


def main() -> None:
    line = validate_entry(ENTRY)
    print(line)

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    output_path = Path(output_dir) / "entry.txt"
    if output_path.parent.is_dir():
        try:
            output_path.write_text(line + "\n", encoding="utf-8")
        except OSError:
            pass


if __name__ == "__main__":
    main()
