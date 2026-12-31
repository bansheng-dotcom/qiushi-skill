# -*- coding: utf-8 -*-
"""长对话触发评测：逐条判断「这段多轮对话最终是否应触发方法论」。

输入：trigger_dialogue_cases.jsonl（id / turns / expect_trigger / target_turn）
预测：trigger_runs/dialogue_judge.json，格式 [{"id":"D01","load":true}, ...] 或 {"predictions":[...]}
用法：python evals/benchmark/trigger_dialogue_score.py [--pred <json>]
"""
import os
import sys
import json

HERE = os.path.dirname(os.path.abspath(__file__))
for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass


def main():
    cases = [json.loads(l) for l in open(os.path.join(HERE, "trigger_dialogue_cases.jsonl"), encoding="utf-8") if l.strip()]
    pred_fp = os.path.join(HERE, "trigger_runs", "dialogue_judge.json")
    if "--pred" in sys.argv:
        pred_fp = sys.argv[sys.argv.index("--pred") + 1]
    if not os.path.exists(pred_fp):
        print(f"[待跑] 未找到预测文件：{pred_fp}")
        print(f"  · 共 {len(cases)} 条长对话触发例（正 {sum(1 for c in cases if c['expect_trigger'])} / 负 {sum(1 for c in cases if not c['expect_trigger'])}）")
        print("  · 请让裁判对每条对话判断是否加载方法论，写入 {id, load} 列表后重跑本脚本")
        return
    raw = json.load(open(pred_fp, encoding="utf-8"))
    if isinstance(raw, dict) and "predictions" in raw:
        raw = raw["predictions"]
    pred = {x["id"]: bool(x.get("load")) for x in raw}
    tp = fp = fn = tn = 0
    errors = []
    for c in cases:
        got = pred.get(c["id"])
        if got is None:
            continue
        exp = bool(c["expect_trigger"])
        if exp and got:
            tp += 1
        elif exp and not got:
            fn += 1
            errors.append((c["id"], "漏触发"))
        elif not exp and got:
            fp += 1
            errors.append((c["id"], "误触发"))
        else:
            tn += 1
    prec = tp / (tp + fp) if tp + fp else 0.0
    rec = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * prec * rec / (prec + rec) if prec + rec else 0.0
    acc = (tp + tn) / max(1, tp + tn + fp + fn)
    print(f"[长对话触发] TP={tp} FP={fp} FN={fn} TN={tn} acc={acc:.3f} precision={prec:.3f} recall={rec:.3f} f1={f1:.3f}")
    for cid, kind in errors:
        print(f"  ✗ {kind} {cid}")


if __name__ == "__main__":
    main()
