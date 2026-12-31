# -*- coding: utf-8 -*-
"""全量吸收：把各知识目录的「知识全文」按求是体例吸收进 references/full/（不缩水）。

分类规则（脚本内可复算）：
  1) 原文重复 —— 抽样 60 字片段命中求是原文库 → 已在 `求是原文库`，不重复收；
  2) 重复副本 —— 同 repo 内归一化后 md5 相同 → 只留一份；同 repo 内同后缀名（如 -full 与主版）也去重；
  3) 工程件 —— training_data / finetune / *.jsonl / eval / test → 非知识，不收；
  4) 其余 = 知识全文 → 原样（不删改）写入 `references/full/<repo>.md`。

用法：python scripts/absorb_full.py [--src <源技能目录>] [--dry]
输出：references/full/<repo>.md × N + references/full/00-索引.md + references/index/full_absorb.json
"""
import os
import re
import sys
import json
import hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(HERE, ".."))
REF = os.path.join(SKILL_ROOT, "references")
OUT = os.path.join(REF, "full")
W_DEFAULT = os.path.abspath(os.path.join(SKILL_ROOT, "..", "伟人"))
TEXT_EXT = (".md", ".txt", ".json", ".jsonl", ".csv", ".yaml", ".yml")
SKIP_DIRS = {"node_modules", ".git", "__pycache__", "dist", "build", ".pytest_cache"}
DUP_REPOS = {"xinqingnian-maoxuan-skill"}  # 与 xinqingnian-skill sha1 全同

_P = re.compile(r"[\s\u3000，,。.；;：:！!？?、‘’“”\"'（）()《》〈〉【】\[\]「」『』—\-…·．~～*#>`]+")


def norm(s):
    return _P.sub("", s)


def _corpus_all():
    import corpus as CORP
    cdir = CORP.resolve()
    parts = []
    if cdir:
        for dp, _dn, fn in os.walk(os.path.join(cdir, "volumes")):
            for f in fn:
                if f.endswith(".md"):
                    try:
                        parts.append(norm(open(os.path.join(dp, f), encoding="utf-8").read()))
                    except Exception:
                        pass
    return "\n".join(parts)


