---
protocol_id: continuity
title: 连续性档案
triggers: [接着上次, 我的档案, 复盘, 进度, 之前说过, 你还记得吗]
priority: 96
load_when: 跨会话指导 / 用户说「接着上次」/ 复盘 / 要基于用户本人情况给建议
---

## 契约

- 用途：让建议基于用户本人的目标、约束、真实结果与历史判断，不是每次重新问一遍。
- 触发：见 frontmatter triggers。
- 输入证据：历史档案（用户档案 / 决策日志 / 复盘 / 训练状态）。
- 步骤：读档案 → 摘要 → 基于档案回答 →（有结果时）写回档案。
- 失败条件：没读档案却说「我记得」；把甲的档案用给乙；写入失败却说已保存。

# 连续性档案：先读，再答，最后写回

## 数据位置

- 根目录：环境变量 `QIUSHI_FLOW_ROOT`，未设置时用 `%USERPROFILE%\.qiushi-flow`（`~/.qiushi-flow`）。
- 文件：

| 文件 | 内容 |
|---|---|
| `user.json` | 用户档案：目标 / 优势 / 约束 / 偏好 / 当前阶段 |
| `decisions.jsonl` | 决策日志（追加写，一条一行） |
| `reviews.jsonl` | 复盘记录（追加写） |
| `state.json` | 当前状态（阶段 / 最近一次决策 / 最近复盘） |
| `training.json` | 训练进度（级别 / 当前周 / 已完成周） |
| `conversations/YYYY-MM-DD.md` | 会话记录（用户说「别记」就不写） |

## 三步走

```bash
python scripts/qiushi.py context                      # 读：打印档案摘要 + 最近决策/复盘 + 训练进度
python scripts/qiushi.py profile set --goal "..." --constraints "..." --preference "..."
python scripts/qiushi.py decision add --question "..." --verdict "有条件可行" --action "..." --assumption "..." --review-date 2026-01-15
python scripts/qiushi.py review add --decision-id D-20260101-001 --outcome "..." --root-cause "..." --next "..."
python scripts/qiushi.py train status                 # 训练进度
```

## 规则

1. **先读后答**：用户说「接着上次 / 我的档案」，必须先 `context`；没有记录就直说「这边还没有你的历史记录」。
2. **不编造记忆**：没有档案就说不记得，只问缺失的关键变量。
3. **写入要真**：写入失败就直说没保存。
4. **隐私**：只记必要信息；不记真实姓名 / 联系方式 / 住址等敏感信息（除非用户明确要求）。
5. **用户说别记**：不写任何记录。
6. **文件优先级**：`user.json` 的目标 / 约束优先于临时推测；新证据与旧档案冲突时，写明「按这次新证据调整」。
7. **不串档**：不同用户的档案互不引用。

## 什么时候读、什么时候写

| 场景 | 读 | 写 |
|---|---|---|
| 首次对话 | `context`（没有就空） | `profile set`（用户说了目标/约束就记） |
| 给了判决/建议 | — | `decision add`（记一条决策日志） |
| 用户带回结果 | `context` | `review add` + `decision` 关联 |
| 用户说「别记」 | — | 不写 |
