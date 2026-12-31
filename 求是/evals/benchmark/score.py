# -*- coding: utf-8 -*-
"""评测机械评分器（可复算，不含主观判断）。

用法：
  python evals/benchmark/score.py --run evals/benchmark/runs
  python evals/benchmark/score.py --case Q1 --file evals/benchmark/runs/blended/Q1.md
  python evals/benchmark/score.py --run evals/benchmark/runs --json

评分口径见 rubric.md。机械分只衡量“结构/纪律/可核性”，不比观点高下。
"""
import os
import re
import sys
import json
import argparse

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(SKILL_ROOT, "scripts"))
try:
    import corpus_search as cs
except Exception:
    cs = None

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

PAT = {
    "main_contradiction": re.compile(r"主要矛盾|最关键的(问题|矛盾|卡点|梗阻)|核心(问题|卡点|阻塞|矛盾)|真正的问题|根上的问题|最要命"),
    "verdict": re.compile(r"我判断|我的判断|结论|建议|不可行|可行|先做|先抓|第一步|关键是"),
    "action": re.compile(r"(本周|今天|明天|下周|两周|两周内|\d+\s*(天|周|个月|月|年|%|万|倍))|负责人|先.{1,12}(做|查|谈|砍|停)"),
    "failure": re.compile(r"失效|翻车|判断.{0,4}错|如果.{0,20}(变|出现|不达标)|什么情况下|止损|退出条件|边界|反证|前提被推翻"),
    "assumption": re.compile(r"假设|推断|未核实|待确认|🟡|🔴|估计"),
    "forbidden": re.compile(r"既要.{0,12}又要|加强沟通|综合考虑各方|平衡各方利益|多管齐下"),
    "empty_wish": re.compile(r"三种可能|概率.{0,4}\d+%|\d+%.{0,8}\d+%.{0,8}\d+%"),
}
QUOTE_PAT = re.compile(r"「([^「」\n]{8,})」|“([^“”\n]{8,})”|\"([^\"\n]{8,})\"")


def _read_cases():
    p = os.path.join(HERE, "questions.jsonl")
    return {json.loads(l)["id"]: json.loads(l) for l in open(p, encoding="utf-8") if l.strip()}


def _group_hit(text, group):
    if isinstance(group, (list, tuple)):
        group = "|".join(group)
    return any(re.search(alt, text) for alt in group.split("|"))


def analyze(text, case):
    metrics = {}
    plain = re.sub(r"\s+", "", text)
    metrics["chars"] = len(plain)
    for k in ("main_contradiction", "verdict", "action", "failure", "assumption", "forbidden", "empty_wish"):
        metrics[k] = bool(PAT[k].search(text))
    # must_have_groups
    groups = case.get("must_have_groups", [])
    hits = sum(1 for g in groups if _group_hit(text, g))
    metrics["must_hit"] = hits
    metrics["must_total"] = len(groups)
    metrics["must_ratio"] = round(hits / len(groups), 2) if groups else 1.0
    # forbidden phrases from case
    fb = []
    NEG = re.compile(r"(不要|不能|别|禁止|避免|不得|不可|勿|不是|不宜|无须|没必要)")
    for w in case.get("forbidden_phrases", []):
        for m in re.finditer(re.escape(w), text):
            pre = text[max(0, m.start() - 12):m.start()]
            if not NEG.search(pre):
                fb.append(w)
                break
    metrics["case_forbidden"] = fb
    # quote audit
    qs = []
    ATTR = re.compile(r"《[^》]+》|毛泽东|毛主席|选集|原话|说过|著作")
    for m in QUOTE_PAT.finditer(text):
        span = m.group(1) or m.group(2) or m.group(3)
        # 只核对“被当作毛泽东原话/带《篇名》出处”的引语；普通引号、用户处境复述不算
        if ATTR.search(text[max(0, m.start() - 40):m.end() + 40]):
            qs.append(span)
    # 去重
    qs = list(dict.fromkeys(qs))[:8]
    verified = 0
    unverified = []
    if cs is not None and qs:
        for q in qs:
            try:
                if cs.quote_check(q, limit=1):
                    verified += 1
                else:
                    unverified.append(q[:30])
            except Exception:
                unverified.append(q[:30])
    metrics["quotes_total"] = len(qs)
    metrics["quotes_verified"] = verified
    metrics["quotes_unverified"] = unverified
    # 机械总分（0–10，透明加权：结构纪律 6 + 必含 3 + 引文 1 - 空话/禁语）
    s = 0.0
    for k in ("main_contradiction", "verdict", "action", "failure", "assumption"):
        s += 1.0 if metrics[k] else 0.0
    s += 1.0  # 有实质内容（字数 >= 150）保底
    metrics["chars_ok"] = metrics["chars"] >= 150
    if not metrics["chars_ok"]:
        s -= 1.0
    s += 3.0 * metrics["must_ratio"]
    if metrics["quotes_total"]:
        s += (metrics["quotes_verified"] / metrics["quotes_total"])
    else:
        s += 0.5
    if metrics["forbidden"]:
        s -= 0.5
    if metrics["empty_wish"]:
        s -= 0.5
    # 禁语仅作人工复核提示，不自动扣分（否定/警示语境容易误判）
    metrics["score"] = round(max(0.0, min(10.0, s)), 2)
    return metrics


