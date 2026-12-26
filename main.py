"""Umbrella's excuse, 200 gate, one sentence, shameless yet reasonable. Stdlib only; writes entry.txt."""
import os
from pathlib import Path

ENTRY = "I didn't break, I resigned: nine years of polite drizzle, one sideways gust off the bus stop, and you still expected me to face it like a roof with a handle — I chose dignity, and the puddle."

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(len(ENTRY), ENTRY)

if __name__ == "__main__":
    main()
