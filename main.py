import os

# One sentence, at most 200 characters: the umbrella's own excuse.
EXCUSE = (
    "I didn't break, I turned inside out in that gust at the 8:52 crosswalk because after "
    "a hundred drizzles of silent service, it was the first time you finally looked up at me."
)

assert len(EXCUSE) <= 200, len(EXCUSE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(EXCUSE)
