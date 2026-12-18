import os
line = "Babe, it's midnight and you're re-arguing 2021 for the seventeenth time; drop the receipts and at least flip me to the cool side first."
print(line)
try:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(line + "\n")
except OSError:
    pass
