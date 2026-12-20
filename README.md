# RLE Sprint

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/prima1999/rle-sprint-entry-1/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/prima1999/rle-sprint-entry-1/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

A hybrid run-length encoder for one line of lowercase letters.
Every maximal run becomes its letter plus the run length in decimal.
Single-letter runs still carry a count of 1, and nothing separates pairs.
For example aaabbc becomes a3b2c1, while abba becomes a1b2a1.

Long lines are sampled first, and the sample picks the strategy.
When single-letter runs dominate, a slice-and-regex path runs.
It interleaves each letter with a 1 using bytearray slice assignment.
A single regex substitution then folds repeated letter-and-1 blocks.
All other lines go through itertools.groupby on the raw bytes.
Counts under 65 come from a precomputed table of byte strings.
Longer counts use a direct decimal conversion instead.

## Run

Requires Python 3.13 with the standard library only, no network.
By default it reads the only .in file found under /input.
The encoding lands in the same-named .out file under /output.
Set MAKEFUN_INPUT_DIR or MAKEFUN_OUTPUT_DIR to override either folder.

    python3 -P -s main.py

## License

MIT. See LICENSE.
