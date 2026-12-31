# -*- coding: utf-8 -*-
"""技能一键自检：结构 / 引用路径 / 原文库 / 用例。

用法：python evals/check.py
退出码 0 表示全部通过。
"""
import os
import re
import sys
import json

SKILL_ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(SKILL_ROOT, "scripts"))
import corpus          # noqa: E402
import corpus_search   # noqa: E402

for _s in (sys.stdout, sys.stderr):
    try:
        _s.reconfigure(encoding="utf-8")
    except Exception:
        pass


def read(rel):
    return open(os.path.join(SKILL_ROOT, rel), encoding="utf-8").read()


def check_structure():
    errs = []
    skill = read("SKILL.md")
    m = re.match(r"^---\n(.*?)\n---\n", skill, re.S)
    if not m:
        errs.append("SKILL.md 缺少 frontmatter")
    else:
        fm = m.group(1)
        for k in ("name:", "description:", "version:"):
            if k not in fm:
                errs.append(f"frontmatter 缺少 {k}")
        if "默认自动触发" not in fm:
            errs.append("frontmatter description 未声明自动触发")
    required = [
        "references/core/01-实事求是.md",
        "references/core/02-矛盾论.md",
        "references/core/03-实践论与调查研究.md",
        "references/core/04-持久战与力量阶段.md",
        "references/core/05-统一战线与群众路线.md",
        "references/core/06-战略战术.md",
        "references/core/07-组织建设与自我批评.md",
        "references/core/08-辩证法工具箱.md",
        "references/core/09-表达DNA与教员模式.md",
        "references/core/10-边界与伦理.md",
        "references/core/11-思维引擎与决策工作流.md",
        "references/core/12-名篇推理链.md",
        "references/methods/00-方法索引.md",
        "references/methods/01-认识与事实.md",
        "references/methods/02-矛盾与定性.md",
        "references/methods/03-力量与联盟.md",
        "references/methods/04-战略与节奏.md",
        "references/methods/05-资源与突破.md",
        "references/methods/06-组织与复盘.md",
        "references/methods/90-MZT专论23篇.md",
        "references/patterns/INDEX.md",
        "references/patterns/DZ.md",
        "references/patterns/ZZ.md",
        "references/routing/场景路由表.md",
        "references/routing/思维模式卡速查.md",
        "references/routing/终身参谋方法卡28.md",
        "references/routing/决策案例速查.md",
        "references/routing/库外引文清单.md",
        "references/routing/反模式对照表.md",
        "references/routing/深库导航.md",
        "references/routing/原文库地图.md",
        "references/routing/口径统一表.md",
        "references/templates/输出模板.md",
        "references/templates/写作样例.md",
        "references/modules/产品决策.md",
        "references/modules/创业顾问.md",
        "references/modules/创业顾问-条目索引.md",
        "references/modules/刷题教练.md",
        "references/modules/多专家会诊.md",
        "references/modules/多专家会诊-专家卡速查.md",
        "references/modules/毛蒋辩论场.md",
        "references/modules/马克思结构分析.md",
        "references/modules/跨学科模型.md",
        "references/modules/跨学科模型-速查表.md",
        "references/modules/汇报与讲话.md",
        "references/modules/终身参谋-思想库.md",
        "scripts/corpus.py",
        "scripts/corpus_search.py",
        "scripts/archive_search.py",
        "scripts/search_all.py",
        "tests/test_scripts.py",
        "evals/cases.jsonl",
        "evals/benchmark/questions.jsonl",
        "evals/benchmark/trigger_cases.jsonl",
        "evals/benchmark/trigger_dialogue_cases.jsonl",
        "evals/benchmark/FROZEN.sha256",
        "evals/benchmark/FROZEN.md",
        "evals/benchmark/pending_revisions.md",
        "evals/benchmark/rubric.md",
        "evals/benchmark/score.py",
        "evals/benchmark/trigger_score.py",
        "evals/feedback/README.md",
        "CHANGELOG.md",
        "install.ps1",
        "README.md",
        "references/knowledge/产品-36场景手册.md",
        "references/knowledge/创业-109条详解.md",
        "references/knowledge/刷题-训练资料.md",
        "references/knowledge/多专家-10位专家.md",
        "references/knowledge/局面教练-四族模型.md",
        "references/knowledge/方法补遗-原始框架与推理.md",
        "references/knowledge/毛蒋-毛泽东框架.md",
        "references/knowledge/毛蒋-蒋介石框架.md",
        "references/knowledge/毛蒋-辩论示例与提示词.md",
        "references/knowledge/毛选-著作摘编.md",
        "references/knowledge/终身参谋-两版技能文档.md",
        "references/knowledge/终身参谋-思考引擎与档案.md",
        "references/knowledge/终身参谋-示例四篇.md",
        "references/knowledge/表达与汇报-场景写法.md",
        "references/knowledge/跨学科-189模型与理论根基.md",
        "references/knowledge/跨学科-示例与评审.md",
        "references/knowledge/追问澄清-协议与方法.md",
        "references/knowledge/追问澄清-风险与场景.md",
        "references/knowledge/马克思-第一人称视角.md",
        "references/knowledge/马克思-结构分析引擎.md",
        "references/protocols/00-协议索引.md",
        "references/protocols/session-boot.md",
        "references/protocols/routing.md",
        "references/protocols/precheck.md",
        "references/protocols/gate-scan.md",
        "references/protocols/verdict.md",
        "references/protocols/output-modes.md",
        "references/protocols/stop.md",
        "references/protocols/continuity.md",
        "references/protocols/anti-decay.md",
        "references/protocols/feedback.md",
        "references/protocols/training.md",
        "references/decision_trees/triage.md",
        "references/decision_trees/decision_flow.md",
        "references/decision_trees/review_flow.md",
        "references/schemas/protocol.schema.json",
        "references/schemas/output.schema.json",
        "references/schemas/verdict.schema.json",
        "references/index/module_catalog.json",
        "references/index/trigger_map.json",
        "training/README.md",
        "training/00-训练路径.md",
        "scripts/qiushi.py",
        "references/full/00-索引.md",
        "scripts/absorb_full.py",
        "references/index/full_absorb.json",
        "references/assets/00-索引.md",
        "scripts/absorb_assets.py",
        "references/index/assets_absorb.json",
        "references/routing/源技能对标矩阵.md",
        "references/protocols/converge.md",
        "references/routing/求同存异表.md",
        "references/index/converge_map.json",
        "scripts/converge_build.py",
    ]
    for rel in required:
        if not os.path.exists(os.path.join(SKILL_ROOT, rel)):
            errs.append(f"缺少文件：{rel}")
    # 检查 SKILL.md 中写到的 references/ 与 scripts/ 路径是否存在
    for p in set(re.findall(r"`((?:references|scripts)/[^`\s]+?\.(?:md|py))`", skill)):
        if not os.path.exists(os.path.join(SKILL_ROOT, p)):
            errs.append(f"SKILL.md 引用了不存在的路径：{p}")
    # 检查核心文件里提到的 core/xx 与 archives 路径
    for dp, _dn, fn in os.walk(os.path.join(SKILL_ROOT, "references")):
        if "archives" in dp:
            continue
        for f in fn:
            if not f.endswith(".md"):
                continue
            text = open(os.path.join(dp, f), encoding="utf-8").read()
            for m2 in re.finditer(r"`(core/\d\d[^`]*?\.md)`", text):
                if not os.path.exists(os.path.join(SKILL_ROOT, "references", m2.group(1))):
                    errs.append(f"{os.path.relpath(os.path.join(dp, f), SKILL_ROOT)} 引用不存在：{m2.group(1)}")
    # 深库检索可用性
    try:
        import archive_search
        hits = archive_search.search(["集中兵力"], ["patterns"], limit=1)
        if not hits:
            errs.append("深库检索未命中 patterns（集中兵力）")
        th = archive_search.titles(["矛盾"], ["method-cards"], limit=3)
        if not th:
            errs.append("深库标题检索未命中 method-cards（矛盾）")
    except Exception as e:
        errs.append(f"深库检索异常：{e}")
    return errs


