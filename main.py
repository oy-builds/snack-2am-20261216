import os

ENTRY = """Cold Pizza, Hot Yolk — 5 minutes, one pan, no plate

Exactly 3 ingredients: 1 slice cold leftover pizza, 1 egg, hot sauce.

1. Pizza cheese-up in a dry nonstick skillet, medium heat, lid on, 3 minutes: crust re-crisps, cheese goes molten.
2. Push the slice aside; crack the egg into the pizza's own grease. Fry 90 seconds — white set, yolk runny.
3. Slide the egg onto the pizza, break the yolk over it, shake on hot sauce, eat straight from the pan.

Shattering crust, stretchy cheese, yolk for sauce, vinegar heat cutting the grease. Breakfast and last night, finally agreeing.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
