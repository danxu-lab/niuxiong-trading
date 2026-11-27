<div align="center">
  <img src="docs/assets/hero.svg" alt="niuxiong-trading" width="100%" />

# niuxiong-trading

**Turn “Should I buy this stock?” into a testable trading plan with triggers, invalidation, and risk controls.**

A Codex skill for conservative Stan Weinstein-style stage analysis, focused on China A-shares.

[![GitHub stars](https://img.shields.io/github/stars/danxu-lab/niuxiong-trading?style=flat-square&logo=github)](https://github.com/danxu-lab/niuxiong-trading/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat-square)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3.9%2B-blue?style=flat-square&logo=python)](https://www.python.org/)

[Quick start](#quick-start) · [What it returns](#what-it-returns) · [Chinese README](README.md)
</div>

> [!IMPORTANT]
> This project is for research and education only. It is not investment advice. Public market-data endpoints may be delayed, unavailable, or incomplete; always verify timestamps and price levels independently.

## Why this exists

Generic AI stock answers often mix news, valuation, and indicators without defining when to act or when the thesis is wrong. This skill enforces a decision order:

```text
Market regime → Sector strength → Stock stage → Entry trigger → Invalidation → Position risk
```

Its job is not to predict the next move. Its job is to turn an idea into a conditional, risk-defined plan—or explicitly say **no trade**.

## Quick start

```bash
git clone https://github.com/danxu-lab/niuxiong-trading.git ~/.codex/skills/niuxiong-trading
```

Start a new Codex session and ask:

```text
Use the niuxiong-trading skill to analyze A-share 300502. Give me its stage,
entry triggers, sell conditions, short-term stop, and hard invalidation level.
```

Optional market-data scripts:

```bash
cd ~/.codex/skills/niuxiong-trading
python3 -m pip install -r requirements.txt
python3 scripts/analyze_weinstein_codes.py 300502 600519
```

## What it returns

- Market, sector, and stock stage classification
- Current price versus the 30-week moving average and its slope
- Aggressive, standard, and conservative entry triggers
- Sell/reduce conditions, a short-term stop, and hard invalidation
- Relative strength, volume, overhead resistance, and the largest risk
- Data timestamp, benchmark, source, and actual screening universe

See the [sample decision memo](examples/sample-analysis.md). It demonstrates the output structure only and is not a current market call.

## Included tools

| File | Purpose |
|---|---|
| `SKILL.md` | Codex workflow and response contract |
| `references/strategy-framework.md` | Stage analysis, risk rules, and scoring framework |
| `scripts/analyze_weinstein_codes.py` | Technical-data summary for one or more six-digit A-share codes |
| `scripts/screen_weinstein_a.py` | Candidate screening against CSI 300 relative strength |

The scripts use public Yahoo Finance and Eastmoney endpoints. These are not guaranteed SDKs. The screener exposes an `universe` field; `fallback_strong_theme_pool` must never be described as a full-market scan.

## Boundaries

- No guaranteed price predictions
- No precise levels from stale or missing data
- No broker connection or automated execution
- No “cheap stock” recommendation when the chart remains in Stage 4
- No claim of full-market coverage when only a fallback pool was scanned

## Contributing

Bug reports, reproducible data-source failures, documentation improvements, and market adapters are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

If the project helps you make a more disciplined decision, consider giving it a **Star** so more people can discover it.

## License

MIT. The project is inspired by Stan Weinstein's stage-analysis concepts but does not reproduce copyrighted book text.
