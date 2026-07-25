# niuxiong-trading

一个面向 Codex 的温斯坦式交易分析 skill。它用市场阶段、行业强弱、30 周均线、相对强度、成交量、阻力与止损纪律，把“这只股票能不能买”转成可验证的决策清单。

> 本项目仅用于研究和教育，不构成投资建议。行情接口可能延迟、中断或返回不完整数据；任何具体价位都应结合数据时间戳复核。

## 能做什么

- 判断市场、行业和个股所处阶段
- 给出激进、标准和保守三类买入触发
- 区分短线止损与趋势失效位
- 检查相对强度、成交量和上方阻力
- 对多个 A 股代码生成技术数据摘要
- 按温斯坦式条件筛选候选股，并明确标注实际筛选范围

## 仓库结构

```text
niuxiong-trading/
├── SKILL.md
├── agents/
│   └── openai.yaml
├── references/
│   └── strategy-framework.md
├── scripts/
│   ├── analyze_weinstein_codes.py
│   └── screen_weinstein_a.py
├── .gitignore
├── LICENSE
├── README.md
└── requirements.txt
```

## 安装

### 方式一：直接克隆到 Codex skills 目录

```bash
git clone https://github.com/danxu-lab/niuxiong-trading.git ~/.codex/skills/niuxiong-trading
```

重新打开 Codex 会话后即可触发。

### 方式二：先克隆，再建立软链接

```bash
git clone https://github.com/danxu-lab/niuxiong-trading.git
ln -s "$(pwd)/niuxiong-trading" ~/.codex/skills/niuxiong-trading
```

这种方式适合本地持续开发。

## 使用示例

可以直接对 Codex 说：

```text
用笑傲牛熊的方法分析 300502，给我阶段、买点、卖点和止损。
```

```text
我持有 600519，成本 1450 元。按 30 周均线和阶段分析判断该持有、减仓还是卖出。
```

```text
筛选一批处于第二阶段、相对沪深 300 更强的 A 股候选，并说明实际覆盖范围。
```

## 脚本

脚本使用 Python 3，并推荐安装 `certifi` 以确保不同系统上的 HTTPS 证书校验一致：

```bash
python3 -m pip install -r requirements.txt
```

分析一个或多个六位 A 股代码：

```bash
python3 scripts/analyze_weinstein_codes.py 300502 600519
```

运行候选筛选：

```bash
python3 scripts/screen_weinstein_a.py
```

数据源为 Yahoo Finance 与东方财富的公开行情接口。它们并非稳定承诺的正式 SDK，遇到网络限制或接口变更时可能失败。批量脚本会输出 `universe` 字段：

- `all_a_share`：成功取得脚本定义的 A 股列表
- `fallback_strong_theme_pool`：仅使用内置主题观察池，不能称为全市场扫描

## 分析原则

1. 先市场，再行业，最后个股。
2. 优先寻找第一阶段向第二阶段突破，或健康的第二阶段延续。
3. 不因“便宜”抄底第四阶段股票。
4. 每个交易判断都必须包含触发条件与失效条件。
5. 没有当前数据时，只给框架判断，不给精确价位。

## 许可

代码与原创说明以 [MIT License](LICENSE) 发布。本项目不包含《笑傲牛熊》或其他受版权保护作品的原文。
