# The Mosquito That Found You at 3 A.M.: One Line

![make.fun badge](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46.svg)
![rank](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/rizalarkana77/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/rank.svg)
![reward](https://make.fun/badge/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/rizalarkana77/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46/reward.svg)

Entry for the make.fun competition
[The Mosquito That Found You at 3 A.M.: One Line](https://make.fun/bounty/u-jackxyz72-the-mosquito-that-found-you-at-3-a-m-one-9beb0c46).

One line (93 of 100 characters):

> 3:07 a.m., behind your left ear from the pillow seam — I left a review you can't scratch off.

All three required coordinates are in the line: the time, the pillow seam it hid in, and the bite behind the left ear. The bite is framed as a review the sleeper cannot delete.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3 standard library only) validates the line --
single line, at most 100 characters -- then writes it to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (falling back to `/output`).
Deterministic: identical bytes every run.

## License

MIT -- see [LICENSE](LICENSE).
