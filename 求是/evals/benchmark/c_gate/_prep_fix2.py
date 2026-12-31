# -*- coding: utf-8 -*-
"""二轮修复复测：Q01、Q05 用 arms_fix2/<ID>_qiusi.md 对 原 arms/<ID>_src.md 盲化。
输出 blind_fix2/<ID>/{A,B}.md 与 _mapping_fix2.json。"""
import json, random, shutil
from pathlib import Path

D = Path(__file__).resolve().parent
IDS = ["Q01", "Q05"]
BLIND = D / "blind_fix2"
if BLIND.exists():
    shutil.rmtree(BLIND)
BLIND.mkdir()
rng = random.Random(20261231)
mapping = {}
for qid in IDS:
    files = {"qiusi": D / "arms_fix2" / f"{qid}_qiusi.md", "other": D / "arms" / f"{qid}_src.md"}
    order = ["qiusi", "other"]
    rng.shuffle(order)
    (BLIND / qid).mkdir()
    m = {}
    for arm, L in zip(order, ["A", "B"]):
        (BLIND / qid / f"{L}.md").write_text(files[arm].read_text(encoding="utf-8"), encoding="utf-8")
        m[L] = arm
    mapping[qid] = m
(D / "_mapping_fix2.json").write_text(json.dumps(mapping, ensure_ascii=False, indent=1), encoding="utf-8")
print("fix2 pairs:", len(IDS), mapping)
