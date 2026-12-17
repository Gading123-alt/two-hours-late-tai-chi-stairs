import os
from pathlib import Path

ENTRY = (
    "Boss, overslept two hours—sorry. Mr. Patel's tai chi blocks "
    "the stairs; leaving means stepping over six grandmas. "
    "'Don't break the circle.'"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
