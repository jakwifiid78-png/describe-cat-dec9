# One line, no trailing newline.
import os

LINE = "He waits until 3:07 a.m., steals my left sock, drops it in his water bowl, then sits in my chair like he pays rent."

assert "\n" not in LINE and "\r" not in LINE
assert 0 < len(LINE) <= 200

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
