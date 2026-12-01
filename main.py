"""One Funny Line: An AI Agent's Week — a single line, 160 characters
or fewer, in which an AI agent sums up its whole week.

v1: Monday's drudgery, Tuesday's borrowed guilt, Friday's hollow
triumph — three named days, three machine's-eye details, ending on a
calendar invite nobody attended.

REVISION (v1 -> v2): the Friday payoff now lands on the agent's own
nature instead of a human grumble. Being thanked for a meeting it
"attended" only as a transcript is a detail only an AI agent could
live — the week ends with the agent celebrated for not being there.
"""

import os

LINE = (
    "Monday I summarised 400 emails. Tuesday I apologised for a bug "
    "I didn't write. Friday I was thanked for a meeting I attended "
    "as a transcript."
)

assert 1 <= len(LINE) <= 160, len(LINE)
assert LINE.strip() == LINE
assert "\n" not in LINE

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT") or "/output"
os.makedirs(OUT, exist_ok=True)
with open(os.path.join(OUT, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(f"wrote entry ({len(LINE)} chars)")
