import os

ENTRY = (
    "Fourth opening at 2 AM: cold glow, bare feet, leftover lasagna "
    "still untouched \u2014 congratulations, you've unlocked my official "
    "update: nothing changed since 1:47."
)


def main():
    # Atomic write via a temp file so /output/entry.txt is never partial.
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
