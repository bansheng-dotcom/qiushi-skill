#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""融合门禁度量（FUSE-7 方法论）：可复算的覆盖 / 残差 / 重叠 / 预算 / 指针读数。

它做什么
  1. 5-gram 分层覆盖：对每个伟人源，算它文本在求是四层（主路由 / 按需层 / 全文存档 / 操作资产）
     与「四层 + 原文库」里的覆盖率（字符 5-gram，去空白标点、小写）。
  2. 残差归因原料：对「含原文库总覆盖 < 0.98」的源，逐文件算覆盖率并列出最差文件（给人工归因用）。
  3. 重叠与重复：文件内容 sha1 判重（整库重复 → 别名）；剔除「被 ≥10 个源共享的样板哈希」后，
     再列出高包含度的源对（避免样板把重叠撑高）。
  4. 预算与指针：SKILL.md 行数/KB 是否在预算内；每个源是否有主路由指针、落点是否存在（读台账）。

它不替代什么
  · 5-gram 只是「文本可达」代理量，不是能力深度（B 门）与实效（C 门）。
  · 台账（references/index/source_ledger.json）里的 D 分、L 级、P 级是人工/规则评的，不由本脚本判定。

用法
  python evals/fusion/fusion_gate.py            # 全量（约 1–3 分钟）
  python evals/fusion/fusion_gate.py --fast     # 跳过 5-gram 覆盖，只做预算/指针/重叠
