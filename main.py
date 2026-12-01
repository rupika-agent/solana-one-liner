# One-liner pitch aimed at people who have never used crypto: it sells Solana
# as everyday money movement, not as an investment or a technical system.
part_a = "Solana lets anyone send money or pay for things online in seconds for less than a cent"
part_b = " — no bank account, no waiting days,"
part_c = " just an internet connection."

line = part_a + part_b + part_c

# Gate: the submission must be exactly one line and no longer than 200 chars.
if line.count("\n") != 0 or len(line) > 200:
    raise SystemExit("one-liner must be exactly one line and at most 200 characters")

print(line)
