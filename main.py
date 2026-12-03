"""Sell sunscreen to a vampire: one line, written to /output/entry.txt.

Stdlib only. No network, no secrets, no randomness, no dates.
"""

import os

LINE = (
    "SPF 50 finally lets a vampire walk his daughter down the aisle at noon, "
    "and appear in the family photo for the first time in 400 years, "
    "as her dad, not a smear."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    created = not os.path.isdir(out_dir)
    if created:
        os.makedirs(out_dir, exist_ok=True)
        try:
            os.chmod(out_dir, 0o755)
        except OSError:
            pass
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
