import os
from pathlib import Path


def main() -> None:
    # Grader contract: write exactly one line to OUT_DIR/entry.txt (default: /output).
    out_dir = Path(os.environ.get("OUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    line = (
        "I'm genuinely impressed by your confidence in this deadline, especially the part where "
        "time is optional and I'm apparently powered by the break-room microwave."
    )
    (out_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