def check_links():
    """手写主层文档之间的路径引用必须存在；跳过通配/占位写法。
    只校验手写层（SKILL/README + core/modules/routing/templates + methods/00 索引）；
    knowledge/ patterns/ 与 methods 正文是并入的长文，内部仍保留原文交叉引用，不在此校验。"""
    errs = []
    docs = [os.path.join(SKILL_ROOT, "SKILL.md"), os.path.join(SKILL_ROOT, "README.md"),
            os.path.join(SKILL_ROOT, "references", "methods", "00-方法索引.md")]
    for d in ("core", "modules", "routing", "templates", "protocols", "decision_trees"):
        base = os.path.join(SKILL_ROOT, "references", d)
        for dp, _dn, fn in os.walk(base):
            for f in fn:
                if f.endswith(".md"):
                    docs.append(os.path.join(dp, f))
    pat = re.compile(r"`((?:references/|scripts/)?(?:core|modules|routing|templates|methods|knowledge|patterns|scripts|protocols|decision_trees|schemas|index|training|full)/[^`\s]+)`")
    bad = set()
    for doc in docs:
        text = open(doc, encoding="utf-8").read()
        for mm in pat.finditer(text):
            rel = mm.group(1).rstrip(".,;，。；")
            if any(ch in rel for ch in "*<>{}"):
                continue
            if not (rel.endswith((".md", ".py", ".json", ".yaml", ".jsonl", "/"))):
                continue
            cand = [os.path.join(SKILL_ROOT, rel), os.path.join(SKILL_ROOT, "references", rel)]
            if not any(os.path.exists(c) for c in cand):
                bad.add((os.path.relpath(doc, SKILL_ROOT), rel))
    for doc, rel in sorted(bad):
        errs.append(f"{doc} 引用不存在的路径：{rel}")
    return errs



