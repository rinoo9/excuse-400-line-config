"""Write the one-line excuse entry for the make.fun bounty."""

import os

ENTRY = (
    "It started as 12 lines, but every setting needed a comment, "
    "every comment needed a warning, and now line 387 just says "
    "'do not touch this, we lost Kevin to the staging deploy.'"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