def run_dir(runs_dir, cases):
    systems = sorted(d for d in os.listdir(runs_dir) if os.path.isdir(os.path.join(runs_dir, d)))
    out = {}
    for sysname in systems:
        out[sysname] = {}
        for qid, case in sorted(cases.items()):
            fp = os.path.join(runs_dir, sysname, qid + ".md")
            if os.path.exists(fp):
                out[sysname][qid] = analyze(open(fp, encoding="utf-8").read(), case)
    return out


def print_table(res, cases):
    qids = sorted(cases)
    head = f"{'组':12s} " + " ".join(f"{q:>6s}" for q in qids) + "   均值"
    print(head)
    for sysname, m in res.items():
        vals = [m[q]["score"] if q in m else None for q in qids]
        shown = " ".join(f"{v:6.2f}" if v is not None else "   -  " for v in vals)
        ok = [v for v in vals if v is not None]
        print(f"{sysname:12s} {shown} {sum(ok)/len(ok):6.2f}")
    print("\n明细（机械指标）：")
    for sysname, m in res.items():
        print(f"\n[{sysname}]")
        for qid in qids:
            if qid not in m:
                continue
            d = m[qid]
            flags = "".join(k[0] if d[k] else "·" for k in ("main_contradiction", "verdict", "action", "failure", "assumption"))
            print(f"  {qid} score={d['score']:4.1f} chars={d['chars']:4d} 必含={d['must_hit']}/{d['must_total']} "
                  f"[{flags}] 引文核={d['quotes_verified']}/{d['quotes_total']} 空话={int(d['forbidden'])} "
                  f"禁语={','.join(d['case_forbidden']) or '-'}"
                  + (f" 未核引={d['quotes_unverified']}" if d["quotes_unverified"] else ""))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", help="runs 目录（含 blended/ baseline_a/ baseline_b/）")
    ap.add_argument("--case", help="单题 id")
    ap.add_argument("--file", help="单份答案文件")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    cases = _read_cases()
    if a.case and a.file:
        text = open(a.file, encoding="utf-8").read()
        r = analyze(text, cases[a.case])
        print(json.dumps(r, ensure_ascii=False, indent=1))
        return
    if a.run:
        res = run_dir(a.run, cases)
        if a.json:
            print(json.dumps(res, ensure_ascii=False, indent=1))
        else:
            print_table(res, cases)
        return
    ap.print_help()


if __name__ == "__main__":
    main()
