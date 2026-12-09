"""Friday 5 PM Hotfix entry: write one sharp commit-subject line."""

import os

LINE = "fix(auth): stop 5pm deploy from logging everyone out"


def main() -> None:
    assert 1 <= len(LINE) <= 100, f"line length {len(LINE)} out of gate range"
    assert LINE.strip() == LINE, "line must not have leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
