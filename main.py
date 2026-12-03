#!/usr/bin/env python3
import os
LINE = ("I board the last train with half an umbrella, the platform lights "
        "already wiping the night off the windows, the carriage holding me "
        "like a held breath.")
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
