import os

ENTRY = "it's me, your mug. empty since 9:04, watching you sip water like a traitor. refill by 3:15 or I tell HR about the 'World's Best Boss' lie"
LIMIT = 159

assert 1 <= len(ENTRY) <= LIMIT
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