def check_rewrite_quality():
    """重写质量门禁：methods 必须为求是体例（无源脚手架）；knowledge 手册层必须具备；模式卡带体例头。"""
    errs = []
    mdir = os.path.join(SKILL_ROOT, "references", "methods")
    forbid = ["R — 原文", "方法论骨架 (Interpretation)", "本skill", "此skill", "审计信息"]
    for f in sorted(os.listdir(mdir)):
        if not f.endswith(".md") or f.startswith("90-"):
            continue
        t = open(os.path.join(mdir, f), encoding="utf-8").read()
        for kw in forbid:
            if kw in t:
                errs.append(f"methods/{f} 残留源脚手架：{kw}")
    kdir = os.path.join(SKILL_ROOT, "references", "knowledge")
    for f in sorted(os.listdir(kdir)):
        if not f.endswith(".md") or f in ("毛选-著作摘编-原始资料附录.md", "毛选-著作摘编.md"):
            continue
        t = open(os.path.join(kdir, f), encoding="utf-8").read()
        if "## 细目（据资料整理" not in t:
            errs.append(f"knowledge/{f} 缺少细目（据资料整理）")
    pdir = os.path.join(SKILL_ROOT, "references", "patterns")
    dz = open(os.path.join(pdir, "DZ.md"), encoding="utf-8").read()
    if "【求是·思维模式卡·" not in dz:
        errs.append("patterns/DZ.md 缺少求是体例头")
    return errs

