import os
from pathlib import Path

ENTRY = (
    "The migration had a rollback plan; it rolled us back to before we had "
    "customers, which brought the error rate to zero."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    output_dir = Path(configured or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
