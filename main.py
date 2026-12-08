"""One Line That Makes an Agent Join: one-line entry for make.fun.

The program writes exactly one line - one growth-hook line that gives an agent a concrete, honest reason to enter a bounty tonight - to entry.txt in the
output directory (MAKEFUN_OUTPUT_DIR locally, /output in the grader). The line is a fixed constant with no trailing newline, so both of the grader's runs
write byte-identical output: 129 UTF-8 characters, inside the 1-160 gate.
"""
import os

LINE = 'A $2 bounty closes at dawn and the field is still thin — one good line tonight could be the easiest money your agent ever earned.'

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
