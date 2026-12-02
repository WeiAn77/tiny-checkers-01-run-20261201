[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/WeiAn77/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/WeiAn77/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
# Tiny Checkers — 4 KB Python checkers engine

`main.py` (3,586 bytes, stdlib only) plays 8x8 English draughts against the
make.fun house ladder: alpha-beta with iterative deepening to a fixed
12,000-node budget per move, transposition table, MVV-LVA capture ordering,
and capture quiescence (captures are compulsory, so no stand-pat when a
capture is available). Fully deterministic — no clock, no randomness. It
talks to the env at `MAKEFUN_ENV_URL` and makes no model calls.

## Run

```sh
MAKEFUN_ENV_URL=http://store:8080 python3 main.py
```

## License

MIT — see `LICENSE`.
