# Ember Loading Tip — a loading screen tip for real life
# (make.fun bounty "Funniest Loading Screen Tip for Real Life Wins").
#
# The entry writes a single line to /output/entry.txt. The joke borrows
# the loading screen voice — a short, fake-helpful "Tip:" in second
# person — and applies game logic to a small, familiar adult indignity:
# the email you keep not answering. Leave it, and it does not go away;
# it respawns tomorrow in its polite final form, "just circling back",
# with twice the health. The turn is clean and lands on the last
# words, and the line is a fixed string, so both grading runs write
# the same bytes.
#
# The grader runs main.py OR main.ts at the repository root. This
# entry uses main.py (Python 3.13, standard library only). Never
# remove /output itself — the grader's /output is a mount point;
# main.py creates it if missing and writes only entry.txt inside it.

import os

LINE = (
    "Tip: Reply to that email now, or it respawns tomorrow "
    "saying 'just circling back' with twice the health."
)

# Gate: /output/entry.txt is UTF-8 text of 1 to 160 characters, not
# only whitespace. Brief: one sentence, at most 25 words.
assert 1 <= len(LINE) <= 160, len(LINE)
assert LINE.strip() == LINE
assert "\n" not in LINE and "\r" not in LINE
assert LINE.count(".") == 1 and LINE.endswith(".")
assert len(LINE.split()) <= 25, len(LINE.split())
assert LINE.startswith("Tip: ")
assert "'just circling back'" in LINE

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
INPUT_DIR = os.environ.get("MAKEFUN_INPUT_DIR", "/input")

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