def is_orig(n, corpus_all):
    if len(n) < 200:
        return False
    step = max(200, len(n) // 5)
    hits = 0
    for i in range(0, len(n) - 60, step):
        if n[i:i + 60] in corpus_all:
            hits += 1
    return hits >= 2


def is_engineering(rel):
    r = rel.lower()
    if "training_data" in r or "finetune" in r or r.endswith(".jsonl"):
        return True
    if any(k in r for k in ("/eval", "eval_", "_test", "/tests/", "test_", "/test/")):
        return True
    if "/report" in r or r.endswith("_report.md"):
        return True
    return False


def classify_repo(rp, corpus_all):
    """返回 (knowledge_files, stats)。knowledge_files = [(rel, text, size)]"""
    seen_hash = set()
    seen_suffix = set()
    kfiles = []
    stats = {"orig": 0, "dup": 0, "gc": 0, "know": 0, "know_files": 0}
    for dp, dn, fn in os.walk(rp):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in sorted(fn):
            if not f.lower().endswith(TEXT_EXT):
                continue
            fp = os.path.join(dp, f)
            rel = os.path.relpath(fp, rp).replace("\\", "/")
            try:
                raw = open(fp, encoding="utf-8", errors="ignore").read()
            except Exception:
                continue
            sz = len(raw.encode("utf-8"))
            if sz < 30:
                continue
            n = norm(raw)
            h = hashlib.md5(n.encode("utf-8")).hexdigest()
            if h in seen_hash:
                stats["dup"] += sz
                continue
            seen_hash.add(h)
            if is_orig(n, corpus_all):
                stats["orig"] += sz
                continue
            if is_engineering(rel):
                stats["gc"] += sz
                continue
            # 同 repo 内同后缀（如 skills/x-full/... 与 skills/x/...）去重
            # 同 repo 内同后缀（如 skills/x-full/... 与 skills/x/...）去重；
            # 仅当去掉前两段后仍有 ≥2 段时才启用，避免把嵌套的 SKILL.md 误判成重复副本
            parts = rel.split("/")
            suffix_key = "/".join(parts[2:]) if len(parts) > 3 else rel
            if suffix_key in seen_suffix:
                stats["dup"] += sz
                continue
            seen_suffix.add(suffix_key)
            stats["know"] += sz
            stats["know_files"] += 1
            kfiles.append((rel, raw, sz))
    return kfiles, stats


def build(src=W_DEFAULT, dry=False):
    corpus_all = _corpus_all()
    os.makedirs(OUT, exist_ok=True)
    report = {"generated": os.popen("date /t").read().strip(), "repos": []}
    total_know = total_out = 0
    for repo in sorted(os.listdir(src)):
        rp = os.path.join(src, repo)
        if not os.path.isdir(rp):
            continue
        if repo in DUP_REPOS:
            report["repos"].append({"repo": repo, "skipped": "重复库（与 xinqingnian-skill 同）"})
            continue
        kfiles, st = classify_repo(rp, corpus_all)
        out_kb = 0
        lines = []
        if kfiles:
            out_kb = sum(sz for _, _, sz in kfiles) / 1024
            lines.append(f"# 求是 · 知识全文：{repo}\n")
            lines.append("> 求是体例说明：本文件是 `%s/%s` 的**知识全文**（已剔除毛选原文重复、重复副本、工程件），逐文件原样收录，未删内容。" % (src, repo))
            lines.append("> 与 `references/knowledge/` 的关系：那里是重写精要（二手融合）；本文件是全量原文（不缩水），供深读与检索。")
            lines.append(f"> 源知识：{st['know_files']} 文件 / {st['know']//1024} KB；本文件：{len(lines and kfiles)} 文件 / {out_kb:.0f} KB。\n")
            for rel, raw, sz in sorted(kfiles, key=lambda x: -x[2]):
                lines.append(f"\n## `{rel}`（{sz//1024} KB）\n")
                lines.append(raw.rstrip() + "\n")
            content = "\n".join(lines)
            if not dry:
                with open(os.path.join(OUT, f"{repo}.md"), "w", encoding="utf-8") as f:
                    f.write(content)
            actual = len(content.encode("utf-8"))
        else:
            actual = 0
        total_know += st["know"]
        total_out += actual
        report["repos"].append({"repo": repo, "orig_kb": st["orig"] // 1024, "dup_kb": st["dup"] // 1024,
                                "gc_kb": st["gc"] // 1024, "know_kb": st["know"] // 1024,
                                "know_files": st["know_files"], "out_kb": round(actual / 1024),
                                "ratio": round(actual / st["know"], 2) if st["know"] else None})
    total_out_kb = round(total_out / 1024)
    report["total"] = {"know_kb": total_know // 1024, "out_kb": total_out_kb}
    if not dry:
        with open(os.path.join(OUT, "00-索引.md"), "w", encoding="utf-8") as f:
            f.write("# references/full · 知识全文索引\n\n")
            f.write("> 全量吸收（不缩水）：逐技能原样收录知识全文；已剔除毛选原文重复、重复副本、工程件。\n")
            f.write("> 重建：`python scripts/absorb_full.py`。\n\n")
            f.write("| 资料单元 | 原文重复(已入原文库) | 重复副本 | 工程件 | 知识全文(源) | 吸收后 | 比例 | 文件 |\n|---|---:|---:|---:|---:|---:|---:|---:|\n")
            for r in report["repos"]:
                if "skipped" in r:
                    f.write(f"| {r['repo']} | — | — | — | — | — | — | 跳过：{r['skipped']} |\n")
                    continue
                f.write(f"| `{r['repo']}` | {r['orig_kb']} KB | {r['dup_kb']} KB | {r['gc_kb']} KB | **{r['know_kb']} KB** | {r['out_kb']} KB | {r['ratio']}× | {r['know_files']} |\n")
            f.write(f"\n**合计**：源知识全文 {report['total']['know_kb']} KB → 吸收后 {report['total']['out_kb']} KB（≥1.00×，含体例页头）。\n")
        with open(os.path.join(REF, "index", "full_absorb.json"), "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=1)
    return report


def main():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass
    args = sys.argv[1:]
    dry = "--dry" in args
    src = W_DEFAULT
    if "--src" in args:
        src = args[args.index("--src") + 1]
    r = build(src=src, dry=dry)
    print("==== 全量吸收 ====")
    for x in r["repos"]:
        if "skipped" in x:
            print(f"{x['repo']:<28} 跳过（{x['skipped']}）")
            continue
        print(f"{x['repo']:<28} 知识 {x['know_kb']:>5} KB → 吸收 {x['out_kb']:>5} KB  ({x['ratio']}×, {x['know_files']} 文件)")
    print(f"合计：{r['total']['know_kb']} KB → {r['total']['out_kb']} KB")
    print("dry-run" if dry else "已写入 references/full/ 与 references/index/full_absorb.json")


if __name__ == "__main__":
    main()
