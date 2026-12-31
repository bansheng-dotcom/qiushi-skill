# -*- coding: utf-8 -*-
"""资产吸收层：把源技能里「非知识文本」的可操作资产收进 references/assets/。

与 absorb_full.py 的分工：
  - absorb_full.py  收知识全文（.md/.txt/.json/.yaml 等，原样合并为每源一个文件）
  - absorb_assets.py 收操作资产（报告样例 HTML、提示词工程、debate_arena、CLI、质检脚本、工具集）

只收白名单目录，避免把仓库工程件（站点构建、前端 App、模型微调数据）带进来。

用法：python scripts/absorb_assets.py [--src <源技能目录>] [--dry]
输出：references/assets/<repo>/<相对路径> + references/assets/00-索引.md + references/index/assets_absorb.json
"""
import os
import sys
import json
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(HERE, ".."))
REF = os.path.join(SKILL_ROOT, "references")
OUT = os.path.join(REF, "assets")
W_DEFAULT = os.path.abspath(os.path.join(SKILL_ROOT, "..", "伟人"))

# repo -> [(目录, 说明, 允许的后缀)]；后缀为 None 表示全部文本资产
INCLUDE = [
    ("maoxuan-product-agent", "docs/cases", "产品决策 13 个 HTML 案例（报告级产出样例）", (".html",)),
    ("maoxuan-product-agent", "evaluation", "产品决策评测样例与设计说明（含正/反例输出）", (".md",)),
    ("maoxuan-product-agent", "product-decision-agent", "产品决策质检脚本与平台配置（Markdown 正文已在 full/）", (".py", ".yaml", ".yml")),
    ("mao-chiang-wisdom-skills", "debate_arena", "毛蒋辩论场编排器：角色提示词 / schema / 样例", None),
    ("mao-skill", "tools", "六层认知架构工具集（概念词典、检索器、方法执行器）", (".py", ".json")),
    ("redbook", "redbook-cli", "刷题助手 CLI（含解题提示词模板）", None),
    ("cross-disciplinary-models", "bin", "跨学科模型 CLI 与检核器（catalog / engine / review / check-output）", (".js", ".html", ".json")),
    ("mao-situation-coach", "skill/mao-situation-coach/scripts", "局面教练内容校验脚本", (".py",)),
    ("mao-situation-coach", "skill/mao-situation-coach/agents", "局面教练平台配置", (".yaml", ".yml")),
    ("xinqingnian-skill", "references/html-output", "HTML 报告模板（可视化报告规范配套模板）", (".html",)),
    ("xinqingnian-skill", "examples", "HTML 报告样例（组织分叉案例报告）", (".html",)),
    ("xinqingnian-skill", "scripts", "HTML 报告校验脚本（quick_validate.py）", (".py",)),
]

SKIP_NAMES = {"LICENSE", ".gitignore", ".gitattributes", "__pycache__", ".DS_Store"}
SKIP_EXT = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".pyc", ".woff", ".ttf", ".zip"}
MAX_BYTES = 512 * 1024


def build(src=W_DEFAULT, dry=False):
    manifest = {"src": src, "items": []}
    total_files = total_bytes = 0
    if not dry:
        os.makedirs(OUT, exist_ok=True)
    for repo, sub, desc, exts in INCLUDE:
        base = os.path.join(src, repo, sub)
        if not os.path.isdir(base):
            manifest["items"].append({"repo": repo, "sub": sub, "desc": desc, "files": 0, "kb": 0, "missing": True})
            continue
        dest_root = os.path.join(OUT, repo, sub)
        files = 0
        size = 0
        for dp, dn, fn in os.walk(base):
            dn[:] = [d for d in dn if d not in SKIP_NAMES]
            for f in sorted(fn):
                if f in SKIP_NAMES:
                    continue
                ext = os.path.splitext(f)[1].lower()
                if ext in SKIP_EXT:
                    continue
                if exts is not None and ext not in exts:
                    continue
                fp = os.path.join(dp, f)
                if os.path.getsize(fp) > MAX_BYTES:
                    continue
                rel = os.path.relpath(fp, base)
                dst = os.path.join(dest_root, rel)
                if not dry:
                    os.makedirs(os.path.dirname(dst), exist_ok=True)
                    shutil.copyfile(fp, dst)
                files += 1
                size += os.path.getsize(fp)
        total_files += files
        total_bytes += size
        manifest["items"].append({"repo": repo, "sub": sub, "desc": desc, "files": files, "kb": round(size / 1024, 1)})
    manifest["total"] = {"files": total_files, "kb": round(total_bytes / 1024, 1)}
    if not dry:
        lines = [
            "# references/assets · 操作资产索引",
            "",
            "> 由 `python scripts/absorb_assets.py` 从 `../伟人` 白名单目录原样复制，未删改。",
            "> 与 `full/`（知识全文）、`knowledge/`（重写精要）互补：这里放的是**能直接照着干的资产**——报告样例、提示词工程、工具与质检脚本。",
            "",
            "| 源技能 | 目录 | 吸收 | 文件 | 大小 | 说明 |",
            "|---|---|---:|---:|---:|---|",
        ]
        for it in manifest["items"]:
            if it.get("missing"):
                lines.append(f"| `{it['repo']}` | `{it['sub']}` | 缺失 | 0 | 0 KB | {it['desc']} |")
            else:
                lines.append(f"| `{it['repo']}` | `{it['sub']}` | `assets/{it['repo']}/{it['sub']}/` | {it['files']} | {it['kb']} KB | {it['desc']} |")
        lines.append("")
        lines.append(f"**合计**：{total_files} 个文件 / {round(total_bytes / 1024, 1)} KB。")
        lines.append("")
        lines.append("未收的工程件（判断为与回答产出无关）：`Maoxuan-Changzheng` 前端 tsx 应用、`redbook` 微调数据与扩展、`qiushi-skill` 安装器、各仓库站点/评测日志/评测夹具（逐项归因见 `evals/fusion/残差归因.md`）。")
        with open(os.path.join(OUT, "00-索引.md"), "w", encoding="utf-8") as f:
            f.write("\n".join(lines) + "\n")
        with open(os.path.join(REF, "index", "assets_absorb.json"), "w", encoding="utf-8") as f:
            json.dump(manifest, f, ensure_ascii=False, indent=1)
    return manifest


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
    print("==== 资产吸收 ====")
    for it in r["items"]:
        if it.get("missing"):
            print(f"{it['repo']}/{it['sub']}  缺失")
        else:
            print(f"{it['repo']}/{it['sub']}: {it['files']} 文件 / {it['kb']} KB")
    print(f"合计：{r['total']['files']} 文件 / {r['total']['kb']} KB")
    print("dry-run" if dry else "已写入 references/assets/ 与 references/index/assets_absorb.json")


if __name__ == "__main__":
    main()
