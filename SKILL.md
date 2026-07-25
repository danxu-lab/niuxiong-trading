---
name: niuxiong-trading
description: Analyze stocks, indexes, sectors, funds, and short setups with a conservative Stan Weinstein-style process using market stage, the 30-week moving average, relative strength, volume, resistance, triggers, protective stops, position risk, and sell discipline. Use for requests about 笑傲牛熊, 温斯坦, 股票买卖点, 阶段分析, 30周均线, 买点, 卖点, 止损, 相对强度, 做空, 牛熊判断, A股筛选, 持仓复盘, or trading-strategy review.
---

# Niuxiong Trading

## Overview

Turn a trading question into a disciplined Weinstein-style decision memo. Emphasize market stage, sector strength, individual chart stage, relative strength, volume, resistance overhead, stop distance, and whether the setup deserves action now.

Treat every output as a research aid, not financial advice. Require current price and chart data before giving concrete buy, sell, short, or stop levels.

## Quick Workflow

1. Define the user's intent: long entry, add-on buy, hold/sell review, short setup, market regime check, or post-trade review.
2. Gather or fetch the minimum current data: data timestamp, weekly chart, current price, 30-week moving average, MA slope, volume on breakouts/breakdowns, relative strength versus a named broad index, sector/industry trend, nearby support/resistance, and user holding cost if relevant.
3. Read `references/strategy-framework.md` when making an actual trading judgment or building a checklist.
4. Use `scripts/analyze_weinstein_codes.py` when current Yahoo Finance data is reachable and the user supplies one or more A-share codes.
5. Use `scripts/screen_weinstein_a.py` only for screening. Preserve and report its `universe` field; never describe a fallback theme pool as a full-market scan.
6. Classify the market first, then the sector, then the stock. Avoid an isolated stock call without naming the higher-level regime.
7. Return the decision in this order: verdict, stage, current price/30-week MA/slope, actionable trigger, sell/reduce rule, short-term stop, hard invalidation, position risk, largest problem, and missing evidence.

## Decision Rules

Prefer yes/no gates over vague commentary:

- **Long bias**: Favor early Stage 2 breakouts or Stage 2 continuation setups, especially when the sector is strong, relative strength is improving, volume confirms, and resistance overhead is limited.
- **Avoid or sell**: Avoid Stage 3 and Stage 4 longs. Do not average down in Stage 4 just because price looks cheap.
- **Short bias**: Consider shorts only when the market/sector backdrop supports bearish trades and the stock is in Stage 4 or breaking down from Stage 3 with controllable stop risk.
- **No-trade**: Choose no-trade when the stop is too far, volume confirmation is weak, relative strength is poor, or the stock is trapped under heavy resistance.
- **Risk first**: Never recommend a trade without a protective stop or invalidation level. If the stop distance is too large for sane sizing, say the setup is not actionable.

## Output Templates

For a single stock:

```markdown
结论：可买 / 观察 / 不买 / 减仓 / 卖出 / 可做空
阶段：市场 __；行业 __；个股 __
数据：截至 __；当前价 __；30周线 __；5周斜率 __；基准 __
核心理由：__
买入触发：激进 __；标准 __；保守 __
卖出/减仓：__
短线止损：__
硬止损/失效：__
仓位风险：__
最大问题：__
还缺的数据：__
```

For a scan/watchlist:

```markdown
优先级 | 股票 | 行业 | 阶段 | 相对强度 | 量能 | 上方阻力 | 触发价 | 止损 | 备注
```

For a post-trade review:

```markdown
交易类型：买入 / 加仓 / 卖出 / 做空 / 回补
当时阶段判断：__
实际违反的规则：__
本可提前看到的信号：__
下次检查项：__
```

## Style

Be direct and conservative. Distinguish a standard right-side entry from an aggressive rebound trade. Say “no trade” when the evidence is mediocre. Use Chinese when the user asks in Chinese. Prefer compact tables and checklists over long essays.