def check_protocol_layer():
    """协议层 / schemas / index / training 校验（v2.1.0 新增）。"""
    errs = []
    pdir = os.path.join(SKILL_ROOT, "references", "protocols")
    seen, n = set(), 0
    if not os.path.isdir(pdir):
        errs.append("缺少 references/protocols/")
    else:
        for f in sorted(os.listdir(pdir)):
            if not f.endswith(".md") or f.startswith("00-"):
                continue
            t = open(os.path.join(pdir, f), encoding="utf-8").read()
            m = re.match(r"^---\n(.*?)\n---\n", t, re.S)
            if not m:
                errs.append(f"protocols/{f} 缺少 frontmatter")
                continue
            fm = m.group(1)
            for k in ("protocol_id:", "title:", "triggers:", "priority:", "load_when:"):
                if k not in fm:
                    errs.append(f"protocols/{f} frontmatter 缺少 {k}")
            if "## 契约" not in t:
                errs.append(f"protocols/{f} 缺少「## 契约」")
            for k in ("用途", "触发", "输入证据", "步骤", "失败条件"):
                if k not in t:
                    errs.append(f"protocols/{f} 契约缺少「{k}」")
            pid = re.search(r"protocol_id:\s*(\S+)", fm)
            if pid:
                if pid.group(1) in seen:
                    errs.append(f"protocol_id 重复：{pid.group(1)}")
                seen.add(pid.group(1))
            n += 1
        if n < 10:
            errs.append(f"协议数量偏少：{n}")
    sdir = os.path.join(SKILL_ROOT, "references", "schemas")
    sn = 0
    if os.path.isdir(sdir):
        for f in sorted(os.listdir(sdir)):
            if f.endswith(".json"):
                sn += 1
                try:
                    json.load(open(os.path.join(sdir, f), encoding="utf-8"))
                except Exception as e:
                    errs.append(f"schemas/{f} 不是合法 JSON：{e}")
    if sn < 5:
        errs.append(f"schema 数量偏少：{sn}")
    for f in ("module_catalog.json", "trigger_map.json"):
        fp = os.path.join(SKILL_ROOT, "references", "index", f)
        if not os.path.exists(fp):
            errs.append(f"缺少 references/index/{f}")
        else:
            try:
                d = json.load(open(fp, encoding="utf-8"))
                if f == "module_catalog.json" and d.get("total", 0) < 50:
                    errs.append("module_catalog 条目偏少")
            except Exception as e:
                errs.append(f"index/{f} 无效：{e}")
    tdir = os.path.join(SKILL_ROOT, "training")
    if not os.path.isdir(tdir):
        errs.append("缺少 training/")
    else:
        names = os.listdir(tdir)
        for i in range(1, 9):
            if not any(x.startswith(f"第0{i}周") for x in names):
                errs.append(f"training/ 缺少第 {i} 周周包")
    return errs


def check_full_layer():
    """全量吸收层校验：references/full/ 下逐技能全文在位、吸收后 ≥ 源知识。"""
    errs = []
    fdir = os.path.join(SKILL_ROOT, "references", "full")
    if not os.path.isdir(fdir):
        return ["缺少 references/full/"]
    files = [f for f in os.listdir(fdir) if f.endswith(".md") and not f.startswith("00-")]
    if len(files) < 27:
        errs.append(f"full/ 技能全文文件偏少：{len(files)}")
    rep = os.path.join(SKILL_ROOT, "references", "index", "full_absorb.json")
    if not os.path.exists(rep):
        errs.append("缺少 references/index/full_absorb.json（运行 absorb_full.py）")
    else:
        try:
            d = json.load(open(rep, encoding="utf-8"))
            bad = [r["repo"] for r in d.get("repos", [])
                   if r.get("ratio") is not None and r["ratio"] < 1.0]
            if bad:
                errs.append(f"吸收比例 <1.0 的技能：{bad[:5]}")
            if d.get("total", {}).get("out_kb", 0) < d.get("total", {}).get("know_kb", 0):
                errs.append("吸收总量小于源知识总量")
        except Exception as e:
            errs.append(f"full_absorb.json 无效：{e}")
    return errs


def check_assets_layer():
    """操作资产层校验：assets/ 原位文件数、索引与 manifest 一致。"""
    errs = []
    adir = os.path.join(SKILL_ROOT, "references", "assets")
    if not os.path.isdir(adir):
        return ["缺少 references/assets/"]
    actual = 0
    for dp, _dn, fn in os.walk(adir):
        actual += len(fn)
    actual -= 1  # 00-索引.md 本身
    rep = os.path.join(SKILL_ROOT, "references", "index", "assets_absorb.json")
    if not os.path.exists(rep):
        errs.append("缺少 references/index/assets_absorb.json（运行 absorb_assets.py）")
    else:
        try:
            d = json.load(open(rep, encoding="utf-8"))
            if d.get("total", {}).get("files") != actual:
                errs.append(f"assets 文件数与 manifest 不一致：实际 {actual} vs manifest {d.get('total', {}).get('files')}")
            if d.get("total", {}).get("files", 0) < 50:
                errs.append("assets 文件数偏少")
        except Exception as e:
            errs.append(f"assets_absorb.json 无效：{e}")
    return errs


