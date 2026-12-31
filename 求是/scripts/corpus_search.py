# -*- coding: utf-8 -*-
"""原文库检索：段落 ID 引用 + 全文检索 + 引文核对（纯离线、零第三方依赖）。

ID 格式：「篇名:行号」，如 矛盾论:12（篇名 = 原文库 index.json 里的 slug，行号 = 文件内 1-based 行号）。

用法：
  python scripts/corpus_search.py --build-index
      扫描原文库，生成元数据索引（篇名 → 文件 / 卷次 / 行数 / 指纹）
  python scripts/corpus_search.py --passage-id 矛盾论:12 [--context 2]
      按 ID 原样返回该行 + 上下文 + 出处（卷次 / 文件）
  python scripts/corpus_search.py --search 没有调查 发言权 [--volume 第一卷] [--limit 10]
      全文检索（多个关键词需同行全部命中），返回带 ID 的命中
  python scripts/corpus_search.py --quote "没有调查，没有发言权"
      核对一句引文是否在库中（忽略标点/空白/异体字，支持「……」分段）
  python scripts/corpus_search.py --titles 矛盾
      按关键词搜篇名
  python scripts/corpus_search.py --books
      列出已索引篇目（篇名 / 卷次 / 行数）
  python scripts/corpus_search.py --validate
      校验索引与语料一致，并抽样复核

引用纪律：外部呈现只写《篇名》；内部记录或复核写「篇名:行号」。查不到就写「未核到原文」，不得编造。
"""
import os
import re
import sys
import json
import hashlib

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import corpus


def _reconf():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass


_INDEX_NAME = ".corpus_index.json"
_cache = {"dir": None, "index": None}


def corpus_dir():
    if _cache["dir"] is None:
        _cache["dir"] = corpus.resolve() or ""
    return _cache["dir"]


def _index_path():
    d = corpus_dir()
    return os.path.join(d, _INDEX_NAME) if d else None


def _meta():
    d = corpus_dir()
    if not d:
        return {}
    try:
        with open(os.path.join(d, "index.json"), encoding="utf-8") as fp:
            return json.load(fp)
    except Exception:
        return {}


def build_index():
    d = corpus_dir()
    if not d:
        raise SystemExit("未找到原文库 求是原文库：请确认能访问 https://github.com/bansheng-dotcom/qiushi-skill 的 求是原文库/，或设置 QIUSHI_CORPUS 指向本地目录。")
    meta = _meta()
    by_file = {a["file"]: a for a in meta.get("articles", [])}
    idx = {"corpus": d, "edition": meta.get("editions", []), "articles": {}}
    for dp, _dn, fn in os.walk(os.path.join(d, "volumes")):
        for f in sorted(fn):
            if not f.endswith(".md"):
                continue
            fp = os.path.join(dp, f)
            rel = os.path.relpath(fp, d).replace(os.sep, "/")
            a = by_file.get(rel, {})
            slug = a.get("slug") or re.sub(r"^\d+-", "", f[:-3])
            try:
                raw = open(fp, encoding="utf-8").read()
            except Exception as e:
                print(f"  [跳过] {rel}: {e}", file=sys.stderr)
                continue
            idx["articles"][slug] = {
                "file": rel,
                "volume": a.get("volume", ""),
                "edition": a.get("edition", ""),
                "lines": len(raw.splitlines()),
                "chars": len(raw),
                "sha1": hashlib.sha1(raw.encode("utf-8")).hexdigest()[:12],
            }
    ip = _index_path()
    try:
        with open(ip, "w", encoding="utf-8") as fp:
            json.dump(idx, fp, ensure_ascii=False, indent=1)
    except OSError:
        # 语料只读时退到临时目录
        ip = os.path.join(os.path.dirname(ip), ".cache", _INDEX_NAME)
        os.makedirs(os.path.dirname(ip), exist_ok=True)
        with open(ip, "w", encoding="utf-8") as fp:
            json.dump(idx, fp, ensure_ascii=False, indent=1)
    _cache["index"] = idx
    return idx


def load_index():
    if _cache["index"] is not None:
        return _cache["index"]
    ip = _index_path()
    idx = None
    if ip and os.path.exists(ip):
        try:
            idx = json.load(open(ip, encoding="utf-8"))
        except Exception:
            idx = None
    if not idx:
        idx = build_index()
    return idx


def article_path(slug):
    idx = load_index()
    meta = idx["articles"].get(slug)
    if not meta:
        return None
    return os.path.join(corpus_dir(), meta["file"])


def _parse_id(pid):
    m = re.match(r"^(.+?):(\d+)$", pid.strip())
    if not m:
        return None, None
    return m.group(1).strip(), int(m.group(2))


