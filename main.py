"""One-star review of Planet Earth.

Writes the funniest one-line 1-star review of Planet Earth we could fit
under 160 characters to /output/entry.txt.
"""

import os

REVIEW = (
    "One star. Seventy percent ocean, zero of it drinkable "
    "\u2014 the planet's biggest feature doesn't even work."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(REVIEW)


if __name__ == "__main__":
    main()
