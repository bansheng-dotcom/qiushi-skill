# 题集冻结与修订纪律

## 已冻结文件

`evals/benchmark/FROZEN.sha256` 记录以下文件的 sha256：

- `questions.jsonl`：**51 题**（48 道场景题 = 24 个场景 × 2，另 3 道边界题 Q6/Q9/Q10）
- `trigger_cases.jsonl`：40 条单句触发正/负例
- `trigger_dialogue_cases.jsonl`：12 条长对话触发例（6 正 / 6 负）

## 规则

1. **冻结后禁止改题或改 expected**（`must_have_groups`、`forbidden_phrases` 同属 expected）；`evals/check.py` 会校验 sha256，改动即失败。
2. 跑测中发现更优的问法、补充项或更好的评分点，**只记入 `pending_revisions.md`**，不直接改题库；下一版冻结前统一修订并保留旧版本分数。
3. 新旧版本分数分栏报告，不合并不覆盖。
4. 校验命令：

```bash
python evals/check.py        # 含冻结校验 + 24 场景 × 2 覆盖校验
```

5. 运行评测前先确认冻结通过；跑完后答案与盲评文件只追加、不改题。
