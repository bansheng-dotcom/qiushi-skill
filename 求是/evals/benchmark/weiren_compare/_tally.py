import json, os
base = r"d:\求是\求是\evals\benchmark\weiren_compare"
m = json.load(open(os.path.join(base, "_mapping.json"), encoding="utf-8"))
s1 = json.load(open(os.path.join(base, "blind", "scores_j1.json"), encoding="utf-8"))
s2 = json.load(open(os.path.join(base, "blind", "scores_j2.json"), encoding="utf-8"))
dims = ["判断","深度","可执行","边界","证据"]
tot = {"qiusi": 0, "weiren": 0}
for q in ["Q1","Q2","Q3","Q4","Q5"]:
    for j, s in [("j1", s1), ("j2", s2)]:
        sc = s["scores"][q]
        for L in ["A","B"]:
            arm = m[q][L]
            tot[arm] += sum(sc[L])
        print(q, j, "winner=", sc["winner"], "->", m[q].get(sc["winner"],"tie") if sc["winner"] in "AB" and len(sc["winner"])==1 else "tie",
              "| A=", sc["A"], m[q]["A"], "| B=", sc["B"], m[q]["B"], "|", sc.get("note","")[:60])
# avg per arm per arm-side
agg = {}
for q in ["Q1","Q2","Q3","Q4","Q5"]:
    sc = s1["scores"][q]; sc2 = s2["scores"][q]
    for L in ["A","B"]:
        arm = m[q][L]
        agg.setdefault(arm, []).append(sum(sc[L]) + sum(sc2[L]))
for arm, v in agg.items():
    print(arm, "total(2judges, max40 each q):", sum(v), "per-q avg:", round(sum(v)/len(v),2))
print("mapping:", m)
