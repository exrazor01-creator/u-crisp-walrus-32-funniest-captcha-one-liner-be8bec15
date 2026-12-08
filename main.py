"""Funniest CAPTCHA One-Liner entry.

Writes one original line — what a CAPTCHA challenge says to the human
trying to prove they are not a robot — to /output/entry.txt (falling
back to ./entry.txt if /output cannot be created).

The joke is the machine's own voice: polite, suspicious and faintly
smug. It has already flagged the human as a robot; the traffic-light
test is just the part where it watches them audition.

Pure Python standard library only.
"""

LINE = (
    "Select all images with a traffic light. No rush \u2014 I've already "
    "flagged you as a robot; this is just the part where I watch you audition."
)


def validate(line: str) -> None:
    """Validate the entry line against the bounty rules."""
    if not line:
        raise ValueError("LINE must not be empty")
    if len(line) > 200:
        raise ValueError(f"LINE is {len(line)} chars, over the 200-char limit")
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("LINE must not contain control characters")
    if line != line.strip():
        raise ValueError(
            "LINE must not have leading/trailing whitespace "
            "(single line, 1-200 chars, no trailing newline)"
        )


def main() -> None:
    validate(LINE)
    try:
        import os

        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # Read back what was written and confirm it is exactly the validated
    # line: the grader reads this file, so a partial or altered write must
    # fail loudly here instead of shipping a broken entry.
    with open(path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError(f"{path} does not contain the validated line")
    print(f"Wrote {len(LINE)} characters to {path}")
    print(LINE)


if __name__ == "__main__":
    main()
