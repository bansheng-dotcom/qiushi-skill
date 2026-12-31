---
protocol_id: feedback
title: 反馈与决策日志
triggers: [上次那个建议, 结果出来了, 复盘一下, 我照做了]
priority: 70
load_when: 用户带着上次建议的结果回来 / 要做复盘 / 提交反馈
---

## 契约

- 用途：把「建议 → 结果」写成可回查的日志，让下一次判断更准。
- 触发：见 frontmatter triggers。
- 输入证据：上次的决策 ID、执行了什么、结果如何。
- 步骤：找上次决策 → 记结果 → 拆根因 → 写回 `reviews.jsonl`。
- 失败条件：只安慰不拆因；或复盘完没写回档案。

# 反馈与决策日志：建议之后有下文

## 一、决策日志（写）

每一条决策在 `decisions.jsonl` 记 7 个字段：

| 字段 | 说明 |
|---|---|
| `id` | `D-YYYYMMDD-NNN`（脚本自动生成） |
| `date` | 决策日期 |
| `question` | 当时的决策问题 |
| `verdict` | 四档判决 |
| `assumption` | 关键假设 |
| `action` | 采取的动作 |
| `review_date` | 约定回看日期（YYYY-MM-DD） |

## 二、复盘（写）

用户带着结果回来 → 按模板复盘 → 追加到 `reviews.jsonl`：

- `outcome`：实际发生了什么（事实，不带评价）；
- `root_cause`：根因（做对了什么 / 主要失误 / 认知偏差）；
- `next`：下一步要做的一件事；
- `decision_id`：关联上面的日志。

## 三、复盘模板（五步）

1. 做对了什么
2. 主要失误是什么
3. 根因（事实层 / 判断层 / 执行层）
4. 下一步
5. 机制固化（怎么保证下次不再犯）

## 四、命令

```bash
python scripts/qiushi.py decision add --question "..." --verdict "..." --action "..." --review-date 2026-01-15
python scripts/qiushi.py decision list --top 5
python scripts/qiushi.py review add --decision-id D-20260101-001 --outcome "..." --root-cause "..." --next "..."
python scripts/qiushi.py review list --top 5
```
