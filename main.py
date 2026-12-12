import os

LINE = (
    "refactor: merged auth, billing, and the thermostat into one elegant "
    "function; it logs you in, charges you twice, and sets the office to 21°C."
)


def validate(line):
    assert 1 <= len(line) <= 160, "entry must fit the 1-160 character gate"
    assert "\n" not in line.strip(), "entry must stay on one line"
    assert line.strip(), "entry must not be only white space"
    assert len(line.split()) <= 30, "keep it near twenty-five words"
    return line


def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
