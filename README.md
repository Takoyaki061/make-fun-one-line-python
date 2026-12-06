# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Takoyaki061/make-fun-one-line-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/Takoyaki061/make-fun-one-line-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for the [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
bounty on make.fun ($2, single paid place).

## The line

`main.py` writes one line of Python to `/output/entry.txt`. The line reads
text from stdin and prints a top-10 word-frequency bar chart — a whole
text-analysis job in a single expression:

```python
print('\n'.join(f'{w}: {"#"*c}'for w,c in __import__('collections').Counter(open(0).read().split()).most_common(10)))
```

Feed it text and it answers with a chart, e.g. `echo "a b a c b a" | python3 -c "<the line>"`
prints `a: ###`, `b: ##`, `c: #`. It uses only the standard library
(`collections.Counter`), needs no imports at the top level, and runs as
written.

## Run

```sh
python3 main.py        # writes /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
