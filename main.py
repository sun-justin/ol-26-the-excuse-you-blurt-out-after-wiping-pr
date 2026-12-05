#!/usr/bin/env python3
"""Write the one-line excuse entry to /output/entry.txt (stdlib only)."""

import os

ENTRY = "I tested it on staging first. Turns out staging and production were the same database. They aren't anymore."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
