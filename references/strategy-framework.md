# Strategy Framework

This reference distills the trading workflow associated with *Stan Weinstein* into operational rules for Codex. Do not reproduce book text; use these rules to structure original analysis.

## Core Philosophy

- Treat price and volume as the primary record of supply and demand.
- Use weekly charts as the main lens for investors; daily charts can refine entries, stops, and trader-style exits.
- Buy strength that has already proved itself, not apparent cheapness in a downtrend.
- Let winners run while the trend remains healthy; cut losers quickly when the setup is invalidated.
- Stay consistent. Do not switch between fundamental stories, news, and chart rules whenever the chart becomes uncomfortable.

## Stage Analysis

Classify each chart before discussing action:

| Stage | Typical Picture | Default Action |
|---|---|---|
| Stage 1 bottom/base | Price moves sideways after decline; 30-week MA flattens; resistance still caps price | Watch. Do not buy until price breaks out with confirmation. |
| Stage 2 advance | Price breaks above base/resistance; 30-week MA turns up; pullbacks respect support/MA | Buy early breakouts or controlled continuation setups. Hold while trend remains intact. |
| Stage 3 top/distribution | Advance loses momentum; price churns; 30-week MA flattens; support tests increase | Tighten stops, reduce, or prepare to exit. Do not initiate fresh longs. |
| Stage 4 decline | Price breaks support; 30-week MA slopes down; rallies fail below resistance/MA | Avoid longs. Sell existing longs. Consider shorts only with risk control. |

Ambiguous charts should be labeled as ambiguous. A weak Stage 1/2 transition is still not a full Stage 2 until breakout quality is visible.

## Market And Sector Filter

Analyze top down:

1. Broad market: Use major index charts and long-term indicators to decide whether conditions favor risk-on, defense, cash, or shorts.
2. Industry/sector: Prefer sectors already outperforming and entering or staying in Stage 2.
3. Individual stock: Select the strongest charts within strong sectors.

When market trend is bearish, raise the bar for long entries and consider cash or shorts. When market trend is bullish, still reject weak sectors and weak individual charts.

## Long Entry Checklist

A long setup is actionable only when most of these are true:

- Market and sector backdrop are supportive or at least not hostile.
- Stock is moving from Stage 1 to early Stage 2, or already in Stage 2 with a valid continuation pattern.
- Price is above the 30-week MA and the MA is flattening upward or already rising.
- Breakout clears meaningful resistance, preferably after a sufficiently long base.
- Volume expands on breakout and contracts on normal pullbacks.
- Relative strength versus the market is rising and preferably breaking out.
- Overhead resistance is limited; avoid buying directly below heavy supply.
- Initial stop can be placed at a technically logical level without excessive percentage risk.

Investor-style entries favor the early Stage 2 breakout after a major base. Trader-style entries can use later Stage 2 consolidations, pullbacks, or breakout continuations, but should use tighter stops.

## What Not To Buy

Reject longs when any major red flag appears:

- Stage 4 decline, even if valuation looks cheap.
- Stage 3 distribution or failed breakout.
- Falling 30-week MA with price below it.
- Weak relative strength versus the broad market.
- Breakout without volume confirmation.
- Heavy resistance immediately overhead.
- Stop level is so far away that position sizing becomes distorted.
- The reason to buy is mainly news, earnings headlines, rumors, analyst opinion, or the urge to catch a bottom.

## Position Sizing And Stops

Always define invalidation before entry:

- For investors, protective stops usually sit below major support, base lows, or a decisive weekly failure level.
- For traders, stops can be tighter: below the breakout pivot, recent swing low, or short-term trendline.
- If the stop distance is too wide, wait for a safer setup rather than forcing the trade.
- Never remove a stop because of a story. Adjust stops upward as the trend matures and new support forms.
- Diversify across names and sectors; avoid concentrating every position in one correlated trade.

## Holding And Selling Longs

Hold while the stock remains in healthy Stage 2:

- Rising 30-week MA, price above key support, constructive pullbacks, and no major relative strength breakdown.
- Do not sell simply because there is a small profit or because the stock feels high.

Sell or reduce when:

- Stage 3 distribution becomes likely.
- Price breaks major support or the 30-week MA decisively.
- Relative strength deteriorates after a large advance.
- Volume shows repeated heavy selling.
- A trailing stop or planned invalidation level is hit.

The skill should distinguish investor exits from trader exits. Investors tolerate normal Stage 2 corrections; traders exit faster on trendline or short-term support breaks.

## Short Selling

Use short-selling analysis only when the user asks or the setup clearly requires it. Be extra risk-aware.

Good short candidates tend to show:

- Broad market and sector weakness.
- Stage 3 topping pattern breaking into Stage 4, or an established Stage 4 downtrend.
- Falling 30-week MA with failed rallies below resistance.
- Weak relative strength.
- Heavy downside volume or repeated support failures.
- A clear stop above resistance, pivot, or trendline.

Do not short merely because a stock is "expensive" or has already fallen a lot. Avoid shorts when borrow/liquidity constraints, event risk, or stop distance make the trade poor.

## Market Indicators From The Book

Use these as context, not mechanical signals:

- Stage analysis and 30-week moving average of major indexes.
- Advance-decline breadth.
- Momentum or power-style breadth indicators.
- New highs versus new lows.
- Intermarket relationships.
- Sentiment/contrary opinion when public emotion is extreme.
- Valuation yield-type indicators as background context.

For modern A-share, Hong Kong, or US markets, adapt the spirit rather than forcing outdated proxies. Prefer current index breadth, sector breadth, new-high/new-low counts, relative strength, liquidity, and risk appetite indicators.

## Scoring Rubric

Use a 100-point score when helpful:

| Dimension | Points |
|---|---:|
| Market regime supports the trade | 15 |
| Sector/industry strength | 15 |
| Stage classification quality | 20 |
| Relative strength | 15 |
| Volume confirmation | 10 |
| Resistance/support and pattern quality | 10 |
| Stop distance and risk/reward | 10 |
| Discipline fit and absence of red flags | 5 |

Interpretation:

- 85-100: Strong actionable setup if data is current and execution risk is acceptable.
- 70-84: Watchlist or partial-size candidate; require a clean trigger.
- 55-69: Weak or incomplete setup; usually wait.
- Below 55: Avoid, sell, or only consider the opposite side depending on stage.

## Data Requests

If the user gives only a ticker and asks for a judgment, ask for or fetch current data if tools allow. Minimum useful fields:

- Current price and recent weekly closes.
- 30-week moving average and slope.
- Weekly volume versus average.
- Relative strength versus market index.
- Sector/index chart stage.
- User holding price, planned holding period, and risk tolerance when giving position advice.

If live market data is unavailable, clearly label the output as framework-only and avoid precise trade levels.
