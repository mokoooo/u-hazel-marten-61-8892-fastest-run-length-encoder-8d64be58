# u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58

[![make.fun · u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/mokoooo/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/mokoooo/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58)

Bounty: https://make.fun/bounty/u-hazel-marten-61-8892-fastest-run-length-encoder-8d64be58

A fast run-length encoder in Python 3.13 (standard library only). It reads
one line of lowercase letters from the single `.in` file in
`$MAKEFUN_INPUT_DIR` (fallback `/input`) and writes the encoding — each
maximal run as the letter followed by its decimal length, count 1 included,
no separators, e.g. `aaabbc` becomes `a3b2c1` — to the matching `.out` file
in `$MAKEFUN_OUTPUT_DIR` (fallback `/output`).

The hot path is a tight loop over the input bytes with inline one-digit
count arithmetic and a small precomputed count table; inputs whose sampled
windows are uniform (very long runs) take a regex run-extraction path.
Correctness was verified against an independent oracle on the public
examples, digit-boundary run lengths, and randomized inputs, and the
algorithm was chosen by benchmarking candidate approaches on synthetic
inputs matching the published test distributions.

## Run it

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
