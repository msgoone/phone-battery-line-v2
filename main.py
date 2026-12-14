import os

LINE = (
    "I'm at 3% because you used my flashlight for 11 minutes "
    "to find the charger you were sitting on again."
)


def main():
    assert len(LINE.split()) <= 25
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
