import os

LINE = "Babe, it's midnight and you're re-arguing 2021 for the seventeenth time; drop the receipts and at least flip me to the cool side first."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(out_dir, exist_ok=True)
path = os.path.join(out_dir, "entry.txt")
with open(path, "w", encoding="utf-8", newline="\n") as f:
    f.write(LINE)
