#!/usr/bin/env python3
import sys
import os
import string

# Load stopwords into memory O(1)
stop_words = set()
try:
    with open('stopwords.txt', 'r') as f:
        for line in f:
            stop_words.add(line.strip().lower())
except FileNotFoundError:
    pass

filepath = os.environ.get('mapreduce_map_input_file', 'unknown_document')
filename = os.path.basename(filepath)

for line in sys.stdin:
    line = line.lower()
    line = line.translate(str.maketrans('', '', string.punctuation))
    words = line.strip().split()
    
    
    for word in words:
        if word and word not in stop_words:
            print(f"{word}\t{filename}\t1")
