# Fastest CSV Dedupe Sprint in Node

`main.py` writes a short Node program (`main.mjs` text) to
`/output/entry.txt`. That program deduplicates CSV rows in one pass:
header once unchanged, exact duplicate data rows removed keeping the
first occurrence in original order, a single trailing empty line
ignored, every output line ending in a newline.

Run: `python3 -P -s main.py`
