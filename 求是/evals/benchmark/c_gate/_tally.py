# -*- coding: utf-8 -*-
"""C 门扩测：汇总双裁判结果 + 门槛判定 + 引文核验。用法：python evals/benchmark/c_gate/_tally.py"""
import json, re, subprocess, sys, math
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
D = Path(__file__).resolve().parent
ROOT = D.parent.parent.parent
mapping = json.loads((D / "_mapping.json").read_text(encoding="utf-8"))
qs = [json.loads(l) for l in (D / "questions.jsonl").open(encoding="utf-8") if l.strip()]
qmap = {q["id"]: q for q in qs}
j1 = json.loads((D / "scores_j1.json").read_text(encoding="utf-8"))["scores"]
j2 = json.loads((D / "scores_j2.json").read_text(encoding="utf-8"))["scores"]


def to_arm(qid, letter):
    if letter == "tie":
        return "tie"
    return mapping[qid][letter]  # qiusi / other


rows = []
for q in qs:
    qid = q["id"]
    s1, s2 = j1[qid], j2[qid]
    w1, w2 = to_arm(qid, s1["winner"]), to_arm(qid, s2["winner"])
    t1 = sum(s1["A"]) + sum(s1["B"]), sum(s1["A"]) - sum(s1["B"]) if mapping[qid]["A"] == "qiusi" else sum(s1["B"]) - sum(s1["A"])
    t2 = sum(s2["A"]) + sum(s2["B"]), sum(s2["A"]) - sum(s2["B"]) if mapping[qid]["A"] == "qiusi" else sum(s2["B"]) - sum(s2["A"])
    # 题级结果：两裁判一致 → 取之；不一致 → 用两裁判总分差（求是 − 对方）判定，仍为 0 则 tie
    if w1 == w2:
        res = w1
        how = "双裁判一致"
    else:
        d = t1[1] + t2[1]
        res = "qiusi" if d > 0 else ("other" if d < 0 else "tie")
        how = f"裁判分歧，按双裁判总分差 {d:+d} 裁决"
    rows.append({"id": qid, "type": q["arm"], "source": q["source"], "j1": w1, "j2": w2, "agree": w1 == w2,
                 "result": res, "how": how,
                 "qs_j1": sum(s1["A"]) if mapping[qid]["A"] == "qiusi" else sum(s1["B"]),
                 "other_j1": sum(s1["B"]) if mapping[qid]["A"] == "qiusi" else sum(s1["A"]),
                 "qs_j2": sum(s2["A"]) if mapping[qid]["A"] == "qiusi" else sum(s2["B"]),
                 "other_j2": sum(s2["B"]) if mapping[qid]["A"] == "qiusi" else sum(s2["A"]),
                 "w1": w1, "w2": w2})

src_rows = [r for r in rows if r["type"] == "source"]
blank_rows = [r for r in rows if r["type"] == "blank"]
W = sum(1 for r in src_rows if r["result"] == "qiusi")
L = sum(1 for r in src_rows if r["result"] == "other")
T = sum(1 for r in src_rows if r["result"] == "tie")
n_sig = W + L
p_one = sum(math.comb(n_sig, k) for k in range(W, n_sig + 1)) / (2 ** n_sig) if n_sig else 1.0
grids = []
for r in rows:
    for w in (r["w1"], r["w2"]):
        grids.append(w)
grid_src = sum(1 for r in src_rows for w in (r["w1"], r["w2"]) if w == "qiusi")
grid_src_n = len(src_rows) * 2
agree_n = sum(1 for r in rows if r["agree"])

# 引文核验：求是臂里带中文引号的引文，逐条跑 corpus_search --quote
sys.path.insert(0, str(ROOT / "scripts"))
quotes = []
for q in qs:
    p = D / "arms" / f"{q['id']}_qiusi.md"
    if not p.exists():
        continue
    t = p.read_text(encoding="utf-8")
    for m in re.finditer(r"[“\"]([^”\"]{8,60})[”\"]", t):
        s = m.group(1).strip()
        if re.search(r"[\u4e00-\u9fff]", s) and not s.endswith("：") and "http" not in s:
            quotes.append((q["id"], s))
    for m in re.finditer(r"「([^」]{8,60})」", t):
        s = m.group(1).strip()
        if re.search(r"[\u4e00-\u9fff]", s):
            quotes.append((q["id"], s))

verified, unverified, checks = 0, [], []
seen = set()
for qid, s in quotes:
    if s in seen:
        continue
    seen.add(s)
    try:
        r = subprocess.run([sys.executable, str(ROOT / "scripts" / "corpus_search.py"), "--quote", s],
                           capture_output=True, text=True, encoding="utf-8", errors="ignore", timeout=60)
        out = (r.stdout or "") + (r.stderr or "")
        ok = ("未核到" not in out) and (r.returncode == 0) and ("核到" in out or "命中" in out or "通过" in out or len(out.strip()) > 0)
        hit = ("未核到" not in out) and (r.returncode == 0)
        if hit:
            verified += 1
        else:
            unverified.append({"q": qid, "quote": s[:30]})
        checks.append({"q": qid, "quote": s[:40], "ok": hit})
    except Exception as e:
        unverified.append({"q": qid, "quote": s[:30], "err": str(e)})

stats = {
    "pairs_source": len(src_rows), "pairs_blank": len(blank_rows),
    "qiusi_win": W, "loss": L, "tie": T,
    "grid_wins_source": grid_src, "grid_total_source": grid_src_n,
    "grid_win_rate": round(grid_src / grid_src_n, 4) if grid_src_n else 0,
    "agree_pairs": agree_n, "agree_rate": round(agree_n / len(rows), 4),
    "sign_n": n_sig, "sign_p_one_sided": round(p_one, 6),
    "blank_qiusi_win": sum(1 for r in blank_rows if r["result"] == "qiusi"),
    "blank_loss": sum(1 for r in blank_rows if r["result"] == "other"),
    "blank_tie": sum(1 for r in blank_rows if r["result"] == "tie"),
    "quotes_checked": len(checks), "quotes_verified": verified, "quotes_unverified": unverified,
    "gates": {
        "C1_no_negative": L == 0,
        "C2_grid_ge_70": grid_src / grid_src_n >= 0.70,
        "C3_n_ge_12_and_p_lt_05": (n_sig >= 12 and p_one < 0.05),
        "agree_ge_80": agree_n / len(rows) >= 0.80,
        "blank_all_win": all(r["result"] == "qiusi" for r in blank_rows),
    },
}
out = {"stats": stats, "rows": rows, "quote_checks": checks}
(D / "_scores.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(stats, ensure_ascii=False, indent=1))
print("\n题级结果：")
for r in rows:
    print(f"  {r['id']} [{r['type'][:3]}] j1={r['j1']:6s} j2={r['j2']:6s} → {r['result']:6s} | 求是 j1/j2 = {r['qs_j1']}/{r['qs_j2']} vs 对方 {r['other_j1']}/{r['other_j2']}  ({r['how']})")
