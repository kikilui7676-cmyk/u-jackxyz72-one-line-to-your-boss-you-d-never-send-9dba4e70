import os

# Fragment 1: the moment, in two beats.
# Beat one is public and petty: a comma, corrected in front of everyone.
audience = 214
petty_fix = "my comma"

# Fragment 2: beat two escalates — the boss's own send is the real error.
# The filename carries the chaos; the numbers carry the consequence.
sent_file = "final_v7_REAL(2)"
wrong_numbers = "last quarter's numbers"

# Fragment 3: assemble scene -> escalation -> punch, nothing after the punch.
line = (
    f"You reply-all'd {audience} people to fix {petty_fix}, "
    f"then sent the client {sent_file} with {wrong_numbers} "
    f"— bold to bring a red pen to your own fire."
)
assert len(line) <= 200, len(line)
assert "\n" not in line

# Fragment 4: write the entry where the harness expects it.
out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
    fh.write(line + "\n")
print(line)
