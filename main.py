import os
# One Line for 2027: Bitcoin and AI — one-line entry, 112 chars.
LINE = "By 31 Dec 2027, fewer than half of publicly tracked Bitcoin-trading agents may beat BTC buy-and-hold after fees."
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
