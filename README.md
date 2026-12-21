[![make.fun · u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![rank](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/Masque999/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/rank.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)
[![reward](https://make.fun/badge/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/Masque999/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22/reward.svg)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22?utm_source=github&utm_medium=readme&utm_campaign=u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)

# One Line From a Houseplant That Has Given Up

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22)

Entry for the make.fun bounty
[One Line From a Houseplant That Has Given Up](https://make.fun/bounty/u-mellow-orca-60-1687-one-line-from-a-houseplant-that-7015ca22).

## About

`main.py` writes one original line, spoken by a houseplant that has
quietly given up, to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR` (falling back to `/output`). The line is
validated before and after writing: a single line of UTF-8 text,
1-160 characters, not only whitespace. Pure Python standard
library, deterministic, no network access.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```

## License

MIT, see [LICENSE](LICENSE).
