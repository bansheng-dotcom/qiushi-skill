# -*- coding: utf-8 -*-
"""C 门扩测最终汇总：初测 + 一轮修复(Q06/Q11/Q05/Q01) + 二轮修复(Q01/Q05)，新旧分栏不合并。
另做引文核验（只核「带《篇名》或明确标注原文」的引文）。写 _scores_final.json。"""
import json, re, subprocess, sys, math
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
D = Path(__file__).resolve().parent
ROOT = D.parent.parent.parent


def load(name):
    return json.loads((D / name).read_text(encoding="utf-8"))


qs = [json.loads(l) for l in (D / "questions.jsonl").open(encoding="utf-8") if l.strip()]
qmap = {q["id"]: q for q in qs}
m0 = load("_mapping.json"); j1 = load("scores_j1.json")["scores"]; j2 = load("scores_j2.json")["scores"]
m1 = load("_mapping_fix.json"); f1 = load("scores_fix_j1.json")["scores"]; f2 = load("scores_fix_j2.json")["scores"]
m2 = load("_mapping_fix2.json"); g1 = load("scores_fix2_j1.json")["scores"]; g2 = load("scores_fix2_j2.json")["scores"]


def arm(qid, letter, mp):
    return "tie" if letter == "tie" else mp[qid][letter]


def diff(score, mp, qid):
    a, b = sum(score[qid]["A"]), sum(score[qid]["B"])
    return a - b if mp[qid]["A"] == "qiusi" else b - a


rows = []
for q in qs:
    qid = q["id"]
    r = {"id": qid, "type": q["arm"], "source": q["source"]}
    # 初测
    w1, w2 = arm(qid, j1[qid]["winner"], m0), arm(qid, j2[qid]["winner"], m0)
    r["init"] = {"j1": w1, "j2": w2, "scores_j1": [sum(j1[qid]["A"]), sum(j1[qid]["B"])],
                 "scores_j2": [sum(j2[qid]["A"]), sum(j2[qid]["B"])]}
    if w1 == w2:
        r["init"]["result"] = w1
    else:
        d = diff(j1, m0, qid) + diff(j2, m0, qid)
        r["init"]["result"] = "qiusi" if d > 0 else ("other" if d < 0 else "tie")
    # 一轮修复
    if qid in m1:
        v1, v2 = arm(qid, f1[qid]["winner"], m1), arm(qid, f2[qid]["winner"], m1)
        r["fix1"] = {"j1": v1, "j2": v2, "result": v1 if v1 == v2 else ("qiusi" if diff(f1, m1, qid) + diff(f2, m1, qid) > 0 else ("other" if diff(f1, m1, qid) + diff(f2, m1, qid) < 0 else "tie"))}
    # 二轮修复
    if qid in m2:
        u1, u2 = arm(qid, g1[qid]["winner"], m2), arm(qid, g2[qid]["winner"], m2)
        r["fix2"] = {"j1": u1, "j2": u2, "result": u1 if u1 == u2 else ("qiusi" if diff(g1, m2, qid) + diff(g2, m2, qid) > 0 else ("other" if diff(g1, m2, qid) + diff(g2, m2, qid) < 0 else "tie"))}
    # 最终（取最新一轮）
    fin = r.get("fix2", r.get("fix1", r["init"]))
    r["final"] = {"result": fin["result"], "j1": fin["j1"], "j2": fin["j2"]}
    rows.append(r)

src = [r for r in rows if r["type"] == "source"]
blank = [r for r in rows if r["type"] == "blank"]


def stat(key):
    sub = [r for r in src if key in r]
    if not sub:
        return {"win": 0, "loss": 0, "tie": 0, "n_sig": 0, "sign_p": 1.0,
                "grid_win": 0, "grid_total": 0, "grid_rate": 0.0, "agree": 0, "agree_rate": 0.0,
                "subset_pairs": 0, "note": "仅部分题"}
    W = sum(1 for r in sub if r[key]["result"] == "qiusi")
    L = sum(1 for r in sub if r[key]["result"] == "other")
    T = sum(1 for r in sub if r[key]["result"] == "tie")
    n = W + L
    p = sum(math.comb(n, k) for k in range(W, n + 1)) / (2 ** n) if n else 1.0
    grids = [w for r in sub for w in (r[key]["j1"], r[key]["j2"])]
    allk = [r for r in rows if key in r]
    agree = sum(1 for r in allk if r[key]["j1"] == r[key]["j2"])
    return {"win": W, "loss": L, "tie": T, "n_sig": n, "sign_p": round(p, 8),
            "grid_win": grids.count("qiusi"), "grid_total": len(grids),
            "grid_rate": round(grids.count("qiusi") / len(grids), 4),
            "agree": agree, "agree_rate": round(agree / len(allk), 4), "subset_pairs": len(sub)}


# 引文核验：只在「同一行/同一段落内带《篇名》」的引文才算「声称引用」，逐条跑 --quote
claimed, verified, bad = 0, 0, []
targets = []
for q in qs:
    for sub, suf in (("arms", "_qiusi.md"), ("arms_fix", "_qiusi.md"), ("arms_fix2", "_qiusi.md")):
        p = D / sub / f"{q['id']}{suf}"
        if p.exists():
            targets.append((q["id"], sub, p))
for qid, sub, p in targets:
    txt = p.read_text(encoding="utf-8")
    for para in re.split(r"\n\s*\n", txt):
        names = re.findall(r"《([^》]{2,24})》", para)
        if not names:
            continue
        for m in re.finditer(r"[“\"]([^”\"]{8,60})[”\"]|「([^」]{8,60})」", para):
            s = (m.group(1) or m.group(2) or "").strip()
            if not re.search(r"[\u4e00-\u9fff]", s):
                continue
            if len(re.sub(r"\s+", "", s)) < 14:   # 短引号视为术语/短语，不作引文核验
                continue
            claimed += 1
            r = subprocess.run([sys.executable, str(ROOT / "scripts" / "corpus_search.py"), "--quote", s],
                               capture_output=True, text=True, encoding="utf-8", errors="ignore", timeout=60)
            out = (r.stdout or "") + (r.stderr or "")
            ok = ("未核到" not in out) and (r.returncode == 0)
            if ok:
                verified += 1
            else:
                bad.append({"id": qid, "arm": sub, "quote": s[:30], "titles": names[:2]})

final = {k: stat(k) for k in ("init", "fix1", "fix2", "final")}
# fix1/fix2 只覆盖部分题：单独也报覆盖子集
out = {
    "final_stats": final,
    "rows": rows,
    "quote_check": {"claimed_with_title": claimed, "verified": verified, "unverified": bad},
    "gates_final": {
        "C1_no_negative": final["final"]["loss"] == 0,
        "C2_grid_ge_70": final["final"]["grid_rate"] >= 0.70,
        "C3_n_ge_12_p_lt_05": final["final"]["n_sig"] >= 12 and final["final"]["sign_p"] < 0.05,
        "agree_ge_80": final["final"]["agree_rate"] >= 0.80,
        "blank_all_win": all(r["final"]["result"] == "qiusi" for r in blank),
        "quote_verified_all": claimed > 0 and verified == claimed,
    },
}
(D / "_scores_final.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({k: final[k] for k in final}, ensure_ascii=False, indent=1))
print("gates:", json.dumps(out["gates_final"], ensure_ascii=False))
print("quote:", claimed, verified, bad[:5])
print("final rows:", [(r["id"], r["final"]) for r in rows])
