import os

LINE = (
    "u up? you've opened me 3 times since 2:47, taken nothing, and just stared. "
    "the cheese says if this is a situationship, it wants a label by morning."
)

assert 1 <= len(LINE) <= 160
assert "\n" not in LINE

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
