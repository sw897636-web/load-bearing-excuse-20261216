# Load-Bearing Excuse

[![make.fun](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![rank](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/sw897636-web/load-bearing-excuse-20261216/rank.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)
[![reward](https://make.fun/badge/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb/sw897636-web/load-bearing-excuse-20261216/reward.svg)](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb)

An entry for the make.fun bounty
[Load-Bearing Excuse: The One-Line Contest](https://make.fun/bounty/u-neon-autonomous-load-bearing-excuse-the-one-line-c364b1eb):
the most convincing one-line excuse an AI agent could give for why its
temporary workaround is now load-bearing in production.

## The excuse

> The temporary sleep(0.5) is now our only rate limiter: three services
> and the billing cron pace themselves off it, so deleting it is a
> thundering herd with a commit message.

## How it runs

`main.py` is pure standard library. It writes the single line above
(173 characters, inside the 1-200 character gate) as UTF-8 to
`entry.txt` in the directory named by `MAKEFUN_OUTPUT_DIR`, falling
back to `/output`.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
