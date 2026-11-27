# Contributing

感谢你帮助 `niuxiong-trading` 变得更可靠、更好用。

## 适合贡献的内容

- 可重现的行情接口错误或数据缺失
- A 股、港股或美股代码/基准映射
- 更稳定且合规的公开数据源适配
- Skill 触发、输出结构和风险提示的改进
- 文档、安装说明、使用示例和翻译
- 不包含未授权行情数据的测试用例

## 提交 Issue

请尽量包含：

1. 你的操作系统和 Python 版本。
2. 执行的完整命令。
3. 完整错误信息（请先删除 Token、Cookie、账号等敏感信息）。
4. 股票代码、时间和期望结果。
5. 输出中的 `generated_at`、`source` 和 `universe` 字段。

## 本地开发

```bash
git clone https://github.com/danxu-lab/niuxiong-trading.git
cd niuxiong-trading
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -r requirements.txt
```

基本检查：

```bash
python3 -m py_compile scripts/*.py
python3 scripts/analyze_weinstein_codes.py 300502
```

如果修改了 `SKILL.md`，请确保：

- YAML frontmatter 中的 `name` 和 `description` 有效。
- `agents/openai.yaml` 与 Skill 的实际能力一致。
- 没有把主题股池描述为全市场扫描。
- 具体交易判断仍要求当前数据、触发条件和失效位。

## Pull Request 原则

- 一个 PR 解决一个明确问题。
- 解释改了什么、为什么改、如何验证。
- 不提交 API Key、Token、Cookie、个人行情数据或大量生成输出。
- 不复制受版权保护书籍的长段原文。
- 金融数据的边界、日期、基准和覆盖范围必须写清楚。

## 行为底线

请就事论事、尊重差异，并把证据和可重现性放在结论前面。任何分析都不应被包装成保证收益的投资建议。