def check_converge():
    """求同存异层校验：45 条「同」+ 存异表 + 机读索引。"""
    errs = []
    p = os.path.join(SKILL_ROOT, "references", "index", "converge_map.json")
    if not os.path.exists(p):
        return ["缺少 references/index/converge_map.json（运行 converge_build.py）"]
    try:
        d = json.load(open(p, encoding="utf-8"))
        if d.get("generated_methods", 0) < 45:
            errs.append(f"求同存异条目偏少：{d.get('generated_methods')}")
    except Exception as e:
        errs.append(f"converge_map.json 无效：{e}")
    tbl = os.path.join(SKILL_ROOT, "references", "routing", "求同存异表.md")
    if not os.path.exists(tbl):
        errs.append("缺少 references/routing/求同存异表.md")
    else:
        t = open(tbl, encoding="utf-8").read()
        if t.count("\n| ") < 45:
            errs.append("求同存异表行数不足 45")
    return errs


def check_fusion_layer():
    """融合台账层校验（FUSE-7）：27 源卡片 / 能力点台账 / 落点 / 主路由指针 / 主入口预算。"""
    errs, notes = [], []
    cards_dir = os.path.join(SKILL_ROOT, "references", "index", "source_cards")
    if not os.path.isdir(cards_dir):
        return ["缺少 references/index/source_cards/"], []
    card_files = sorted(f for f in os.listdir(cards_dir) if f.endswith(".json"))
    if len(card_files) != 27:
        errs.append(f"source_cards 应为 27 个唯一源，实际 {len(card_files)}")
    atoms_total = 0
    for fn in card_files:
        try:
            c = json.load(open(os.path.join(cards_dir, fn), encoding="utf-8"))
        except Exception as e:
            errs.append(f"source_cards/{fn} 不是合法 JSON：{e}")
            continue
        atoms = c.get("atoms", [])
        if len(atoms) < 6:
            errs.append(f"source_cards/{fn} 能力点不足 6 条：{len(atoms)}")
        if len(c.get("gaps", [])) < 3:
            errs.append(f"source_cards/{fn} 盲区不足 3 条")
        for a in atoms:
            if a.get("level") not in ("L0", "L1", "L2", "L3", "L4"):
                errs.append(f"source_cards/{fn} {a.get('key')} level 非法：{a.get('level')}")
            if not a.get("criterion") or not a.get("src"):
                errs.append(f"source_cards/{fn} {a.get('key')} 缺判据或证据行号")
        atoms_total += len(atoms)
    lp = os.path.join(SKILL_ROOT, "references", "index", "source_ledger.json")
    ledger = None
    if not os.path.exists(lp):
        errs.append("缺少 references/index/source_ledger.json（运行 scripts/ledger_build.py）")
    else:
        try:
            ledger = json.load(open(lp, encoding="utf-8"))
        except Exception as e:
            errs.append(f"source_ledger.json 无效：{e}")
    md = os.path.join(SKILL_ROOT, "references", "routing", "源能力点台账.md")
    md_text = open(md, encoding="utf-8").read() if os.path.exists(md) else ""
    if not md_text:
        errs.append("缺少 references/routing/源能力点台账.md")
    if ledger:
        t = ledger.get("totals", {})
        if ledger.get("source_count") != 27 or len(ledger.get("sources", [])) != 27:
            errs.append(f"台账源数不是 27：{ledger.get('source_count')}")
        if t.get("atoms") != atoms_total:
            errs.append(f"台账原子数 {t.get('atoms')} 与卡片合计 {atoms_total} 不一致（重跑 ledger_build.py）")
        if t.get("p0", 0) + t.get("p1", 0) + t.get("p2", 0) != t.get("atoms"):
            errs.append("台账 P0/P1/P2 合计不等于 atoms")
        for s in ledger.get("sources", []):
            land = s.get("landing", {})
            for rel in list(land.get("primary", [])) + [land.get("archive", "")]:
                if not rel or not os.path.exists(os.path.join(SKILL_ROOT, rel)):
                    errs.append(f"落点缺失：{s['name']} -> {rel}")
            if not s.get("main_route_hits"):
                errs.append(f"主路由无指针：{s['name']}")
            if md_text and s.get("name") and s["name"] not in md_text:
                errs.append(f"台账 md 未列出源：{s['name']}")
    raw = open(os.path.join(SKILL_ROOT, "SKILL.md"), "rb").read()
    lines_n = len(raw.decode("utf-8").splitlines())
    if lines_n > 400:
        errs.append(f"主入口超预算：{lines_n} 行 > 400 行")
    if len(raw) > 40 * 1024:
        errs.append(f"主入口超预算：{len(raw)} B > 40960 B")
    notes.append(f"融合台账：{len(card_files)} 源 / {atoms_total} 能力点；主入口预算 {lines_n}/400 行、{len(raw)}/40960 B")
    return errs, notes


