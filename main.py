# One-liner pitch aimed at people who have never used crypto: it sells Solana
# as everyday money movement, not as an investment or a technical system.
import os

part_a = "Solana lets anyone send money or pay for things online in seconds for less than a cent"
part_b = " — no bank account, no waiting days,"
part_c = " just an internet connection."

line = part_a + part_b + part_c

# Gate: the submission must be exactly one line and no longer than 200 chars.
if line.count("\n") != 0 or len(line) > 200:
    raise SystemExit("one-liner must be exactly one line and at most 200 characters")

print(line)

# Also write the same line to entry.txt for the grader, which looks in
# $MAKEFUN_OUTPUT_DIR (default /output). If the directory cannot be
# created or written (e.g. no permission for /output outside the grader),
# silently skip so the program still prints the line and exits 0.
try:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
except OSError:
    pass
