import os

TEXT = "Seven days without water, and even the plastic plant is offering me a sip out of pity. Bring water."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
