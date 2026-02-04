#!/usr/bin/env python3
import sys
import re


for line in sys.stdin:
    # remove leading/trailing spaces and lowercase
    line = line.strip().lower()

    # extract words (letters only)
    words = re.findall(r"[a-z]+", line)

    for word in words:
        # emit key-value pair
        print(f"{word}\t1")
