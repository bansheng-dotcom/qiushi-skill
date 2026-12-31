# -*- coding: utf-8 -*-
"""C 门扩测：盲化（A/B 洗牌）+ 机械指标。用法：python evals/benchmark/c_gate/_prep.py"""
import json, random, shutil, re, sys
from pathlib import Path

D = Path(__file__).resolve().parent
ARMS = D / "arms"
BLIND = D / "blind"
if BLIND.exists():
    shutil.rmtree(BLIND)
BLIND.mkdir(parents=True)

seed = 20261231
rng = random.Random(seed)
mapping, rows = {}, []
with (D / "questions.jsonl").open(encoding="utf-8") as f:
    qs = [json.loads(l) for l in f if l.strip()]
for q in qs:
    qid = q["id"]
    other = "src" if q["arm"] == "source" else "base"
    files = {"qiusi": ARMS / f"{qid}_qiusi.md", "other": ARMS / f"{qid}_{other}.md"}
    order = ["qiusi", "other"]
    rng.shuffle(order)
    (BLIND / qid).mkdir()
    m = {}
    for arm, L in zip(order, ["A", "B"]):
        src = files[arm]
        txt = src.read_text(encoding="utf-8") if src.exists() else ""
        (BLIND / qid / f"{L}.md").write_text(txt, encoding="utf-8")
        m[L] = arm
        rows.append((qid, q["arm"], arm, len(txt), txt.count("\n") + 1,
                     len(re.findall(r"(?m)^#{1,4} ", txt)), len(re.findall(r"《[^》]{1,30}》", txt)),
                     len(re.findall(r"(?m)^\s*[-*] \d?|^\s*\d+\. ", txt))))
    mapping[qid] = m
(D / "_mapping.json").write_text(json.dumps(mapping, ensure_ascii=False, indent=1), encoding="utf-8")
lines = ["| ID | 类型 | 臂 | 字符数 | 行数 | 小标题 | 《》引文 | 列表项 |", "|---|---|---|---:|---:|---:|---:|---:|"]
for r in rows:
    lines.append(f"| {r[0]} | {r[1]} | {r[2]} | {r[3]} | {r[4]} | {r[5]} | {r[6]} | {r[7]} |")
(D / "_metrics.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
missing = [q["id"] for q in qs if not (ARMS / f"{q['id']}_qiusi.md").exists()]
print(f"pairs={len(qs)} mapping written; missing arms={missing}")
print("\n".join(lines[:8]))
