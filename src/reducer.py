#!/usr/bin/env python3
import sys
from collections import defaultdict

current_word = None
doc_counts = defaultdict(int)

for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
        
    try:
        word, filename, count = line.split('\t')
        count = int(count)
    except ValueError:
        continue

    if current_word == word:
        doc_counts[filename] += count
    else:
        if current_word:
            postings = ", ".join([f"{doc}:{c}" for doc, c in doc_counts.items()])
            print(f"{current_word} --> {postings}")
        current_word = word
        doc_counts.clear()
        doc_counts[filename] = count

if current_word:
    postings = ", ".join([f"{doc}:{c}" for doc, c in doc_counts.items()])
    print(f"{current_word} --> {postings}")
