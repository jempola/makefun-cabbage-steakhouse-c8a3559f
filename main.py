"""Write the one-line 3-ingredient recipe entry to /output/entry.txt."""

import os

LINE = (
    "1 cabbage, 50g butter, 30g Parmesan: sear core-on wedges 5 min a side "
    "till deep mahogany, baste in foaming butter, snow Parmesan; "
    "smoky-sweet, steakhouse-rich."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line must be 1-160 chars, got {len(LINE)}"
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
