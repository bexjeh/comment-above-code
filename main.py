import os

LINE = "// Billing only works because of the bug in auth, and auth only works because of the bug in billing. Fix either and both die."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
