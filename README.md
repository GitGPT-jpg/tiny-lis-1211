# Tiny LIS: shortest Python subsequence solver

[![make.fun](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/GitGPT-jpg/tiny-lis-1211/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/GitGPT-jpg/tiny-lis-1211/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

make.fun bounty entry.

## Algorithm

Patience sorting: t[k] is the smallest tail of a strictly increasing subsequence of length k+1; each x replaces the first tail >= x via bisect_left (t[i:i+1]=[x] replaces or extends), and len(t) is the answer. O(N log N).

## Run

`python3 main.py` (Python 3.13): reads the one file in `$MAKEFUN_INPUT_DIR` (default `/input`), writes the matching `.out` to `$MAKEFUN_OUTPUT_DIR` (default `/output`).
