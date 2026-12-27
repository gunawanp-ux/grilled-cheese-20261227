"""Mayo Outside, Patience Inside — one sentence, perfect grilled cheese."""

import os

ENTRY = (
    "Spread mayo thin on the outside of two sourdough slices, stack "
    "2 slices of American plus a handful grated cheddar inside, "
    "cook low and slow 3 minutes a side, then rest 1 minute so the "
    "pull sets."
)
LIMIT = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"{len(ENTRY)} chars, limit {LIMIT}"
    assert "\n" not in ENTRY
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(f"({len(ENTRY)}/{LIMIT} characters -> {path})")


if __name__ == "__main__":
    main()