def passage(pid, context=1):
    idx = load_index()
    slug, line = _parse_id(pid)
    if slug is None or slug not in idx["articles"]:
        return None
    meta = idx["articles"][slug]
    fp = os.path.join(corpus_dir(), meta["file"])
    try:
        lines = open(fp, encoding="utf-8").read().splitlines()
    except Exception:
        return None
    if not (1 <= line <= len(lines)):
        return None
    before = lines[max(0, line - 1 - context):line - 1]
    after = lines[line:line + context]
    return {"slug": slug, "line": line, "text": lines[line - 1],
            "before": before, "after": after, "meta": meta, "file": fp}


def _article_lines(meta):
    fp = os.path.join(corpus_dir(), meta["file"])
    return open(fp, encoding="utf-8").read().splitlines()


def search(terms, volume=None, slug_kw=None, limit=10, max_text=140):
    idx = load_index()
    if isinstance(terms, str):
        terms = terms.split()
    out = []
    for slug, meta in idx["articles"].items():
        if volume and volume not in meta.get("volume", "") and volume not in meta.get("edition", ""):
            continue
        if slug_kw and slug_kw not in slug:
            continue
        try:
            lines = _article_lines(meta)
        except Exception:
            continue
        for i, line in enumerate(lines, 1):
            if all(t in line for t in terms):
                text = line.strip()
                if max_text and len(text) > max_text:
                    text = text[:max_text] + "…"
                out.append({"id": f"{slug}:{i}", "slug": slug, "line": i,
                            "volume": meta.get("volume", ""), "text": text})
                if len(out) >= limit:
                    return out
    return out


_PUNCT = re.compile(r"[\s\u3000，,。.；;：:！!？?、‘’“”\"'‘’（）()《》〈〉【】\[\]「」『』—\-…·．~～*#>`]+|〔\d+〕")


def _clean(s):
    s = _PUNCT.sub("", s)
    # 常见异体字统一，避免因“那末/那么”“甚么/什么”误判未核到
    for a, b in (("那末", "那么"), ("那麽", "那么"), ("甚麽", "什么"), ("麼", "么")):
        s = s.replace(a, b)
    return s


def quote_check(q, limit=6):
    """核对引文：忽略标点/空白，支持「……」分段（各段须在同一篇内按序出现）。"""
    idx = load_index()
    segs_raw = re.split(r"…+|\.{3,}", q)
    segs = [s for s in (_clean(x) for x in segs_raw) if s]
    if not segs:
        return []
    hits = []
    for slug, meta in idx["articles"].items():
        try:
            raw = open(os.path.join(corpus_dir(), meta["file"]), encoding="utf-8").read()
        except Exception:
            continue
        # 逐行清洗并记录每段清洗文本起止行号
        line_map = []
        parts = []
        pos = 0
        for ln, line in enumerate(raw.splitlines(), 1):
            c = _clean(line)
            parts.append(c)
            line_map.extend([ln] * len(c))
            pos += len(c)
        cleaned = "".join(parts)
        start = 0
        ok = True
        hit_line = None
        for s in segs:
            j = cleaned.find(s, start)
            if j < 0:
                ok = False
                break
            if hit_line is None:
                hit_line = line_map[j]
            start = j + len(s)
        if ok:
            hits.append({"id": f"{slug}:{hit_line}", "slug": slug, "line": hit_line,
                         "volume": meta.get("volume", ""), "edition": meta.get("edition", "")})
            if len(hits) >= limit:
                break
    return hits


def validate():
    idx = load_index()
    issues = []
    files = []
    for dp, _dn, fn in os.walk(os.path.join(corpus_dir(), "volumes")):
        files += [os.path.relpath(os.path.join(dp, f), corpus_dir()).replace(os.sep, "/")
                  for f in fn if f.endswith(".md")]
    if set(files) != {m["file"] for m in idx["articles"].values()}:
        issues.append(f"索引与语料文件数不一致（索引 {len(idx['articles'])} / 语料 {len(files)}），请 --build-index 重建")
    # index.json editions 里写的篇数合计必须等于实际篇数（防止元数据与实际脱节）
    editions = _meta().get("editions", [])
    declared = [int(x) for e in editions for x in re.findall(r"(\d+)\s*篇", e)]
    if declared and sum(declared) != len(idx["articles"]):
        issues.append(f"index.json editions 声明篇数合计 {sum(declared)} 与实际 {len(idx['articles'])} 不一致，请修正元数据")
    # 抽样复核：覆盖多卷次、多作者（毛选 + 马恩列原典 + 诗词 + 党史文献）
    samples = [
        ("矛盾论:1", "矛盾论"),
        ("共产党宣言:1", "共产党宣言"),
        ("毛泽东诗词（1949年前公版集）:1", "毛泽东诗词"),
        ("关于若干历史问题的决议:1", "关于若干历史问题的决议"),
    ]
    for sample, kw in samples:
        p = passage(sample)
        if not p:
            issues.append(f"抽样复核失败：{sample}")
        elif kw not in p["text"]:
            issues.append(f"抽样内容不符：{sample} -> {p['text'][:30]}")
    # 引文核对：毛选 + 宣言 + 诗词 各抽一句
    for q in ("没有调查，没有发言权", "一个幽灵，共产主义的幽灵", "雄关漫道真如铁"):
        if not quote_check(q):
            issues.append(f"引文核对抽样失败：{q}")
    # 文件指纹校验（抽样 4 篇，跨卷次）：语料被改动而未重建索引时报错
    for slug in ("矛盾论", "实践论", "反对本本主义", "共产党宣言"):
        meta = idx["articles"].get(slug)
        if not meta:
            continue
        fp = os.path.join(corpus_dir(), meta["file"])
        try:
            sha = hashlib.sha1(open(fp, encoding="utf-8").read().encode("utf-8")).hexdigest()[:12]
            if meta.get("sha1") and sha != meta["sha1"]:
                issues.append(f"文件指纹不一致：{slug}（语料已改动，请 --build-index 重建）")
        except OSError:
            issues.append(f"文件不可读：{meta['file']}")
    return {"ok": not issues,
            "articles": len(idx["articles"]), "issues": issues}


