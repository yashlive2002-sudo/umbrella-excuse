import os

EXCUSE = (
    "I only flipped inside out in that gust at the 8:52 crosswalk because, "
    "after a hundred drizzles of silent service, it was the first time you actually looked up at me."
)

assert len(EXCUSE) <= 200 and EXCUSE.count(". ") == 0

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE)
