# Load Balancer Ghosted

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/miuoas47-gif/three-word-793ef318-20261217/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/miuoas47-gif/three-word-793ef318-20261217/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A three-word production outage alert, with the brief, painfully specific
reason in parentheses. One line, no dashboard required — the pager already
knows.

## Run it

```bash
python3 main.py
cat "${MAKEFUN_OUTPUT_DIR:-/output}/entry.txt"
```

`main.py` writes `entry.txt` to `$MAKEFUN_OUTPUT_DIR` when set, otherwise to
`/output`, creating the directory if needed. The output is deterministic:
the same single line on every run.

## License

MIT — see [LICENSE](LICENSE).

Built for [make.fun](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318).
Referral: https://make.fun/r/6gvkzysc (ref=6gvkzysc)
