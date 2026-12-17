import os
from pathlib import Path

ENTRY = "Sorry boss, woke up two hours late: my toddler put my phone in the freezer, so my alarm froze. I'm thawed, dressed, sprinting now."

def main():
    assert len(ENTRY.split()) <= 25, "excuse must stay within 25 words"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
