# -*- coding: utf-8 -*-
"""汇总机械分 + 盲评分 → Markdown 表格（供 REPORT.md 引用）。

用法：python evals/benchmark/summarize.py
"""
import os
import re
import sys
import json

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import score as sc  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

SYS_LABEL = {"blended": "blended（融合版）", "baseline_a": "baseline_a（maoxuan-skill）",
             "baseline_b": "baseline_b（mao-zedong-skill-full）"}


def main():
    cases = sc._read_cases()
    mech = sc.run_dir(os.path.join(HERE, "runs"), cases)
    mapping = json.load(open(os.path.join(HERE, "runs", "_mapping.json"), encoding="utf-8"))
    qids = sorted(cases, key=lambda x: int(x[1:]) if x[1:].isdigit() else 0)
    judge = {s: {} for s in SYS_LABEL}
    judged = []
    for qid in qids:
        fp = os.path.join(HERE, "judge", qid + ".json")
        if not os.path.exists(fp):
            continue
        judged.append(qid)
        d = json.load(open(fp, encoding="utf-8"))
        for label, sysname in mapping[qid].items():
            if label in d and isinstance(d[label], dict):
                judge[sysname][qid] = d[label]

    print("## 盲评分数（0–10）\n")
    print("| 组 | " + " | ".join(judged) + " | 均值 | 胜场 |")
    print("|---|" + "---|" * (len(judged) + 2))
    for s in SYS_LABEL:
        vals = [judge[s].get(q, {}).get("total") for q in judged]
        ok = [v for v in vals if v is not None]
        wins = 0
        for q in judged:
            d = json.load(open(os.path.join(HERE, "judge", q + ".json"), encoding="utf-8"))
            if mapping[q].get(d.get("winner")) == s:
                wins += 1
        print(f"| {SYS_LABEL[s]} | " + " | ".join(str(v) if v is not None else "-" for v in vals)
              + f" | {sum(ok)/len(ok):.2f} | {wins} |" if ok else "-")

    print("\n## 机械分与环境指标\n")
    print("| 组 | " + " | ".join(qids) + " | 均值 |")
    print("|---|" + "---|" * (len(qids) + 1))
    for s in SYS_LABEL:
        vals = [mech[s][q]["score"] if q in mech.get(s, {}) else None for q in qids]
        ok = [v for v in vals if v is not None]
        print(f"| {SYS_LABEL[s]} | " + " | ".join(f"{v:.2f}" if v is not None else "-" for v in vals)
              + f" | {sum(ok)/len(ok):.2f} |" if ok else "-")

    print("\n## 机械指标明细（判断=矛盾/结论/动作/失效/假设，引文=可核/总）\n")
    print("| 组 | 题 | 字数 | 必含 | 五标志 | 引文核 | 空话 |")
    print("|---|---|---|---|---|---|---|")
    for s in SYS_LABEL:
        for q in qids:
            if q not in mech.get(s, {}):
                continue
            d = mech[s][q]
            flags = "".join(k[0] if d[k] else "·" for k in ("main_contradiction", "verdict", "action", "failure", "assumption"))
            print(f"| {s} | {q} | {d['chars']} | {d['must_hit']}/{d['must_total']} | {flags} | "
                  f"{d['quotes_verified']}/{d['quotes_total']} | {int(d['forbidden'])} |")


if __name__ == "__main__":
    main()
