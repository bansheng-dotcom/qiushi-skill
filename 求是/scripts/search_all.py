# -*- coding: utf-8 -*-
"""统一语义检索：原文库 + 深库一起搜（离线、字号 bigram + TF-IDF，零依赖）。

与 archive_search.py（精确子串）互补：本脚本允许“换个说法”，按相关度排序。
适合：记不清原词、想找“意思相近”的原文/模式卡/playbook/条目。

用法：
  python scripts/search_all.py "留存下降怎么排查" --top 8
  python scripts/search_all.py "集中兵力 根据地" --scope methods
  python scripts/search_all.py "没有调查就没有发言权" --scope corpus --top 5
  python scripts/search_all.py "留存" --scope product,wisdom --top 5

--scope：all（默认）｜corpus｜archives（=全部知识层）｜以及 archive_search 的 scope 名（methods/patterns/product/wisdom/cross/…）
"""
import os
import re
import sys
import math
import argparse
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import corpus            # noqa: E402
import archive_search as AS  # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass

TEXT_EXT = {".md", ".markdown", ".txt", ".yaml", ".yml"}
_CLEAN = re.compile(r"[^\w\u4e00-\u9fff]+", re.UNICODE)


def _clean(s):
    return _CLEAN.sub("", s).lower()


def _iter_corpus():
    cdir = corpus.resolve()
    if not cdir:
        return
    vol = os.path.join(cdir, "volumes")
    for dp, _dn, fn in os.walk(vol):
        for f in sorted(fn):
            if f.endswith(".md"):
                yield os.path.join(dp, f)


def _iter_archive(scopes):
    for fp in AS._iter_files(AS._scope_paths(scopes)):
        if os.path.splitext(fp)[1].lower() in TEXT_EXT:
            yield fp


def _collect_docs(scope_arg):
    files = []
    parts = [p.strip() for p in scope_arg.split(",") if p.strip()]
    if "all" in parts:
        parts = ["corpus", "archives"]
    if "corpus" in parts:
        files += list(_iter_corpus())
        parts = [p for p in parts if p != "corpus"]
    if "archives" in parts:
        files += list(_iter_archive(list(AS.SCOPES)))
        parts = [p for p in parts if p != "archives"]
    if parts:
        files += list(_iter_archive(parts))
    docs = []
    seen = set()
    for fp in files:
        if fp in seen:
            continue
        seen.add(fp)
        try:
            lines = open(fp, encoding="utf-8", errors="ignore").read().splitlines()
        except OSError:
            continue
        try:
            short = os.path.relpath(fp, os.path.dirname(os.path.dirname(os.path.abspath(AS.__file__))))
        except ValueError:
            # 语料在别的盘（如远端缓存），无法算相对路径时直接用绝对路径
            short = fp
        for i, line in enumerate(lines, 1):
            t = line.strip()
            if len(t) < 12:
                continue
            if t.startswith("|") and set(t) <= set("|-: "):
                continue
            c = _clean(t)
            if len(c) < 8:
                continue
            docs.append((short.replace(os.sep, "/"), i, t, c))
    return docs


def _bigrams(s):
    return {s[i:i + 2] for i in range(len(s) - 1)}


def search(query, scope="all", top=8, max_text=130):
    docs = _collect_docs(scope)
    if not docs:
        return []
    q = _clean(query)
    if len(q) < 2:
        q = "".join(_clean(x) for x in query.split())
    qb = _bigrams(q)
    if not qb:
        return []
    postings = defaultdict(list)
    for idx, (_f, _ln, _t, c) in enumerate(docs):
        for b in _bigrams(c):
            if b in qb:  # 只索引查询里出现的 bigram，构建更省
                postings[b].append(idx)
    n = len(docs)
    idf = {b: math.log(1 + n / (len(ids) + 1)) for b, ids in postings.items()}
    scores = defaultdict(float)
    hit_counts = defaultdict(int)
    for b, ids in postings.items():
        w = idf[b]
        for idx in ids:
            scores[idx] += w
            hit_counts[idx] += 1
    total_idf = math.log(1 + n) * len(qb)
    ranked = []
    for idx, sc in scores.items():
        coverage = hit_counts[idx] / max(1, len(qb))
        c = docs[idx][3]
        val = sc / (total_idf or 1) * (0.5 + coverage)
        if q in c:                      # 整句命中加分
            val += 0.25
        if coverage >= 0.7 and len(c) <= 60:   # 短行、高覆盖（标题/卡片名）加分
            val += 0.08
        ranked.append((val, idx))
    ranked.sort(key=lambda x: -x[0])
    out = []
    for val, idx in ranked[:top]:
        f, ln, t, _c = docs[idx]
        txt = t if len(t) <= max_text else t[:max_text] + "…"
        out.append({"file": f, "line": ln, "text": txt, "score": round(val, 3)})
    return out


def main():
    ap = argparse.ArgumentParser(description="统一语义检索（原文库 + 深库）")
    ap.add_argument("query")
    ap.add_argument("--scope", default="all")
    ap.add_argument("--top", type=int, default=8)
    ap.add_argument("--max-text", type=int, default=130)
    a = ap.parse_args()
    hits = search(a.query, a.scope, a.top, a.max_text)
    print(f"[语义检索] 「{a.query}」 scope={a.scope} 命中 {len(hits)} 条\n")
    for h in hits:
        print(f"[{h['score']:.2f}] {h['file']}:{h['line']}  {h['text']}")


if __name__ == "__main__":
    main()
