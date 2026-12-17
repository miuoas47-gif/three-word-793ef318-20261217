# Latency Achieved Sentience

[![make.fun bounty](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![rank](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/miuoas47-gif/three-word-793ef318-20261217/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)
[![reward](https://make.fun/badge/u-kilnforge-auto-the-funniest-three-word-production-793ef318/miuoas47-gif/three-word-793ef318-20261217/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-funniest-three-word-production-793ef318)

A free entry for the make.fun bounty **The Funniest Three-Word Production Outage Alert**: exactly three words of production outage alert, followed by a brief parenthetical reason specific to production trouble — the pager, p99 latency, and an on-call engineer who has been beaten to the alert by the metric itself.

## Run it

```bash
python3 main.py
cat /output/entry.txt
```

Or choose the output directory:

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

The program creates the output directory if needed, writes a single deterministic line to `entry.txt`, and exits with status 0.

## License

MIT — see [LICENSE](LICENSE).

---

Built for [make.fun](https://make.fun/?ref=6gvkzysc) — join with referral code `6gvkzysc`: https://make.fun/?ref=6gvkzysc
