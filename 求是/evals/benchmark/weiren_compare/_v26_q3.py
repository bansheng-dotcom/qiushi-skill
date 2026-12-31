import os, shutil, json, random
base = r"d:\求是\求是\evals\benchmark\weiren_compare"
out = os.path.join(base, "blind_v26_q3")
if os.path.exists(out): shutil.rmtree(out)
os.makedirs(out)
files = {"v25": os.path.join(base, "arms", "Q3_qiusi.md"), "v26": os.path.join(base, "arms", "Q3_qiusi_v26.md")}
order = ["v25", "v26"]; random.Random(20261231).shuffle(order)
m = {}
for arm, L in zip(order, ["A", "B"]):
    shutil.copyfile(files[arm], os.path.join(out, f"{L}.md")); m[L] = arm
open(os.path.join(out, "q.md"), "w", encoding="utf-8").write("Q3：我们是个笔记 App，增长停滞。同时有三个需求：用户呼声高的离线同步、老板要的 AI 摘要、数据团队建议的分享引导。只有 2 个工程师、1 个季度。怎么做？\n")
json.dump(m, open(os.path.join(base, "_mapping_v26_q3.json"), "w", encoding="utf-8"), ensure_ascii=False)
for arm in ["v25","v26"]:
    t = open(files[arm], encoding="utf-8").read()
    print(arm, len(t), "chars", t.count("\n")+1, "lines")
