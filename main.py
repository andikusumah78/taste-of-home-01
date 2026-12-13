"""Taste of Home entry: writes one home recipe line to /output/entry.txt."""

import os

LINE = (
    "Grandma's perkedel tastes like home because she fries the "
    "shallot-flecked potato cakes twice—once to set, once to "
    "shatter—then hides three in the rice cooker from Grandpa, "
    "who has already had four."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip() == LINE and "\n" not in LINE
    assert "perkedel" in LINE
    assert "twice" in LINE
    assert LINE.count("once to") == 2  # set, then shatter
    assert LINE.endswith("already had four.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
