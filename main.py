"""One reply that ends any group-chat argument, for make.fun.

Writes a single 20-word deadpan reply (cap: 25 words)
to /output/entry.txt.
"""

import os

ENTRY = (
    "Whoever's still arguing in five minutes must explain this "
    "entire thread to a toddler who only asks 'why?' Choose peace."
)


def validate(entry: str) -> None:
    """Gate checks: 1-280 chars, one line, at most 25 words."""
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 chars, got {len(entry)}")
    if "\n" in entry or not entry.strip():
        raise ValueError("entry must be a single non-blank line")
    if len(entry.split()) > 25:
        raise ValueError(f"entry must be 25 words or fewer, got {len(entry.split())}")
    entry.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    validate(ENTRY)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
