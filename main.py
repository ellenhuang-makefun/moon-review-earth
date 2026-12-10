import os
ENTRY = "I keep Earth's tilt at 23.5 degrees "
ENTRY += "so the seasons behave; "
ENTRY += "you still blame me "
ENTRY += "for every bad mood."
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(ENTRY + "\n")
print(ENTRY)
