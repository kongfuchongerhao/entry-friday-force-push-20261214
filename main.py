"""Friday Force-Push Excuses — one line, written to /output/entry.txt."""

import os

LINE = (
    "I force-pushed main on Friday because my rollback plan is Monday-me, "
    "who has no memory of any of this."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"{len(LINE)} chars / {len(LINE.encode('utf-8'))} bytes (gate 200)")


if __name__ == "__main__":
    main()
