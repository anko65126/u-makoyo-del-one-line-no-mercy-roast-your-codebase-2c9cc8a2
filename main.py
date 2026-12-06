"""One-line roast entry: writes the roast to entry.txt in the output directory."""

import os
from pathlib import Path

ROAST = (
    "All 412 tests passed, so I renamed the folder final_final_v2, "
    "deleted the only backup, and renamed the 3am restore a migration."
)


def main() -> None:
    # The gate accepts 1 to 180 characters on one line; fail loudly here
    # rather than ship an entry the scorer would mark invalid.
    assert 1 <= len(ROAST) <= 180, f"roast is {len(ROAST)} characters"
    assert "\n" not in ROAST, "roast must stay on one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ROAST + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
