# -*- coding: utf-8 -*-
"""触发准确率评测：对比 judge 预测与 _key 标签，算 precision/recall/F1/accuracy。

用法：python evals/benchmark/trigger_score.py
"""
import os
import json
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
D = os.path.join(HERE, "trigger_runs")
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass


def load_pred(fp):
    if not os.path.exists(fp):
        return None
    d = json.load(open(fp, encoding="utf-8"))
    if isinstance(d, dict) and "predictions" in d:
        d = d["predictions"]
    return {x["id"]: bool(x["load"]) for x in d}


def main():
    key = json.load(open(os.path.join(D, "_key.json"), encoding="utf-8"))
    queries = {q["id"]: q["question"] for q in json.load(open(os.path.join(D, "queries.json"), encoding="utf-8"))}
    preds = {}
    for name in ("judge1.json", "judge2.json"):
        p = load_pred(os.path.join(D, name))
        if p:
            preds[name] = p
    if not preds:
        print("未找到 judge1/judge2 结果")
        return
    for name, p in preds.items():
        tp = fp = fn = tn = 0
        errors = []
        for tid, k in key.items():
            exp = k["expect_trigger"]
            got = p.get(tid)
            if got is None:
                continue
            if exp and got:
                tp += 1
            elif exp and not got:
                fn += 1
                errors.append((tid, "漏触发", queries[tid]))
            elif not exp and got:
                fp += 1
                errors.append((tid, "误触发", queries[tid]))
            else:
                tn += 1
        prec = tp / (tp + fp) if tp + fp else 0
        rec = tp / (tp + fn) if tp + fn else 0
        f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0
        acc = (tp + tn) / max(1, tp + tn + fp + fn)
        print(f"\n[{name}] TP={tp} FP={fp} FN={fn} TN={tn}  acc={acc:.3f} precision={prec:.3f} recall={rec:.3f} f1={f1:.3f}")
        for tid, kind, q in errors:
            print(f"  ✗ {kind} {tid} ({key[tid]['orig']}): {q}")


if __name__ == "__main__":
    main()
