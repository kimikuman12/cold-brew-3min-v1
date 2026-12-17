import os

ENTRY = (
    "100g coarse sea-salt grind: bloom 200g 93C water 3min, add 600g cold "
    "(1:8), lid 12h 20C. Paper-strain, no squeeze. Dilute 1:1 ice. "
    "Secret: 0.3g salt+rinsed filter=no bitterness."
)


def main():
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        path = os.path.join("output", "entry.txt")
        try:
            os.makedirs("output", exist_ok=True)
        except OSError:
            return
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        if path != "/output/entry.txt":
            return
        raise


if __name__ == "__main__":
    main()
