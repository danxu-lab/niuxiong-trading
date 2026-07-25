#!/usr/bin/env python3
import json
import math
import ssl
import time
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone

try:
    import certifi
except ImportError:
    certifi = None


TODAY = datetime.now(timezone.utc).strftime("%Y%m%d")
LIST_URL = "https://push2.eastmoney.com/api/qt/clist/get"
KLINE_URLS = [
    "https://push2his.eastmoney.com/api/qt/stock/kline/get",
]
YAHOO_URL = "https://query1.finance.yahoo.com/v8/finance/chart/{symbol}?range=2y&interval=1wk"
SSL_CONTEXT = ssl.create_default_context(cafile=certifi.where() if certifi else None)


def get_json(url, timeout=10):
    headers = {
        "User-Agent": "Mozilla/5.0",
        "Referer": "https://quote.eastmoney.com/",
        "Accept": "application/json,text/plain,*/*",
    }
    last_error = None
    for _ in range(3):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout, context=SSL_CONTEXT) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except Exception as exc:
            last_error = exc
            time.sleep(0.25)
    raise last_error


def market_prefix(code):
    if code.startswith(("6", "9")):
        return "1"
    return "0"


def fetch_stock_list():
    params = {
        "pn": 1,
        "pz": 7000,
        "po": 1,
        "np": 1,
        "ut": "bd1d9ddb04089700cf9c27f6f7426281",
        "fltt": 2,
        "invt": 2,
        "fid": "f3",
        "fs": "m:0+t:6,m:0+t:80,m:1+t:2,m:1+t:23",
        "fields": "f12,f14,f2,f3,f6,f20,f100,f115",
    }
    data = get_json(LIST_URL + "?" + urllib.parse.urlencode(params))
    return data["data"]["diff"]


def fallback_watch_pool():
    items = [
        ("000063", "中兴通讯", "通信设备"),
        ("301165", "锐捷网络", "通信设备"),
        ("603118", "共进股份", "通信设备"),
        ("002396", "星网锐捷", "通信设备"),
        ("603803", "瑞斯康达", "通信设备"),
        ("002156", "通富微电", "先进封装"),
        ("603893", "瑞芯微", "半导体"),
        ("002409", "雅克科技", "半导体材料"),
        ("000938", "紫光股份", "AI算力"),
        ("002371", "北方华创", "半导体设备"),
        ("688012", "中微公司", "半导体设备"),
        ("603986", "兆易创新", "存储芯片"),
        ("688347", "华虹公司", "晶圆制造"),
        ("600584", "长电科技", "先进封装"),
        ("002281", "光迅科技", "光通信"),
        ("300308", "中际旭创", "光模块"),
        ("300502", "新易盛", "光模块"),
        ("300394", "天孚通信", "光通信"),
        ("601138", "工业富联", "AI服务器"),
        ("002463", "沪电股份", "PCB"),
        ("300476", "胜宏科技", "PCB"),
        ("600183", "生益科技", "PCB材料"),
        ("002916", "深南电路", "PCB"),
        ("002130", "沃尔核材", "高速连接"),
        ("688256", "寒武纪", "AI芯片"),
        ("300671", "富满微", "芯片"),
        ("688286", "敏芯股份", "传感器"),
        ("600188", "兖矿能源", "煤炭"),
        ("600331", "宏达股份", "有色"),
        ("000975", "山金国际", "贵金属"),
        ("000426", "兴业银锡", "贵金属"),
        ("600988", "赤峰黄金", "贵金属"),
    ]
    return [{"f12": code, "f14": name, "f100": industry} for code, name, industry in items]


def fetch_weekly(secid):
    params = {
        "secid": secid,
        "ut": "fa5fd1943c7b386f172d6893dbfba10b",
        "fields1": "f1,f2,f3,f4,f5,f6",
        "fields2": "f51,f52,f53,f54,f55,f56,f57",
        "klt": 102,
        "fqt": 1,
        "beg": "20240101",
        "end": TODAY,
    }
    last_error = None
    for base_url in KLINE_URLS:
        try:
            data = get_json(base_url + "?" + urllib.parse.urlencode(params))
            break
        except Exception as exc:
            last_error = exc
    else:
        raise last_error
    klines = (data.get("data") or {}).get("klines") or []
    rows = []
    for line in klines:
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
    return rows


def yahoo_symbol(code):
    return f"{code}.SS" if code.startswith(("6", "9")) else f"{code}.SZ"