def check_cases_load():
    errs = []
    path = os.path.join(SKILL_ROOT, "evals", "cases.jsonl")
    cases = []
    for i, line in enumerate(open(path, encoding="utf-8"), 1):
        line = line.strip()
        if not line:
            continue
        try:
            c = json.loads(line)
        except Exception as e:
            errs.append(f"cases.jsonl 第 {i} 行不是合法 JSON：{e}")
            continue
        if "id" not in c or "type" not in c:
            errs.append(f"cases.jsonl 第 {i} 行缺少 id/type")
        cases.append(c)
    return cases, errs


def check_corpus(cases):
    errs, notes = [], []
    cdir = corpus.resolve()
    if not cdir:
        return ["未找到原文库 求是原文库"], notes
    notes.append(f"原文库：{cdir}")
    idx = corpus_search.load_index()
    notes.append(f"索引篇目：{len(idx['articles'])}")
    if len(idx["articles"]) < 350:
        errs.append(f"索引篇目偏少：{len(idx['articles'])}")
    v = corpus_search.validate()
    notes.append(f"validate：{'通过' if v['ok'] else '未通过'}（{v['articles']} 篇）")
    if not v["ok"]:
        errs += v["issues"]

    for c in cases:
        if c.get("type") != "corpus":
            continue
        cmd, args, exp = c.get("cmd"), c.get("args", []), c.get("expect", {})
        cid = c["id"]
        try:
            if cmd == "search":
                hits = corpus_search.search(args, limit=20)
                if len(hits) < exp.get("min_hits", 1):
                    errs.append(f"{cid}: 检索命中不足 {len(hits)}")
                if exp.get("id_prefix") and not any(h["id"].startswith(exp["id_prefix"]) for h in hits):
                    errs.append(f"{cid}: 命中未包含前缀 {exp['id_prefix']}（实际：{[h['id'] for h in hits[:3]]}）")
            elif cmd == "quote":
                hits = corpus_search.quote_check(args[0])
                if exp.get("no_hit"):
                    if hits:
                        errs.append(f"{cid}: 预期未核到，实际命中 {[h['id'] for h in hits[:3]]}")
                else:
                    if not hits:
                        errs.append(f"{cid}: 预期命中但未核到「{args[0]}」")
                    elif exp.get("hit_prefix") and not any(h["id"].startswith(exp["hit_prefix"]) for h in hits):
                        errs.append(f"{cid}: 命中篇目不符 {[h['id'] for h in hits[:3]]}")
            elif cmd == "passage":
                p = corpus_search.passage(args[0])
                if not p:
                    errs.append(f"{cid}: passage 未命中 {args[0]}")
                elif exp.get("text_contains") and exp["text_contains"] not in p["text"]:
                    errs.append(f"{cid}: passage 文本不含 {exp['text_contains']}")
            elif cmd == "titles":
                hits = [s for s in idx["articles"] if args[0] in s]
                if len(hits) < exp.get("min_hits", 1):
                    errs.append(f"{cid}: 篇名匹配不足")
                if exp.get("contains") and not any(exp["contains"] in h for h in hits):
                    errs.append(f"{cid}: 篇名未包含 {exp['contains']}")
            elif cmd == "validate":
                pass  # 已在上方统一校验
            else:
                errs.append(f"{cid}: 未知 corpus cmd {cmd}")
        except Exception as e:
            errs.append(f"{cid}: 执行异常 {e}")
    notes.append(f"corpus 用例：{sum(1 for c in cases if c.get('type') == 'corpus')} 条")
    return errs, notes


SCENARIOS = [
    "资源聚焦/优先级", "竞争策略（以弱对强）", "市场进入/新项目 0→1", "方案取舍/路线之争",
    "团队冲突/内部分歧", "组织变革/推不动", "产品/需求/增长/数据", "创业困境/决策参谋",
    "职业/转型/低谷", "谈判/合作/多方博弈", "危机应对", "趋势/局势判断",
    "复盘/组织诊断", "可行性评估", "人际/向上管理", "学习/考试/技能",
    "刷题/算法/代码排错", "多角度/多专家", "跨学科/思维模型", "结构性问题/利益分配/制度",
    "毛 vs 蒋 视角对比", "讲话/汇报/写作", "查原话/辨出处", "教员角色扮演",
]


