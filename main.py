"""The router's alibi entry for make.fun.

Writes the alibi to /output/entry.txt for the judge.
"""
import os

# 115 characters, in the router's own voice: its alibi for the worst moment.
LINE = "I was rebooting for your own good; the fact it happened mid-interview is purely coincidental, and I have witnesses."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
