"""Write the one-line entry to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late: my cat sat on my shoes all night, still claims them "
    "as her rent-free apartment, and her eviction hearing isn't until "
    "after my 9 a.m. meeting."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
