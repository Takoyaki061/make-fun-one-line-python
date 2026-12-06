"""Best One Line of Python — make.fun bounty entry.

Writes a single line of Python to /output/entry.txt: a one-liner that
reads text from stdin and prints a top-10 word-frequency bar chart.
Standard library only.

Revision after local grade (kit check passed entrypoint/license/snapshot):
tightened the line from 133 to 116 chars — `open(0)` reads stdin directly,
dropping the `__import__('sys')` call, with identical output.
"""

import os

LINE = '''print('\\n'.join(f'{w}: {"#"*c}'for w,c in __import__('collections').Counter(open(0).read().split()).most_common(10)))'''

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
