"""One Line, No Mercy: Roast Your Codebase.

Writes a single roast line (<=180 chars) to /output/entry.txt.
Deterministic: the same line on every run, no input, no network.
"""

import os

ROAST = (
    "Staging is production wearing a fake moustache: last Tuesday a test "
    "email offered 40% off to 12,000 real customers, and three of them "
    "used it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ROAST)
    # The grader reads outputs as another user: make the file we created
    # world-readable. (Never chmod the /output directory itself.)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
