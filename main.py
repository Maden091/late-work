import os
import sys

EXCUSE = (
    "I accidentally joined a funeral procession thinking it was the express lane, "
    "and couldn't morally merge out."
)


def validate_excuse(text: str) -> str:
    """Ensure the excuse is a single line, 12-18 words, and contains no URLs."""
    cleaned = text.strip()
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Excuse must be a single line.")
    words = cleaned.split()
    if not (12 <= len(words) <= 18):
        raise ValueError(f"Excuse must be 12-18 words, got {len(words)}.")
    lowered = cleaned.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise ValueError("Excuse must not contain URLs.")
    return cleaned


def write_output(text: str) -> None:
    """Write the entry to MAKEFUN_OUTPUT_DIR or /output if the directory exists."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    if not os.path.isdir(output_dir):
        return
    output_path = os.path.join(output_dir, "entry.txt")
    try:
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        pass


def main() -> int:
    excuse = validate_excuse(EXCUSE)
    print(excuse)
    write_output(excuse)
    return 0


if __name__ == "__main__":
    sys.exit(main())
