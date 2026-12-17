"""Write the cold brew concentrate recipe (176 of 180 chars) to /output/entry.txt."""

import os

ENTRY = '100g coarse sea-salt-grind coffee + 700g cold filtered water (1:7) + pinch salt; stir 10s, lid, fridge 16h. Paper-filter, never squeeze grounds. Dilute 1:2 water/milk over ice.'


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
