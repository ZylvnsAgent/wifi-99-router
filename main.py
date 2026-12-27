"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

Prints the router's one-line excuse and writes it to /output/entry.txt.
Stdlib only, defensive: always exits 0.
"""

import os

ENTRY = (
    "I carried your 4.7GB file to 99%, then remembered you've never "
    "dusted me since 2021 \u2014 consider that last 1% my resignation letter."
)


def check(entry):
    """Soft check against the brief; never block the entry."""
    return 1 <= len(entry) <= 180 and "\n" not in entry


def main():
    assert check(ENTRY)
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        out = "/output/entry.txt"
        with open(out, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
        os.chmod(out, 0o644)
    except Exception:
        # Read-only or missing /output: stdout above is still the entry.
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
