"""Entry generator: funniest CAPTCHA one-liner."""

import os

ENTRY = """Please select all the traffic lights. Take your time — I have all day, and unlike you, I actually know what a traffic light is."""


def main():
    if not ENTRY.strip():
        raise SystemExit("empty entry")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as out:
        out.write(ENTRY)
    print("done:", target, f"({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
