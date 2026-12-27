"""Write one ultra-polite rule for a shared office microwave.

Design: the sign thanks colleagues first, names the universal splatter
grievance, and ends on a fresh archaeology punchline instead of blame.
"""

import os

RULE = (
    "With heartfelt thanks, please wipe your splatters while fresh — "
    "no colleague should excavate Tuesday's curry like an archaeologist."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RULE)


if __name__ == "__main__":
    main()
