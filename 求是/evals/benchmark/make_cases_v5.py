# -*- coding: utf-8 -*-
"""生成 v5 匿名盲评用例（4 组四选一）：cases/ 副本 + _mapping.json。

用法：python evals/benchmark/make_cases_v5.py
"""
import os
import json
import random

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = os.path.join(HERE, "runs_v5")
OUT = os.path.join(HERE, "judge_v5")
GROUPS = ["blended", "baseline_a", "baseline_b", "baseline_c", "baseline_d"]
LETTERS = ["A", "B", "C", "D"]


def main():
    rng = random.Random(20270101)
    os.makedirs(os.path.join(OUT, "cases"), exist_ok=True)
    cases = [json.loads(l) for l in open(os.path.join(HERE, "questions.jsonl"), encoding="utf-8") if l.strip()]
    mapping = {}
    for c in cases:
        qid = c["id"]
        labels = LETTERS[:]
        rng.shuffle(labels)
        mapping[qid] = {}
        for g, lab in zip(GROUPS, labels):
            src = os.path.join(RUNS, g, qid + ".md")
            text = open(src, encoding="utf-8").read()
            with open(os.path.join(OUT, "cases", f"{qid}_{lab}.md"), "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            mapping[qid][lab] = g
        with open(os.path.join(OUT, "cases", f"{qid}_question.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(c["question"])
    with open(os.path.join(OUT, "_mapping.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(mapping, f, ensure_ascii=False, indent=1)
    print("cases:", len(os.listdir(os.path.join(OUT, "cases"))), "questions:", len(mapping))


if __name__ == "__main__":
    main()
