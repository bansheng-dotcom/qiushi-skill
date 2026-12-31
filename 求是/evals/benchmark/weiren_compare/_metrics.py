import os, re, json, random, shutil
base = r"d:\求是\求是\evals\benchmark\weiren_compare"
arms = os.path.join(base, "arms")
blind = os.path.join(base, "blind")
if os.path.exists(blind): shutil.rmtree(blind)
os.makedirs(blind)
rng = random.Random(20261231)
mapping = {}
rows = []
for q in range(1, 6):
    files = {"qiusi": os.path.join(arms, f"Q{q}_qiusi.md"), "weiren": os.path.join(arms, f"Q{q}_weiren.md")}
    order = ["qiusi", "weiren"]
    rng.shuffle(order)
    letters = ["A", "B"]
    qdir = os.path.join(blind, f"Q{q}")
    os.makedirs(qdir)
    m = {}
    for arm, L in zip(order, letters):
        src = files[arm]
        txt = open(src, encoding="utf-8").read() if os.path.exists(src) else ""
        shutil.copyfile(src, os.path.join(qdir, f"{L}.md"))
        m[L] = arm
        rows.append((q, arm, len(txt), txt.count("\n")+1, len(re.findall(r"(?m)^#{1,4} ", txt)), len(re.findall(r"《[^》]{1,30}》", txt)), len(re.findall(r"(?m)^\|", txt)), len(re.findall(r"(?m)^\s*[-*] ", txt))))
    mapping[f"Q{q}"] = m
json.dump(mapping, open(os.path.join(base, "_mapping.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{'Q':<3}{'arm':<8}{'chars':>7}{'lines':>7}{'heads':>7}{'quote':>7}{'table':>7}{'bullets':>8}")
for r in rows:
    print(f"{r[0]:<3}{r[1]:<8}{r[2]:>7}{r[3]:>7}{r[4]:>7}{r[5]:>7}{r[6]:>7}{r[7]:>8}")
