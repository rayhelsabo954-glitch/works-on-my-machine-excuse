# Works on My Machine: writes the one-line AI excuse (under the
# 280-character cap) to entry.txt in the output directory.
# Standard library only; no network.
import os

ENTRY = (
    "It works on my machine because my machine has the uncommitted fix, "
    "three secret environment variables, and a Python version from the "
    "future; yours was simply expected to improvise the rest."
)


def main():
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