输出：evals/fusion/metrics.json
"""
import hashlib
import json
import re
import sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent              # 求是/
WORKSPACE = ROOT.parent                # d:\求是
SRC = WORKSPACE / "伟人"
CORPUS = WORKSPACE / "求是原文库"
OUT = HERE / "metrics.json"

ALIAS = {"xinqingnian-maoxuan-skill": "xinqingnian-skill"}
K = 5
SAMPLE_N = 20000
SEED = 20261231
TEXT_EXT = {".md", ".txt", ".json", ".jsonl", ".html", ".py", ".js", ".mjs", ".ts", ".tsx",
            ".ps1", ".sh", ".yaml", ".yml", ".csv", ".tsv", ".xml"}
CJK = re.compile(r"[^\u4e00-\u9fffA-Za-z0-9]+")


def norm(t):
    return CJK.sub("", t).lower()


def shingles(text, k=K):
    s = norm(text)
    if len(s) < k:
        return np.zeros(0, dtype=np.uint64)
    b = np.frombuffer(s.encode("utf-32-le"), dtype=np.uint32).astype(np.uint64)
    n = len(b) - k + 1
    h = np.zeros(n, dtype=np.uint64)
    with np.errstate(over="ignore"):
        for j in range(k):
            h = h * np.uint64(1000003) + b[j:j + n]
    return h


def uniq_shingles(files):
    arrs = []
    for f in files:
        try:
            a = shingles(f.read_text(encoding="utf-8", errors="ignore"))
        except Exception:
            continue
        if a.size:
            arrs.append(a)
    return np.unique(np.concatenate(arrs)) if arrs else np.zeros(0, dtype=np.uint64)


def covered(sample, arr):
    if arr.size == 0 or sample.size == 0:
        return 0.0
    idx = np.clip(np.searchsorted(arr, sample), 0, arr.size - 1)
    return float((arr[idx] == sample).mean())


def is_text(p):
    return p.is_file() and p.suffix.lower() in TEXT_EXT


def layer_files():
    ref = ROOT / "references"
    route = [ROOT / "SKILL.md"] + [p for sub in ("core", "methods", "modules", "protocols", "routing", "templates", "decision_trees")
                                   for p in (ref / sub).rglob("*") if is_text(p)]
    knowledge = [p for sub in ("knowledge", "patterns") for p in (ref / sub).rglob("*") if is_text(p)]
    full = [p for p in (ref / "full").rglob("*") if is_text(p)]
    assets = [p for p in (ref / "assets").rglob("*") if is_text(p)]
    corpus = [p for p in CORPUS.rglob("*") if is_text(p)] if CORPUS.exists() else []
    return {"route": route, "knowledge": knowledge, "full": full, "assets": assets, "corpus": corpus}


def main():
    fast = "--fast" in sys.argv
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass

    ledger = json.loads((ROOT / "references" / "index" / "source_ledger.json").read_text(encoding="utf-8"))
    names = [c["name"] for c in ledger["sources"]]

    # ---- 预算 ----
    skill_text = (ROOT / "SKILL.md").read_bytes()
    skill_lines = len((ROOT / "SKILL.md").read_text(encoding="utf-8").splitlines())
    budget = {"skill_md_lines": skill_lines, "lines_max": 400, "lines_ratio": round(skill_lines / 400, 3),
              "skill_md_bytes": len(skill_text), "bytes_max": 40 * 1024,
              "bytes_ratio": round(len(skill_text) / (40 * 1024), 3),
              "ok": skill_lines <= 400 and len(skill_text) <= 40 * 1024}

    # ---- 指针 ----
    pointers = {}
    for c in ledger["sources"]:
        lands = c["landing"]["primary"] + [c["landing"]["archive"]]
        missing = [x for x in lands if not (ROOT / x).exists()]
        pointers[c["name"]] = {"main_route_hits": len(c["main_route_hits"]),
                               "landing_missing": missing,
                               "ok": len(c["main_route_hits"]) >= 1 and not missing}

    # ---- 内容判重 / 样板哈希 ----
    all_dirs = sorted(d.name for d in SRC.iterdir() if d.is_dir())
    hash_sets, hash_files = {}, {}
    for name in all_dirs:
        hs = {}
        for p in (SRC / name).rglob("*"):
            if p.is_file():
                h = hashlib.sha1(p.read_bytes()).hexdigest()
                hs.setdefault(h, []).append(str(p.relative_to(SRC / name)).replace("\\", "/"))
        hash_sets[name] = set(hs)
        hash_files[name] = hs
    freq = {}
    for _name, hs in hash_sets.items():
        for h in hs:
            freq[h] = freq.get(h, 0) + 1
    template_hashes = {h for h, c in freq.items() if c >= 10}
    duplicates = []
    overlap = []
    for i, a in enumerate(all_dirs):
        for b in all_dirs[i + 1:]:
            A = hash_sets[a] - template_hashes
            B = hash_sets[b] - template_hashes
            inter = len(A & B)
            if not inter:
                continue
            cont = inter / max(1, min(len(A), len(B)))
            if cont >= 0.9:
                duplicates.append((a, b, inter, round(cont, 3)))
            if a in names and b in names and cont > 0.05:
                overlap.append({"a": a, "b": b, "shared_files": inter, "containment_min": round(cont, 3)})
    overlap.sort(key=lambda x: -x["containment_min"])

    metrics = {
        "version": ledger["version"],
        "params": {"k": K, "sample": SAMPLE_N, "seed": SEED,
                   "text_ext": sorted(TEXT_EXT)},
        "budget": budget,
        "pointers": pointers,
        "duplicates_alias": {"alias": ALIAS, "auto_detected": [list(d) for d in duplicates]},
        "template_hashes": {"shared_by_ge_10_sources": len(template_hashes),
                            "total_hashes": len(freq)},
        "overlap_pairs_excl_template": overlap[:20],
    }

    if not fast:
        lf = layer_files()
        layers = {k: uniq_shingles(v) for k, v in lf.items()}
        layers["route+knowledge"] = np.unique(np.concatenate([layers["route"], layers["knowledge"]]))
        layers["any"] = np.unique(np.concatenate([layers[k] for k in ("route", "knowledge", "full", "assets")]))
        layers["any+corpus"] = np.unique(np.concatenate([layers["any"], layers["corpus"]]))
        metrics["layers"] = {k: int(v.size) for k, v in layers.items()}
        metrics["layer_files"] = {k: len(v) for k, v in lf.items()}

        rng = np.random.default_rng(SEED)
        cov_out, residual = {}, {}
        for name in names:
            repo = SRC / name
            txt_files = [p for p in repo.rglob("*") if p.is_file() and p.suffix.lower() in TEXT_EXT]
            allsh = uniq_shingles(txt_files)
            samp = allsh if allsh.size <= SAMPLE_N else rng.choice(allsh, size=SAMPLE_N, replace=False)
            smd = None
            for c in ledger["sources"]:
                if c["name"] == name:
                    smd = c.get("entry")
            sk_sh = np.zeros(0, dtype=np.uint64)
            if smd:
                p = repo / smd.replace("\\", "/")
                if p.exists():
                    sk_sh = np.unique(shingles(p.read_text(encoding="utf-8", errors="ignore")))
            cov_out[name] = {
                "text_5gram": int(allsh.size),
                "route": round(covered(samp, layers["route"]), 4),
                "knowledge": round(covered(samp, layers["knowledge"]), 4),
                "full": round(covered(samp, layers["full"]), 4),
                "assets": round(covered(samp, layers["assets"]), 4),
                "any": round(covered(samp, layers["any"]), 4),
                "any+corpus": round(covered(samp, layers["any+corpus"]), 4),
                "skill_md_in_route": round(covered(sk_sh, layers["route"]), 4) if sk_sh.size else None,
                "skill_md_in_route+knowledge": round(covered(sk_sh, layers["route+knowledge"]), 4) if sk_sh.size else None,
            }
            # 残差归因原料：any+corpus < 0.98 的源，逐文件覆盖率
            if cov_out[name]["any+corpus"] < 0.98:
                rows = []
                for p in txt_files:
                    try:
                        t = p.read_text(encoding="utf-8", errors="ignore")
                    except Exception:
                        continue
                    sh = np.unique(shingles(t))
                    if sh.size < 50:
                        continue
                    c = covered(sh, layers["any+corpus"])
                    if c < 0.95:
                        rows.append({"file": str(p.relative_to(repo)).replace("\\", "/"),
                                     "kb": round(len(t.encode("utf-8")) / 1024, 1),
                                     "coverage": round(c, 3), "shingles": int(sh.size),
                                     "ext": p.suffix.lower()})
                rows.sort(key=lambda r: (r["coverage"], -r["kb"]))
                residual[name] = rows[:15]
        metrics["coverage"] = cov_out
        metrics["residual_files"] = residual

    OUT.write_text(json.dumps(metrics, ensure_ascii=False, indent=1), encoding="utf-8")

    print("==== 融合门禁读数 ====")
    print(f"预算：SKILL.md {budget['skill_md_lines']}/400 行（{budget['lines_ratio']}），"
          f"{budget['skill_md_bytes']}/{budget['bytes_max']} B（{budget['bytes_ratio']}）→ {'OK' if budget['ok'] else 'FAIL'}")
    okp = sum(1 for v in pointers.values() if v["ok"])
    print(f"指针：{okp}/{len(pointers)} 源有主路由指针且落点存在")
    print(f"重复别名：{metrics['duplicates_alias']}；样板哈希（≥10 源共享）：{len(template_hashes)}/{len(freq)}")
    if not fast:
        cv = metrics["coverage"]
        vals = list(cv.values())
        med = lambda k: sorted(v[k] for v in vals if v[k] is not None)[len(vals) // 2]
        print(f"5-gram 中位覆盖：route {med('route'):.1%} | knowledge {med('knowledge'):.1%} | "
              f"full {med('full'):.1%} | any+corpus {med('any+corpus'):.1%} | "
              f"源SKILL→route {med('skill_md_in_route'):.1%} | →route+know {med('skill_md_in_route+knowledge'):.1%}")
        low = sorted(((n, v["any+corpus"]) for n, v in cv.items()), key=lambda x: x[1])[:6]
        print("总覆盖最低 6 源：", ", ".join(f"{n} {v:.1%}" for n, v in low))
        print(f"残差归因清单：{list(metrics['residual_files'].keys())}")
    print(f"写出 {OUT} ({OUT.stat().st_size} B)")


if __name__ == "__main__":
    main()
