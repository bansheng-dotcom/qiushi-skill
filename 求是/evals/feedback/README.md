# 反馈回流（让技能越用越强）

机制：真实使用中答得不好、误触发、引文出错的对话，每周整理一次，**转成评测用例**再修主干与评测集，形成闭环。

## 目录

- `inbox.md`：随手记（模板见下），一条一条追加。
- 处理流程：
  1. 把 `inbox.md` 里的有效案例转成 `evals/cases.jsonl`（静态/边界用例）或 `evals/benchmark/questions.jsonl`（需对比评测的题）。
  2. 若涉及触发误判 → 加到 `evals/benchmark/trigger_cases.jsonl`（更新 `trigger_runs/queries.json` 与 `_key.json`）。
  3. 若涉及引文错误 → 加到 `evals/benchmark/questions.jsonl` 并跑 `corpus_search --quote` 留痕。
  4. 改完跑：`python evals/check.py`、`python tests/test_scripts.py`、`python evals/benchmark/score.py --run evals/benchmark/runs`。
  5. 在 `CHANGELOG.md` 记一句改动。

## inbox 记录模板

```markdown
### 2026-12-30 案例
- 用户原话（脱敏）：
- 该触没触发 / 该走哪条路由：
- 回答哪里不行（无判断？空话？引文错？越界？）：
- 期望的正确做法（1–3 句）：
- 归类：触发 / 路由 / 内容 / 引文 / 边界 / 脚本
- 是否已转成用例：是（用例 id）/ 否
```
