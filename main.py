import os

# Drafting notes
# Core joke: the alarm rang inside the dream.
# Draft one explained too much about waking up.
# Revision: claim I did respond, just wrongly.
# Dream-me hitting snooze mirrors real behaviour.
# "Wrong reality" is the clean final twist.
# I kept the sentence as one flowing excuse.
# The em dash separates setup from defence.
# Trimmed words to fit the tighter limit.
# Tone is sheepish, not defensive.
# Final version lands in a single breath.
# Checked punctuation for spoken timing.
# Design: one line written verbatim.
# Final check: limit assert guards the trim.

ENTRY = "It went off in my dream and dream-me hit snooze, so I did respond — just in the wrong reality."
LIMIT = 140

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
