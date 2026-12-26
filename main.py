import os
from pathlib import Path

ENTRY = (
    "Kindly note the minutes, 9:04: Mark took his 14th pot, refilled his "
    "0th, left two drops. Priya chairs now; action item carried daily: "
    "Mark brews, she drinks first."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    read_back = target.read_text(encoding="utf-8")
    assert read_back == ENTRY, "entry.txt read-back mismatch"
    assert 1 <= len(read_back) <= 180, "entry length outside 1-180 gate"


if __name__ == "__main__":
    main()
