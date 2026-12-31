# -*- coding: utf-8 -*-
"""求同存异：为 45 条「同」（methods）挂上「异」（源版本），生成存异表 + 机读索引。

- 同：`references/methods/00-方法索引.md` 的 45 条（同主题多版合并后的唯一主条目）。
- 异：`references/full/*.md` 里同一主题的源版本（各库自己的写法/边界/案例）。
输出：references/index/converge_map.json + references/routing/求同存异表.md
用法：python scripts/converge_build.py
"""
import os
import re
import sys
import json

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(HERE, ".."))
REF = os.path.join(SKILL_ROOT, "references")
FULL = os.path.join(REF, "full")
IDX = os.path.join(REF, "index")

STOP = {"法", "的", "与", "和", "及", "—", "–", "/", "（", "）", "(", ")"}


def _reconf():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass


def methods():
    """解析 00-方法索引.md 的 45 行 → [{no,name,q,file}]"""
    out = []
    p = os.path.join(REF, "methods", "00-方法索引.md")
    for line in open(p, encoding="utf-8"):
        m = re.match(r"^\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*`([^`]+)`\s*\|", line.strip())
        if m:
            out.append({"no": int(m.group(1)), "name": m.group(2).strip(),
                        "q": m.group(3).strip(), "file": m.group(5).strip()})
    return out


def full_sections():
    """把 full/*.md 切成 (repo, rel, text) 段。"""
    secs = []
    if not os.path.isdir(FULL):
        return secs
    for f in sorted(os.listdir(FULL)):
        if not f.endswith(".md") or f.startswith("00-"):
            continue
        repo = f[:-3]
        t = open(os.path.join(FULL, f), encoding="utf-8").read()
        parts = re.split(r"^## `([^`]+)`（\d+ KB）\s*$", t, flags=re.M)
        # parts: [header, rel1, text1, rel2, text2, ...]
        for i in range(1, len(parts) - 1, 2):
            secs.append((repo, parts[i].strip(), parts[i + 1]))
    return secs


def keywords(name):
    """从方法名里取用于匹配的关键词（去虚词、拆 / 与 、）"""
    parts = re.split(r"\s*[/、]\s*", name)
    kws = []
    for p in parts:
        p = re.sub(r"[（(].*?[)）]", "", p).strip()
        p = p.replace(" ", "")
        if len(p) >= 2:
            kws.append(p)
            if len(p) > 4:
                kws.append(p[:4])
    return list(dict.fromkeys(kws))


def is_card(rel):
    """只认「方法卡」类源文件，过滤 glossary/index/cases 等噪音。"""
    r = rel.replace("\\", "/")
    if "/skills/" in r and r.endswith("SKILL.md"):
        return True
    if "methodologies/" in r:
        return True
    if "references/methods/" in r:
        return True
    if "method-cards" in r:
        return True
    if "/commands/" in r:
        return True
    if re.match(r"^references/\d\d-", r):
        return True
    return False


def build():
    ms = methods()
    secs = [s for s in full_sections() if is_card(s[1])]
    out = []
    for m in ms:
        kws = keywords(m["name"])
        hits = []
        for repo, rel, text in secs:
            c = sum(text.count(k) for k in kws)
            if c >= 2:
                hits.append((c, repo, rel))
        hits.sort(key=lambda x: -x[0])
        variants = [{"repo": r, "file": f} for _, r, f in hits[:12]]
        out.append({"no": m["no"], "name": m["name"], "q": m["q"], "file": m["file"],
                    "variants": variants, "variant_count": len(hits)})
    data = {"generated_methods": len(out), "methods": out}
    os.makedirs(IDX, exist_ok=True)
    with open(os.path.join(IDX, "converge_map.json"), "w", encoding="utf-8") as fp:
        json.dump(data, fp, ensure_ascii=False, indent=1)
    return data


def write_table(data):
    lines = []
    lines.append("# 求同存异表（45 条「同」× 各源版本「异」）\n")
    lines.append("> **求同**：`references/methods/00-方法索引.md` 的 45 条（同主题多版合并后的**唯一**主条目）。**运行时默认只给「同」**。")
    lines.append("> **存异**：`references/full/` 里同主题的源版本（各库自己的写法、边界、案例）。**异不是第二答案，是「同」的条件补充**。")
    lines.append("> 裁决协议：`references/protocols/converge.md`。本表由 `python scripts/converge_build.py` 生成（按方法名在 `full/` 中匹配，非穷举）。\n")
    lines.append("| # | 同（主条目） | 异（源版本，按命中排序，最多 12） | 源版本数 | 怎么取异 |")
    lines.append("|---|---|---|---:|---|")
    for m in data["methods"]:
        vs = m["variants"]
        vtxt = "；".join(f"`{v['repo']}`:{v['file'].split('/')[-1]}" for v in vs[:6])
        if m["variant_count"] > 6:
            vtxt += " …"
        lines.append(f"| {m['no']} | {m['name']}（`{m['file']}`） | {vtxt or '—'} | {m['variant_count']} | 默认用「同」；命中边界/条件时看对应源版本 |")
    lines.append("\n## 取异规则（写死的三条）\n")
    lines.append("1. **默认只给「同」**：`methods/` 那一条是唯一主答案；主答案之外最多加 1 个辅助方法。")
    lines.append("2. **以下三种情况才取「异」**：① 主条目「边界」写明转出；② 用户条件正好对应某源版本独有条件；③ 用户点名要某家说法 / 原话。")
    lines.append("3. **取异写法**：一行「变体（异）：…（仅当…时用）」。**禁止**把 A1 / A2 / A1+ 并列摆出来让用户自己选。")
    with open(os.path.join(REF, "routing", "求同存异表.md"), "w", encoding="utf-8") as fp:
        fp.write("\n".join(lines) + "\n")


def main():
    _reconf()
    d = build()
    write_table(d)
    nz = sum(1 for m in d["methods"] if m["variant_count"] > 0)
    print(f"求同存异：45 条同；有源版本可引的 {nz}/45；共挂源版本 {sum(m['variant_count'] for m in d['methods'])} 条")
    print("已写 references/index/converge_map.json + references/routing/求同存异表.md")


if __name__ == "__main__":
    main()
