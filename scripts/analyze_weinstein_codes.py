#!/usr/bin/env python3
import json
import ssl
import sys
import time
import urllib.parse
import urllib.request
from datetime import datetime, timezone

try:
    import certifi
except ImportError:
    certifi = None


EASTMONEY_KLINE_URLS = [
    "https://push2his.eastmoney.com/api/qt/stock/kline/get",
]
SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where() if certifi else None)


def yahoo_symbol(code):
    return f"{code}.SS" if code.startswith(("6", "9")) else f"{code}.SZ"


def get_json(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0",
            "Referer": "https://quote.eastmoney.com/",
            "Accept": "application/json,text/plain,*/*",
        },
    )
    last = None
    for _ in range(3):
        try:
            with urllib.request.urlopen(req, timeout=12, context=SSL_CONTEXT) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as exc:
            last = exc
            time.sleep(0.3)
    raise last


def fetch_chart(symbol, range_, interval):
    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range={range_}&interval={interval}"
    data = get_json(url)
    result = (data.get("chart") or {}).get("result") or []
    if not result:
        return [], {}
    meta = result[0].get("meta") or {}
    q = result[0]["indicators"]["quote"][0]
    ts = result[0].get("timestamp") or []
    rows = []
    for i, t in enumerate(ts):
        close = q["close"][i]
        high = q["high"][i]
        low = q["low"][i]
        open_ = q["open"][i]
        vol = q["volume"][i] or 0
        if close is None or high is None or low is None:
            continue
        rows.append(
            {
                "date": datetime.fromtimestamp(t, tz=timezone.utc).strftime("%Y-%m-%d"),
                "open": float(open_) if open_ is not None else None,
                "high": float(high),
                "low": float(low),
                "close": float(close),
                "volume": float(vol),
            }
        )
    return rows, meta


def eastmoney_secid(code):
    market = "1" if code.startswith(("6", "9")) else "0"
    return f"{market}.{code}"


def fetch_eastmoney_chart(code, klt, beg):
    params = {
        "secid": eastmoney_secid(code),
        "ut": "fa5fd1943c7b386f172d6893dbfba10b",
        "fields1": "f1,f2,f3,f4,f5,f6",
        "fields2": "f51,f52,f53,f54,f55,f56,f57",
        "klt": klt,
        "fqt": 1,
        "beg": beg,
        "end": datetime.now(timezone.utc).strftime("%Y%m%d"),
    }
    last_error = None
    for base_url in EASTMONEY_KLINE_URLS:
        try:
            data = get_json(base_url + "?" + urllib.parse.urlencode(params))
            payload = data.get("data") or {}
            rows = []
            for line in payload.get("klines") or []:
                parts = line.split(",")
                rows.append(
                    {
                        "date": parts[0],
                        "open": float(parts[1]),
                        "close": float(parts[2]),
                        "high": float(parts[3]),
                        "low": float(parts[4]),
                        "volume": float(parts[5]),
                    }
                )
            return rows, {"shortName": payload.get("name") or ""}
        except Exception as exc:
            last_error = exc
    raise last_error


def sma(values, n, end=None):
    end = len(values) if end is None else end
    if end < n:
        return None
    return sum(values[end - n : end]) / n


def pct(a, b):
    return (a / b - 1) * 100 if b else None


def analyze(code):
    symbol = yahoo_symbol(code)
    source = "Yahoo Finance chart API"
    try:
        weekly, meta = fetch_chart(symbol, "2y", "1wk")
        daily, _ = fetch_chart(symbol, "6mo", "1d")
    except Exception:
        source = "Eastmoney kline API"
        weekly, meta = fetch_eastmoney_chart(code, 102, "20240101")
        daily, _ = fetch_eastmoney_chart(code, 101, "20250101")
    wc = [r["close"] for r in weekly]
    dc = [r["close"] for r in daily]
    if len(weekly) < 40 or len(daily) < 30:
        return {"code": code, "error": "insufficient data"}
    ma30 = sma(wc, 30)
    ma30_5 = sma(wc, 30, len(wc) - 5)
    ma10 = sma(wc, 10)
    last = weekly[-1]["close"]
    recent_daily = daily[-20:]
    recent_weekly = weekly[-12:]
    high20d = max(r["high"] for r in recent_daily)
    low10d = min(r["low"] for r in daily[-10:])
    low20d = min(r["low"] for r in recent_daily)
    high12w = max(r["high"] for r in recent_weekly)
    low8w = min(r["low"] for r in weekly[-8:])
    high52w = max(r["high"] for r in weekly[-52:])
    vol10w = sma([r["volume"] for r in weekly], 10)
    vol_ratio = weekly[-1]["volume"] / vol10w if vol10w else None
    return {
        "code": code,
        "source": source,
        "name": meta.get("longName") or meta.get("shortName") or "",
        "price": last,
        "regular_market_price": meta.get("regularMarketPrice"),
        "ma10w": ma10,
        "ma30w": ma30,
        "ma30_slope5_pct": pct(ma30, ma30_5),
        "pct_vs_ma30": pct(last, ma30),
        "high20d": high20d,
        "low10d": low10d,
        "low20d": low20d,
        "high12w": high12w,
        "low8w": low8w,
        "high52w": high52w,
        "drawdown52": pct(last, high52w),
        "vol_ratio_10w": vol_ratio,
        "latest_daily": daily[-5:],
        "latest_weekly": weekly[-8:],
    }


def main():
    codes = sys.argv[1:]
    if not codes:
        print(
            "Usage: python3 scripts/analyze_weinstein_codes.py CODE [CODE ...]",
            file=sys.stderr,
        )
        raise SystemExit(2)
    invalid = [code for code in codes if not (code.isdigit() and len(code) == 6)]
    if invalid:
        print(f"Invalid A-share code(s): {', '.join(invalid)}", file=sys.stderr)
        raise SystemExit(2)
    output = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "results": [analyze(code) for code in codes],
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
