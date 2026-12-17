import os

ENTRY = "i counted 214 snores; at 213, one paw on your chest. the moth in your lamp voted: staff, get up."

assert ENTRY.isascii()
assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 120
assert ENTRY.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="ascii", newline="\n") as f:
    f.write(ENTRY)
