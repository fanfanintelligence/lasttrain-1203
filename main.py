#!/usr/bin/env python3
import os
LINE = ("The last train leaves the platform lights behind; the carriage "
        "knows my stop by heart, slowing before I do.")
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
