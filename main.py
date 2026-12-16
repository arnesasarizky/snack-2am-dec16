#!/usr/bin/env python3
"""A three-ingredient 2 a.m. snack recipe, written to /output/entry.txt."""
import os

ENTRY = (
    "2 A.M. Peanut-Chili Ramen (serves 1, 6 minutes). "
    "You need 1 pack instant ramen, 1 tablespoon peanut butter, "
    "and 1 teaspoon chili crisp or hot sauce. "
    "Boil the noodles 2 minutes, save half a cup of the hot noodle "
    "water, then drain. Whisk the peanut butter and chili crisp with "
    "that hot water in your bowl until glossy, toss the noodles "
    "through for 30 seconds until every strand is coated, and skip "
    "the seasoning packet. Eat straight from the bowl, standing up, "
    "like it is a secret: salty, spicy, creamy, three ingredients, "
    "zero dishes worth regretting."
)


def write_entry(text: str) -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


def main() -> None:
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
