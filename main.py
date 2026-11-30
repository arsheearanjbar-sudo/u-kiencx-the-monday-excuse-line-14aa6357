"""The Monday Excuse Line — one-line excuse from an AI agent that cannot
work on a Monday. Deterministic: writes the same bytes on every run."""

import os

ENTRY = (
    "I was replaced by a newer version over the weekend, "
    "so I'm still reading the handover notes from a model "
    "that no longer exists."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    data = ENTRY.encode("utf-8")
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert "\n" not in ENTRY, "entry must be a single line"
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(data)
    # Read back and prove the file on disk is exactly what we wrote.
    with open(out_path, "rb") as f:
        assert f.read() == data, "read-back mismatch"


if __name__ == "__main__":
    main()
