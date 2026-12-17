import os
from pathlib import Path

ENTRY = (
    "I'm so sorry — I deleted the production database, every last customer; "
    "please let me stay past midnight re-typing them by hand, kettle on, "
    "sleeves rolled up, biscuits out."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
