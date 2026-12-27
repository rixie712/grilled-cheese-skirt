import os

# Cookable in one line: buttered sourdough, two cheeses, low and
# slow, and the grated-cheese skirt rolled around the crust.
LINE = "Butter sourdough, layer sharp cheddar and Gruyere, cook low and slow, then sprinkle grated cheese in the pan and roll the crust through its crispy cheese skirt."
LINE = " ".join(LINE.split())
assert LINE and len(LINE) <= 200, len(LINE)
assert LINE.isascii() and LINE.isprintable()
assert LINE == LINE.strip() and "  " not in LINE
assert LINE.endswith("skirt."), "the cheese skirt is the trick"
payload = LINE.strip() + "\n"
assert payload.count("\n") == 1
os.makedirs("/output", exist_ok=True)
tmp_path = "/output/.entry.txt.tmp"
with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(payload)
os.replace(tmp_path, "/output/entry.txt")
with open("/output/entry.txt", "rb") as f:
    assert f.read() == payload.encode("utf-8")