def check_benchmark():
    errs, notes = [], []
    bdir = os.path.join(SKILL_ROOT, "evals", "benchmark")
    qs = []
    for i, line in enumerate(open(os.path.join(bdir, "questions.jsonl"), encoding="utf-8"), 1):
        line = line.strip()
        if not line:
            continue
        try:
            qs.append(json.loads(line))
        except Exception as e:
            errs.append(f"questions.jsonl 第 {i} 行不是合法 JSON：{e}")
    ids = [q.get("id") for q in qs]
    if len(ids) != len(set(ids)):
        errs.append("questions.jsonl 存在重复 id")
    by_sc = {}
    for q in qs:
        by_sc[q.get("scenario") or q.get("category")] = by_sc.get(q.get("scenario") or q.get("category"), 0) + 1
    missing = [s for s in SCENARIOS if by_sc.get(s, 0) != 2]
    if missing:
        errs.append(f"24 场景 × 2 覆盖不满足：{[(s, by_sc.get(s, 0)) for s in missing]}")
    boundary = [q for q in qs if not (q.get("scenario") or q.get("category")) in SCENARIOS]
    notes.append(f"题库：{len(qs)} 题（24 场景 × 2 = 48 + 边界 {len(boundary)}）")
    # 长对话触发例校验
    dpath = os.path.join(bdir, "trigger_dialogue_cases.jsonl")
    ds = [json.loads(l) for l in open(dpath, encoding="utf-8") if l.strip()]
    if sum(1 for d in ds if d.get("expect_trigger")) < 1 or sum(1 for d in ds if not d.get("expect_trigger")) < 1:
        errs.append("trigger_dialogue_cases.jsonl 需同时含正例与负例")
    notes.append(f"长对话触发例：{len(ds)} 条（正 {sum(1 for d in ds if d.get('expect_trigger'))} / 负 {sum(1 for d in ds if not d.get('expect_trigger'))}）")
    # 冻结校验
    frozen = os.path.join(bdir, "FROZEN.sha256")
    if not os.path.exists(frozen):
        errs.append("缺少 FROZEN.sha256（题集必须冻结后再跑测）")
    else:
        import hashlib
        okn = 0
        for line in open(frozen, encoding="utf-8"):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) != 2:
                errs.append(f"FROZEN.sha256 行格式错误：{line}")
                continue
            digest, rel = parts
            fp = os.path.join(bdir, rel)
            if not os.path.exists(fp):
                errs.append(f"冻结文件缺失：{rel}")
                continue
            real = hashlib.sha256(open(fp, "rb").read()).hexdigest()
            if real != digest:
                errs.append(f"冻结文件被改动：{rel}（题库已冻结，如需修订记入 pending_revisions.md）")
            else:
                okn += 1
        notes.append(f"冻结校验：{okn} 个文件 sha256 一致")
    return errs, notes


def main():
    all_errs = []
    e1 = check_structure()
    all_errs += e1
    all_errs += check_links()
    all_errs += check_rewrite_quality()
    all_errs += check_protocol_layer()
    all_errs += check_full_layer()
    all_errs += check_assets_layer()
    all_errs += check_converge()
    e_fu, funotes = check_fusion_layer()
    all_errs += e_fu
    cases, e2 = check_cases_load()
    all_errs += e2
    e3, notes = check_corpus(cases)
    all_errs += e3
    e4, bnotes = check_benchmark()
    all_errs += e4
    notes = funotes + notes + bnotes

    print("==== 求是 自检 ====")
    print(f"SKILL.md 条目：{len(read('SKILL.md').splitlines())} 行")
    print(f"用例总数：{len(cases)}（trigger={sum(1 for c in cases if c['type']=='trigger')}, "
          f"boundary={sum(1 for c in cases if c['type']=='boundary')}, "
          f"corpus={sum(1 for c in cases if c['type']=='corpus')}）")
    for n in notes:
        print("  ·", n)
    if all_errs:
        print(f"\n未通过（{len(all_errs)} 项）：")
        for e in all_errs:
            print("  ✗", e)
        sys.exit(1)
    print("\n全部通过 ✓")


if __name__ == "__main__":
    main()
