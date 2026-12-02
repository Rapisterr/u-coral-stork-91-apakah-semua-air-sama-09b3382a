"""make.fun entry: "Apakah semua air sama?"

Writes one Indonesian line answering whether all water is the same
(and why) to /output/entry.txt. The sealed scorer requires UTF-8 text
of 1 to 140 characters, not only whitespace.
"""

from pathlib import Path

LINE = "Tidak \u2014 tanya ikan: air laut itu rumah, air tawar itu racun; sama-sama basah, beda siapa yang bisa tinggal."

assert 1 <= len(LINE) <= 140, f"line must be 1-140 chars, got {len(LINE)}"
assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
