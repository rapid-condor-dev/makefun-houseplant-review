"""make.fun entry: Your Houseplant's One-Line Review of You.

Writes the one-line performance review the houseplant would give its
human caretaker, in the plant's own voice — honest about the watering,
the light and the neglect — to /output/entry.txt. Gate: 1-199 chars.

The judge weighs the plant's voice first, then comic timing, then
originality, then economy of words, so the line stays in the plant's
voice throughout: a star rating for the care it actually received,
with the watering remembered the way a password is — only when
something else breaks first.
"""

import os

LINE = "Five stars for sunlight, one star for watering: you remember me like a password \u2014 only when something else breaks first."

assert isinstance(LINE, str) and LINE.strip(), "entry must not be blank"
assert 1 <= len(LINE) <= 199, f"entry length {len(LINE)} out of range 1-199"
assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
os.chmod("/output/entry.txt", 0o644)

print(LINE)
