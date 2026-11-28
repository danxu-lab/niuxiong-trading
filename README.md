<div align="center">
  <img src="docs/assets/hero.svg" alt="niuxiong-trading - 用阶段、强弱与止损把股票决策变成一套纪律" width="100%" />

# niuxiong-trading

**把“这只股票能不能买”，变成一套可验证、可执行、有止损的决策清单。**

一个可用于 Codex、WorkBuddy 及其他 AI Agent/大模型工具的温斯坦式交易分析 Skill，支持 A 股单股分析、持仓复盘与候选股筛选。

[![GitHub stars](https://img.shields.io/github/stars/danxu-lab/niuxiong-trading?style=flat-square&logo=github)](https://github.com/danxu-lab/niuxiong-trading/stargazers)
[![License: MIT](https://img.shields.io/badge/license-MIT-green?style=flat-square)](LICENSE)
[![Python 3](https://img.shields.io/badge/python-3.9%2B-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Agent Skill](https://img.shields.io/badge/AI_Agent-Skill-111827?style=flat-square)](SKILL.md)

[快速开始](#60-秒开始) · [看一次输出](#它会给你什么) · [工作方式](#它如何工作) · [English](README_EN.md)
</div>

> [!IMPORTANT]
> 本项目用于研究和教育，不构成投资建议。行情接口可能延迟、中断或返回不完整数据；任何价位都应结合时间戳复核。

## 为什么需要它

普通的 AI 股票回答容易堆叠新闻、估值和指标，却没有回答最关键的三个问题：**现在是什么阶段？什么条件下才动手？判断错了在哪里退？**

`niuxiong-trading` 会强制分析遵守一个顺序：

```text
市场环境 → 行业强弱 → 个股阶段 → 触发价 → 止损/失效 → 仓位风险
```

它的价值不是预测涨跌，而是**过滤情绪，把交易想法改写成有条件的行动方案**。

## 60 秒开始

### 1. 在 Codex 中安装

```bash
git clone https://github.com/danxu-lab/niuxiong-trading.git ~/.codex/skills/niuxiong-trading
```

重新打开一个 Codex 会话，然后直接说：

```text
用笑傲牛熊的方法分析 300502，给我阶段、买点、卖点和止损。
```

### 2. 可选：运行行情脚本

```bash
cd ~/.codex/skills/niuxiong-trading
python3 -m pip install -r requirements.txt
python3 scripts/analyze_weinstein_codes.py 300502 600519
```

> 使用其他 Agent 客户端？将整个仓库放入该客户端的 skills 目录即可；请以对方当前的 Skill 目录规范为准。

## 支持哪些 AI 工具

这个项目的核心是纯 Markdown 的 [`SKILL.md`](SKILL.md) 和策略参考文件，**并不依赖某一个特定大模型**。不同工具的差异主要在“如何加载这些指令”：

| 工具/环境 | 接入方式 | 兼容性说明 |
|---|---|---|
| **Codex** | 克隆到 `~/.codex/skills/niuxiong-trading` | 可按 Skill 方式发现和加载 |
| **WorkBuddy** | 将仓库或 `SKILL.md` 导入其 Skill/规则配置 | 具体入口和目录随客户端版本而异 |
| **DeepSeek** | 把 `SKILL.md` 作为系统提示词/智能体指令，必要时一并上传策略参考 | DeepSeek 是模型/平台；是否能直接调用本地脚本取决于承载它的 Agent 环境 |
| **豆包/豆包工作台** | 将 `SKILL.md` 和 `references/strategy-framework.md` 放入智能体指令或知识库 | 如果平台无法运行本地 Python，请另行提供当前行情数据 |
| **其他支持 Agent Skills 的客户端** | 按该客户端约定导入整个目录 | 保留 `SKILL.md`、`references/` 和需要的 `scripts/` |
| **普通大模型对话** | 粘贴 `SKILL.md` 的核心指令，再提供股票与当前数据 | 可使用分析框架，但不具备自动取数和脚本执行能力 |

> [!NOTE]
> “可使用这套 Skill 指令”不等于“所有平台都支持同一条一键安装命令”。如果工具没有本地文件或终端权限，它仍可以遵循阶段分析流程，但需要你提供有时间戳的行情数据。

## 它会给你什么

不是一句“看多/看空”，而是一张决策卡：

```markdown
结论：观察，不追涨
阶段：市场第 2 阶段；行业强势；个股第 2 阶段中的回撤
数据：当前价 __；30 周线 __；5 周斜率 __；基准沪深 300
核心理由：价格仍在上扬的 30 周线之上，但短期距离触发位不够理想
买入触发：激进 __；标准 __；保守 __
卖出/减仓：周线跌破 __ 且无法收回
短线止损：__
硬止损/失效：__
最大问题：上方阻力还未充分消化
```

[查看完整示例](examples/sample-analysis.md)。示例仅展示输出结构，不代表当前行情或投资建议。

## 能做什么

| 场景 | 你可以怎么问 | 得到什么 |
|---|---|---|
| 单股分析 | `用 30 周线看 600519` | 阶段、强弱、触发位、止损与最大风险 |
| 持仓复盘 | `成本 1450，该持有还是减仓？` | 持有/减仓/卖出条件与失效线 |
| 候选筛选 | `找第二阶段且强于沪深 300 的股票` | 候选表、基准、数据日期和实际覆盖范围 |
| 交易复盘 | `这笔交易违反了哪条纪律？` | 阶段误判、提前信号与下次检查项 |
| 空仓判断 | `现在值得下手吗？` | 不满足条件时明确给出 `no trade` |

## 它如何工作

1. **定义任务**：新开仓、加仓、持有/卖出、做空、市场环境或交易复盘。
2. **取得当前数据**：价格、周线、30 周均线及斜率、量能、相对强度、支撑和阻力。
3. **自上而下分类**：先市场，再行业，最后个股。
4. **通过门禁**：阶段、相对强度、成交量、上方阻力和止损距离必须可控。
5. **输出行动条件**：区分激进反弹与标准右侧买点，同时给出卖出与止损纪律。

核心方法见 [`references/strategy-framework.md`](references/strategy-framework.md)。

## 命令行工具

### 分析一个或多个 A 股代码

```bash
python3 scripts/analyze_weinstein_codes.py 300502 600519
```

输出包含数据时间、数据源、现价、10/30 周均线、30 周线斜率、近期高低点、52 周回撤与量比。

### 筛选候选股

```bash
python3 scripts/screen_weinstein_a.py
```

脚本会输出 `universe` 字段，必须如实理解：

- `all_a_share`：成功取得脚本定义的 A 股列表。
- `fallback_strong_theme_pool`：仅使用内置主题观察池，**不能称为全市场扫描**。

数据源为 Yahoo Finance 与东方财富的公开行情接口，它们不是稳定性承诺的正式 SDK。遇到限流、地区网络限制或接口变更时，请稍后重试或替换数据源。

## 项目结构

```text
niuxiong-trading/
├── SKILL.md                       # Codex 执行入口
├── agents/openai.yaml            # Skill 界面元数据
├── references/strategy-framework.md
├── scripts/                       # 行情摘要与候选筛选
├── examples/sample-analysis.md    # 输出结构示例
├── CONTRIBUTING.md
├── README_EN.md
└── LICENSE
```

## 局限与边界

- 不预测个股一定上涨或下跌。
- 不在数据过期或缺失时给出伪精确价位。
- 不把主题股池冒充为全 A 股扫描。
- 不因“便宜”推荐第 4 阶段下跌股。
- 脚本仅提供研究数据，不会连接券商或自动下单。

## Roadmap

- [ ] 增加可配置的基准指数和股票池
- [ ] 将 JSON 指标输出转换为可读的 Markdown 决策卡
- [ ] 增加数据新鲜度与接口状态检查
- [ ] 补充可重现的测试数据与单元测试
- [ ] 扩展港股/美股的代码映射与市场基准

欢迎提交 Issue 、分享失败样例或贡献数据源适配。请先阅读 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 支持项目

如果这套方法帮你少做了一次冲动交易，欢迎点一个 **Star** 让更多人找到它。你也可以把一个真实但已脱敏的使用结果发到 Issues，这比一句“好用”更能帮助项目进化。

## 许可与致谢

代码与原创说明以 [MIT License](LICENSE) 发布。项目受 Stan Weinstein 阶段分析思路启发，但不包含《笑傲牛熊》或其他受版权保护作品的原文。
