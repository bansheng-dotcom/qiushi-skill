import os
src = r"d:\求是\伟人"
TEXT_EXT=(".md",".txt",".json",".jsonl",".csv",".yaml",".yml")
SKIP={"node_modules",".git","__pycache__","dist","build",".pytest_cache"}
for repo in sorted(os.listdir(src)):
    rp=os.path.join(src,repo)
    if not os.path.isdir(rp): continue
    seen=set(); skipped=[]
    for dp,dn,fn in os.walk(rp):
        dn[:]=[d for d in dn if d not in SKIP]
        for f in sorted(fn):
            if not f.lower().endswith(TEXT_EXT): continue
            fp=os.path.join(dp,f); rel=os.path.relpath(fp,rp).replace("\\","/")
            try: raw=open(fp,encoding="utf-8",errors="ignore").read()
            except Exception: continue
            if len(raw.encode("utf-8"))<200: continue
            parts=rel.split("/")
            suffix="/".join(parts[2:]) if len(parts)>2 else rel
            if suffix in seen:
                skipped.append(rel)
            seen.add(suffix)
    if skipped:
        print(f"[{repo}] suffix-dedup skipped {len(skipped)}: " + "; ".join(skipped[:8]) + (" ..." if len(skipped)>8 else ""))
