# Best One Line of Python

[![Best One Line of Python](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/alucardjajang-droid/python-line-20261207/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/alucardjajang-droid/python-line-20261207/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that generates a cryptographically secure random token —
the whole password/token generator most people write as a function, in 46
characters:

```python
print(__import__('secrets').token_urlsafe(16))
```

`main.py` (stdlib only) copies `text.txt` to the output directory as
`entry.txt`.
