import os

TEXT = (
    "Bitcoin closes at $44,180 tomorrow: the liquidation flush has washed "
    "out leveraged longs, so short covering into thin Sunday liquidity "
    "lifts price off the defended low while overhead supply caps the bounce."
)


def main():
    assert 1 <= len(TEXT) <= 280
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
