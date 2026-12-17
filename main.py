"""Writes one cold brew concentrate recipe, inside 180 characters."""

import os

LINE = ("100g coarse coffee (like breadcrumbs) + 600g water in a jar; "
        "stir, cover, steep 14h, filter twice. Dilute 1:1 with cold water or milk. "
        "Secret: a pinch of salt kills bitterness.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
