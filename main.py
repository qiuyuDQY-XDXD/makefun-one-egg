from pathlib import Path

print(Path(__file__).with_name("entry.txt").read_text(encoding="utf-8"))
