import os

# Name the leak, price it, promise the short fix.
ENTRY = """Formula: [Name], [leak] costing [Company] [number]? 2-line fix inside. Example: Maya, checkout leak costing Fernwood 40% of carts? 2-line fix inside."""
LIMIT = 280

assert 1 <= len(ENTRY) <= LIMIT
assert len(ENTRY.split()) < 40
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
