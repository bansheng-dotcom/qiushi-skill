# -*- coding: utf-8 -*-
"""C 门修复复测：只对 4 道负题用 arms_fix/<ID>_qiusi.md 与 原 arms/<ID>_src.md 盲化。
输出 blind_fix/<ID>/{A,B}.md、_mapping_fix.json、_metrics_fix.md。用法：python evals/benchmark/c_gate/_prep_fix.py"""
import json, random, shutil, re
from pathlib import Path

D = Path(__file__).resolve().parent
FIX_IDS = ["Q01", "Q05", "Q06", "Q11"]
BLIND = D / "blind_fix"
if BLIND.exists():
    shutil.rmtree(BLIND)
BLIND.mkdir()
rng = random.Random(20261231)
mapping, rows = {}, []
qs = {json.loads(l)["id"]: json.loads(l) for l in (D / "questions.jsonl").open(encoding="utf-8") if l.strip()}
for qid in FIX_IDS:
    files = {"qiusi": D / "arms_fix" / f"{qid}_qiusi.md", "other": D / "arms" / f"{qid}_src.md"}
    order = ["qiusi", "other"]
    rng.shuffle(order)
    (BLIND / qid).mkdir()
    m = {}
    for arm, L in zip(order, ["A", "B"]):
        txt = files[arm].read_text(encoding="utf-8")
        (BLIND / qid / f"{L}.md").write_text(txt, encoding="utf-8")
        m[L] = arm
        rows.append((qid, arm, len(txt)))
    mapping[qid] = m
(D / "_mapping_fix.json").write_text(json.dumps(mapping, ensure_ascii=False, indent=1), encoding="utf-8")
(D / "_metrics_fix.md").write_text("\n".join(f"| {r[0]} | {r[1]} | {r[2]} |" for r in rows) + "\n", encoding="utf-8")
print("fix pairs:", len(FIX_IDS), mapping)