def fetch_weekly_yahoo(symbol):
    data = get_json(YAHOO_URL.format(symbol=symbol))
    result = (data.get("chart") or {}).get("result") or []
    if not result:
        return []
    quote = result[0]["indicators"]["quote"][0]
    timestamps = result[0].get("timestamp") or []
    rows = []
    for i, ts in enumerate(timestamps):
        try:
            close = quote["close"][i]
            high = quote["high"][i]
            low = quote["low"][i]
            volume = quote["volume"][i] or 0
        except Exception:
            continue
        if close is None or high is None or low is None:
            continue
        rows.append(
            {
                "date": datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d"),
                "close": float(close),
                "high": float(high),
                "low": float(low),
                "volume": float(volume),
            }
        )
    return rows


def sma(values, n, end=None):
    end = len(values) if end is None else end
    if end < n:
        return None
    window = values[end - n : end]
    if len(window) < n:
        return None
    return sum(window) / n


def pct(a, b):
    if not b:
        return None
    return (a / b - 1) * 100


def analyze(stock, index_closes):
    code = stock["f12"]
    name = stock["f14"]
    if name.startswith(("ST", "*ST", "退")):
        return None
    try:
        rows = fetch_weekly_yahoo(yahoo_symbol(code))
    except Exception:
        try:
            rows = fetch_weekly(f"{market_prefix(code)}.{code}")
        except Exception:
            return None
    if len(rows) < 40:
        return None
    closes = [r["close"] for r in rows]
    highs = [r["high"] for r in rows]
    lows = [r["low"] for r in rows]
    vols = [r["volume"] for r in rows]
    close = closes[-1]
    ma30 = sma(closes, 30)
    ma30_5 = sma(closes, 30, len(closes) - 5)
    ma10 = sma(closes, 10)
    vol10 = sma(vols, 10)
    high52 = max(highs[-52:])
    low20 = min(lows[-20:])
    if ma30 is None or ma30_5 is None or ma10 is None:
        return None
    idx13 = pct(index_closes[-1], index_closes[-14])
    idx26 = pct(index_closes[-1], index_closes[-27])
    ret13 = pct(close, closes[-14])
    ret26 = pct(close, closes[-27])
    if None in (idx13, idx26, ret13, ret26):
        return None
    above_ma = pct(close, ma30)
    ma_slope = pct(ma30, ma30_5)
    rs13 = ret13 - idx13
    rs26 = ret26 - idx26
    drawdown = pct(close, high52)
    vol_ratio = vols[-1] / vol10 if vol10 else 0
    # Weinstein-style preference: Stage 2, improving MA, stronger than market,
    # not a deep failure and not absurdly extended above the 30-week MA.
    gates = [
        close > ma30,
        ma_slope > 2,
        rs13 > 5,
        rs26 > 10,
        -25 <= drawdown <= -2,
        5 <= above_ma <= 45,
        close > ma10 * 0.97,
    ]
    if sum(gates) < 6:
        return None
    score = 0
    score += min(20, max(0, ma_slope * 2.5))
    score += min(20, max(0, rs13))
    score += min(20, max(0, rs26 / 1.8))
    score += 15 if close > ma10 else 8
    score += 15 if -18 <= drawdown <= -4 else 8
    score += 10 if 0.8 <= vol_ratio <= 2.5 else 5
    return {
        "code": code,
        "name": name,
        "industry": stock.get("f100") or "",
        "close": close,
        "ma30": ma30,
        "above_ma30_pct": above_ma,
        "ma30_slope_5w_pct": ma_slope,
        "rs13_excess_pct": rs13,
        "rs26_excess_pct": rs26,
        "drawdown_52w_pct": drawdown,
        "ma10": ma10,
        "vol_ratio_10w": vol_ratio,
        "support20": low20,
        "score": score,
    }


def main():
    try:
        index_rows = fetch_weekly_yahoo("000300.SS")
    except Exception:
        index_rows = fetch_weekly("1.000300")
    index_closes = [r["close"] for r in index_rows]
    universe_note = "all_a_share"
    try:
        stocks = fetch_stock_list()
    except Exception:
        stocks = fallback_watch_pool()
        universe_note = "fallback_strong_theme_pool"
    results = []
    with ThreadPoolExecutor(max_workers=24) as pool:
        futures = [pool.submit(analyze, s, index_closes) for s in stocks]
        for fut in as_completed(futures):
            item = fut.result()
            if item:
                results.append(item)
    results.sort(key=lambda x: x["score"], reverse=True)
    output = {
        "generated_at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "sources": ["Eastmoney stock list API", "Yahoo Finance chart API"],
        "benchmark": "000300.SS",
        "universe": universe_note,
        "count": len(results),
        "top": results[:30],
    }
    print(json.dumps(output, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