def _fmt(p):
    lines = []
    for i, t in zip(range(p["line"] - len(p["before"]), p["line"]), p["before"]):
        lines.append(f"  {p['slug']}:{i}  {t}")
    lines.append(f"> {p['slug']}:{p['line']}  {p['text']}")
    for i, t in zip(range(p["line"] + 1, p["line"] + 1 + len(p["after"])), p["after"]):
        lines.append(f"  {p['slug']}:{i}  {t}")
    m = p["meta"]
    lines.append(f"\n[出处] 《{p['slug']}》｜{m.get('volume', '')}｜{m.get('edition', '')}\n       {p['file']}")
    return "\n".join(lines)


def main():
    _reconf()
    a = sys.argv[1:]
    if not a:
        print(__doc__)
        return
    cmd = a[0]

    def opt(name, default=None):
        if name in a:
            i = a.index(name)
            if i + 1 < len(a):
                return a[i + 1]
        return default

    if cmd == "--build-index":
        idx = build_index()
        print(f"[索引] 已索引 {len(idx['articles'])} 篇 → {_index_path()}")
    elif cmd == "--passage-id" and len(a) >= 2:
        ctx = int(opt("--context", 1))
        p = passage(a[1], context=ctx)
        print(_fmt(p) if p else f"[未命中] {a[1]}")
    elif cmd == "--search" and len(a) >= 2:
        # 收集 --search 后的所有非选项参数作为关键词
        terms = []
        for x in a[1:]:
            if x.startswith("--"):
                break
            terms.append(x)
        hits = search(terms, volume=opt("--volume"), slug_kw=opt("--title"),
                      limit=int(opt("--limit", 10)))
        print(f"[检索] {' + '.join(terms)} 命中 {len(hits)} 行（最多 {opt('--limit', 10)}）\n")
        for h in hits:
            print(f"> {h['id']}  [{h['volume']}]  {h['text']}")
    elif cmd == "--quote" and len(a) >= 2:
        hits = quote_check(a[1])
        if hits:
            print(f"[核对] 命中 {len(hits)} 篇（引用时请再读上下文确认语气与语境）")
            for h in hits:
                print(f"> {h['id']}  [{h['volume']}｜{h.get('edition', '')}]")
        else:
            print("[核对] 未核到原文：不得加引号当作毛泽东原话，请改为转述并注明未核到。")
    elif cmd == "--titles" and len(a) >= 2:
        kw = a[1]
        idx = load_index()
        n = 0
        for slug, m in idx["articles"].items():
            if kw in slug:
                print(f"{slug}\t{m['volume']}\t{m['lines']} 行")
                n += 1
        print(f"[篇名] 含「{kw}」共 {n} 篇" if n else f"[篇名] 无匹配：{kw}")
    elif cmd == "--books":
        idx = load_index()
        for slug, m in sorted(idx["articles"].items()):
            print(f"{slug}\t{m['volume']}\t{m['lines']} 行")
    elif cmd == "--validate":
        r = validate()
        print(f"[校验] {'通过' if r['ok'] else '未通过'}（{r['articles']} 篇）")
        for i in r["issues"]:
            print(f"  ✗ {i}")
    elif cmd == "--stats":
        idx = load_index()
        vols, eds = {}, {}
        for m in idx["articles"].values():
            vols[m.get("volume", "?")] = vols.get(m.get("volume", "?"), 0) + 1
            eds[m.get("edition", "?")] = eds.get(m.get("edition", "?"), 0) + 1
        print(f"[统计] 共 {len(idx['articles'])} 篇")
        for k in sorted(vols):
            print(f"  {k}: {vols[k]} 篇")
        print("版本分布：")
        for k, v in eds.items():
            print(f"  {k}: {v} 篇")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
