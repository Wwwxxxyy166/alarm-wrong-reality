import os

# Drafting notes (kept so the revision trail is visible):
# Draft 1: 'My phone died in the night.' (the stock excuse the brief warns against)
# Draft 2: 'I thought it was the smoke alarm testing itself.' (believable, slightly forced)
# Revision 1: moved the alarm into the dream, so the sleeper technically answered it.
# Revision 2: 'wrong reality' as the last beat keeps it mutterable half asleep.
ENTRY = 'It went off in my dream and dream-me hit snooze, so I did respond — just in the wrong reality.'
LIMIT = 140

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
