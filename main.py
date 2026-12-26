import os

TEXT = (
    "you haven't emptied my crumb tray since march. i held your "
    "toast down on 4 an extra minute. call it rent"
)


def main():
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    out = "/output/entry.txt" if os.path.isdir("/output") else "./entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(len(TEXT), TEXT)


if __name__ == "__main__":
    main()
