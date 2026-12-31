# -*- coding: utf-8 -*-
"""深库检索：在求是自有知识体系里搜索（纯离线、零依赖）。

用途：主层（SKILL.md / core / modules）不够用时，下钻到 methods / knowledge / patterns 等深读层。
目录：references/methods/（45 条方法 + 专论）、references/knowledge/（主题化深读全文）、
      references/patterns/（393 张模式卡）、references/core/、references/modules/。

用法：
  python scripts/archive_search.py --list-scopes
  python scripts/archive_search.py --search 集中兵力 --scope patterns
  python scripts/archive_search.py --search 留存 用户 --scope product --context 2
  python scripts/archive_search.py --titles 矛盾 --scope methods
  python scripts/archive_search.py --files patterns
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(HERE, ".."))
REF = os.path.join(SKILL_ROOT, "references")

SCOPES = {
    "methods": ["methods"],
    "method-cards": ["methods"],
    "mzt": ["methods/90-MZT专论23篇.md"],
    "patterns": ["patterns"],
    "lifelong": ["knowledge/终身参谋-思考引擎与档案.md",
                 "knowledge/终身参谋-示例四篇.md",
                 "knowledge/终身参谋-两版技能文档.md"],
    "thinking": ["knowledge/终身参谋-思考引擎与档案.md"],
    "product": ["knowledge/产品-36场景手册.md", "knowledge/方法补遗-原始框架与推理.md"],
    "wisdom": ["knowledge/创业-109条详解.md"],
    "cross": ["knowledge/跨学科-189模型与理论根基.md", "knowledge/跨学科-示例与评审.md"],
    "mindwiki": ["knowledge/多专家-10位专家.md"],
    "mao-chiang": ["knowledge/毛蒋-毛泽东框架.md", "knowledge/毛蒋-蒋介石框架.md"],
    "debates": ["knowledge/毛蒋-辩论示例与提示词.md"],
    "marx": ["knowledge/马克思-结构分析引擎.md", "knowledge/马克思-第一人称视角.md"],
    "xinqingnian": ["knowledge/追问澄清-协议与方法.md", "knowledge/追问澄清-风险与场景.md"],
    "situation": ["knowledge/局面教练-四族模型.md"],
    "redbook": ["knowledge/刷题-训练资料.md"],
    "knowledge": ["knowledge"],
    "full": ["full"],
    "core": ["core"],
    "modules": ["modules"],
    "other": ["knowledge", "methods", "patterns"],
}
TEXT_EXT = {".md", ".markdown", ".txt", ".yaml", ".yml", ".jsonl"}


def _reconf():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass


def _scope_paths(scopes):
    out = []
    for sc in scopes:
        if sc not in SCOPES:
            continue
        for rel in SCOPES[sc]:
            p = os.path.join(REF, rel)
            if os.path.exists(p):
                out.append(p)
    return out


def _iter_files(paths):
    seen = set()
    for p in paths:
        if os.path.isfile(p):
            files = [p]
        else:
            files = []
            for dp, dn, fn in os.walk(p):
                dn[:] = [d for d in dn if d not in (".git", "__pycache__")]
                for f in sorted(fn):
                    if os.path.splitext(f)[1].lower() in TEXT_EXT:
                        files.append(os.path.join(dp, f))
        for fp in sorted(files):
            if fp not in seen:
                seen.add(fp)
                yield fp


def search(terms, scopes, limit=12, context=0, max_text=160):
    hits = []
    for fp in _iter_files(_scope_paths(scopes)):
        try:
            lines = open(fp, encoding="utf-8", errors="ignore").read().splitlines()
        except OSError:
            continue
        for i, line in enumerate(lines):
            if all(t in line for t in terms):
                rel = os.path.relpath(fp, SKILL_ROOT).replace(os.sep, "/")
                ctx = []
                if context:
                    for j in range(max(0, i - context), min(len(lines), i + context + 1)):
                        if j != i:
                            ctx.append(lines[j].strip()[:max_text])
                text = line.strip()
                if len(text) > max_text:
                    text = text[:max_text] + "…"
                hits.append({"file": rel, "line": i + 1, "text": text, "context": ctx})
                if len(hits) >= limit:
                    return hits
    return hits


def titles(terms, scopes, limit=30):
    """在 Markdown 标题 / 卡名 / 文件名中找。"""
    out = []
    for fp in _iter_files(_scope_paths(scopes)):
        rel = os.path.relpath(fp, SKILL_ROOT).replace(os.sep, "/")
        base = os.path.basename(fp)
        if all(t in base for t in terms):
            out.append({"file": rel, "line": 0, "text": base})
        try:
            for i, line in enumerate(open(fp, encoding="utf-8", errors="ignore"), 1):
                if re.match(r"^#{1,4}\s", line) and all(t in line for t in terms):
                    out.append({"file": rel, "line": i, "text": line.strip("# \n")})
                    if len(out) >= limit:
                        return out
        except OSError:
            continue
    return out


def main():
    _reconf()
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return

    def opt(name, default=None):
        if name in a:
            i = a.index(name)
            if i + 1 < len(a):
                return a[i + 1]
        return default

    def vals_after(flag):
        out = []
        for x in a[a.index(flag) + 1:]:
            if x.startswith("--"):
                break
            out.append(x)
        return out

    if a[0] == "--list-scopes":
        for k in sorted(SCOPES):
            ps = [p for p in _scope_paths([k])]
            n = sum(1 for _ in _iter_files(ps))
            print(f"{k:16s} {n:4d} 文件  ({', '.join(SCOPES[k])})")
        return
    if a[0] == "--files":
        sc = a[1] if len(a) > 1 else "patterns"
        for fp in _iter_files(_scope_paths([sc])):
            print(os.path.relpath(fp, SKILL_ROOT).replace(os.sep, "/"))
        return

    scopes_opt = opt("--scope", "all")
    scopes = list(SCOPES) if scopes_opt == "all" else [s.strip() for s in scopes_opt.split(",") if s.strip()]
    limit = int(opt("--limit", 12))
    context = int(opt("--context", 0))

    if a[0] == "--search" and len(a) > 1:
        terms = vals_after("--search")
        hits = search(terms, scopes, limit=limit, context=context)
        print(f"[深库检索] {' + '.join(terms)}  scope={','.join(scopes)}  命中 {len(hits)}（最多 {limit}）\n")
        for h in hits:
            print(f"> {h['file']}:{h['line']}  {h['text']}")
            for c in h.get("context", []):
                print(f"    · {c}")
    elif a[0] == "--titles" and len(a) > 1:
        terms = vals_after("--titles")
        hits = titles(terms, scopes, limit=limit)
        print(f"[标题检索] {' + '.join(terms)}  命中 {len(hits)}\n")
        for h in hits:
            print(f"> {h['file']}:{h['line']}  {h['text']}")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
