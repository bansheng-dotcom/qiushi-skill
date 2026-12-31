#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""源能力点台账构建（FUSE-7 方法论的「阶段一 评估」落盘）。

读：references/index/source_cards/<源名>.json（27 个伟人源的剖面卡 + 能力点，含证据行号与实测指标）
写：references/index/source_ledger.json（机读）
    references/routing/源能力点台账.md（人读总账：剖面卡 / 独占能力 / 主题重叠矩阵 / 盲区汇总）

用法：python scripts/ledger_build.py
口径：
  · D1/D2/D5/D6 为拆解时按方法论锚点评的分（带证据）；D3/D4/D7 不拍分，直接列实测事实。
  · 主题标签（T01–T20）由「问句 + 判据」关键词规则自动打，可多标签，未命中归 T00。
  · P_校准 规则：U_自评≥2 且 命中主题被 ≤4 个源覆盖 → P0；否则 L2 及以上 → P1；其余 → P2。
  · 「独占能力保全清单」= P0 原子，合并后不得消失（方法论 §4.4 第 4 条）。
"""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CARDS = ROOT / "references" / "index" / "source_cards"
OUT_JSON = ROOT / "references" / "index" / "source_ledger.json"
OUT_MD = ROOT / "references" / "routing" / "源能力点台账.md"

ALIAS = {"xinqingnian-maoxuan-skill": "xinqingnian-skill"}

# 主路由落点（人工核定；references/full/<源名>.md 由脚本自动补为存档落点）
LANDING = {
    "cross-disciplinary-models": ["references/modules/跨学科模型.md", "references/knowledge/跨学科-189模型与理论根基.md", "references/assets/cross-disciplinary-models"],
    "karl-marx-skill": ["references/modules/马克思结构分析.md", "references/knowledge/马克思-结构分析引擎.md"],
    "karlmarx-skill": ["references/modules/马克思结构分析.md", "references/knowledge/马克思-结构分析引擎.md"],
    "mao-chiang-wisdom-skills": ["references/modules/毛蒋辩论场.md", "references/knowledge/毛蒋-毛泽东框架.md", "references/assets/mao-chiang-wisdom-skills/debate_arena"],
    "mao-dialectics-skill": ["references/core/02-矛盾论.md", "references/methods/02-矛盾与定性.md"],
    "mao-selected-works-skill": ["references/methods/00-方法索引.md"],
    "mao-situation-coach": ["references/knowledge/局面教练-四族模型.md", "references/assets/mao-situation-coach"],
    "mao-skill": ["references/core/08-辩证法工具箱.md", "references/patterns/INDEX.md", "references/assets/mao-skill/tools"],
    "mao-skill-chinapathbreaker": ["references/methods/00-方法索引.md", "references/patterns/INDEX.md"],
    "Mao-thought-Skill": ["references/core/01-实事求是.md"],
    "mao-zedong-perspective": ["references/core/09-表达DNA与教员模式.md"],
    "mao-zedong-skill-full": ["references/knowledge/终身参谋-思考引擎与档案.md", "references/knowledge/终身参谋-两版技能文档.md"],
    "mao-zedong-wisdom": ["references/core/08-辩证法工具箱.md"],
    "Maoxuan-Changzheng": ["references/core/12-名篇推理链.md", "references/knowledge/毛选-著作摘编.md"],
    "maoxuan-Numberreport": ["references/routing/原文库地图.md"],
    "maoxuan-product-agent": ["references/modules/产品决策.md", "references/knowledge/产品-36场景手册.md", "references/assets/maoxuan-product-agent"],
    "maoxuan-skill": ["references/methods/00-方法索引.md"],
    "maoxuan-skill-tocekuma": ["references/methods/00-方法索引.md", "references/core/08-辩证法工具箱.md"],
    "maoxuanwisdom": ["references/modules/创业顾问.md", "references/knowledge/创业-109条详解.md"],
    "MaoZeDongAnthology": ["references/routing/原文库地图.md"],
    "mindwiki-skills": ["references/modules/多专家会诊.md", "references/knowledge/多专家-10位专家.md"],
    "MZT-analysis-skill": ["references/methods/90-MZT专论23篇.md"],
    "qiushi-skill": ["SKILL.md"],
    "qiushi-skills-2.0": ["references/methods/00-方法索引.md"],
    "redbook": ["references/modules/刷题教练.md", "references/knowledge/刷题-训练资料.md", "references/assets/redbook/redbook-cli"],
    "seek-truth-from-facts-skill": ["references/core/01-实事求是.md"],
    "xinqingnian-skill": ["references/assets/xinqingnian-skill", "references/full/xinqingnian-skill.md"],
}

TOPICS = [
    ("T01", "矛盾与定性", r"矛盾|定性|性质|对立|转化|主次|主要方面|次要"),
    ("T02", "调查与事实", r"调查|事实|实际|证据|数据|口径|真相|摸底|研究"),
    ("T03", "实践与复盘", r"实践|认识|复盘|验证|迭代|反馈|试错|循环|纠偏"),
    ("T04", "阶段与持久", r"持久|阶段|节奏|速胜|窗口|长期|防御|相持|反攻"),
    ("T05", "联盟与合作", r"统一|联盟|团结|朋友|合作|阵营|孤立|同盟|友军"),
    ("T06", "聚焦与突破", r"集中|兵力|聚焦|重点|突破|主攻|资源|优势|要塞"),
    ("T07", "组织与团队", r"群众|组织|团队|干部|批评|整风|纪律|动员|领导|下属|下级|分工"),
    ("T08", "战略与全局", r"战略|战术|全局|布局|根据地|路线"),
    ("T09", "表达与输出", r"输出|表达|报告|模板|格式|文风|语气|人称|比喻|html|段落|篇幅|写作|汇报|金句"),
    ("T10", "触发与边界", r"触发|边界|红线|安全|误用|降级|不适用|禁止|免责|风险|拒答"),
    ("T11", "追问与澄清", r"追问|澄清|提问|问卷|几个问题|补问|问什么"),
    ("T12", "原文与引证", r"原文|引文|出处|引用|篇目|核验|注释|版次|选集|引证"),
    ("T13", "产品与增长", r"产品|需求|增长|留存|漏斗|用户|体验|商业化|转化率|指标|付费"),
    ("T14", "创业与经营", r"创业|经营|生意|客户|现金流|收入|融资|商业|定价|赛道"),
    ("T15", "刷题与算法", r"刷题|算法|题解|代码|复杂度|leetcode|错题|编程|acm"),
    ("T16", "专家与多视角", r"专家|会诊|芒格|乔布斯|视角|席位|巴菲特"),
    ("T17", "马克思与结构", r"马克思|资本|异化|阶级|生产关系|历史唯物|剩余价值"),
    ("T18", "跨学科与模型", r"跨学科|模型|博弈|系统|定律|效应|理论|框架"),
    ("T19", "参谋与档案", r"参谋|档案|终身|记忆|连续|长期陪伴|跨会话"),
    ("T20", "决策与计划", r"决策|计划|流程|清单|优先级|取舍|方案|排序"),
]

GAP_THEMES = [
    ("评测/验收缺失", r"无评测|未自动化|人工|自评|断言模板|无实跑|待测试|待审|无验收|区分度|基准题|无测试|评测结果可查|人工比对|靠人工|验收样例"),
    ("边界/不适用未写明", r"不适用|不触发|误用|边界|硬套|主动退出|拒答|拒评|敏感|越界|无「不适用」|退化|硬下判断"),
    ("口径/结论冲突", r"冲突|相反|互斥|不一致|错位|矛盾相|无仲裁|编号"),
    ("结构/路由/入口", r"入口|路由|路径写死|悬空|无降级|缺 description|自动触发失效|缺载|不自足|编排|依赖.*脚本|退化"),
    ("原文/引证不可核", r"原文|引文|出处|核验|引证|引用|注释|记忆"),
    ("会硬答/易错", r"硬答|容易答错|会错|硬下判断|生硬|误判|答不全|套话|答错|偏差"),
    ("内容单薄/无判据", r"只.*清单|偏薄|过少|不完整|缺.*步骤|太薄|仅索引|未展开|无判据|口号|无量化|无场景模板|无直接论述|不覆盖|缺位|拒评|无论述"),
    ("资产/工程缺失", r"脚本|资产|模板|样例|html|前端|未收|缺少|无cli|缺cli|未展开"),
    ("库外领域/时效覆盖", r"库外|医学|法律|税务|临床|数据法条|金融化|当代|历史评价|人物|时效|域外|政治"),
    ("人格/立场设定", r"人格|第一人称|立场|角色扮演|双席位|自选"),
    ("规模/表述自相矛盾", r"自述|互相矛盾|错位|写死|悬空|缺载"),
]


def classify_gap(text):
    for name, pat in GAP_THEMES:
        if re.search(pat, text, re.I):
            return name
    return "其他"


def main():
    cards = []
    for p in sorted(CARDS.glob("*.json")):
        c = json.loads(p.read_text(encoding="utf-8"))
        if c["name"] in ALIAS:
            continue
        cards.append(c)
    assert len(cards) == 27, f"source_cards 应为 27 个唯一源，实际 {len(cards)}"

    # 1) 主题标注
    for c in cards:
        for a in c["atoms"]:
            txt = f"{a['question']}。{a['criterion']}"
            ts = [tid for tid, _n, pat in TOPICS if re.search(pat, txt, re.I)]
            a["topics"] = ts or ["T00"]
            a["id"] = f"{c['code']}.{a['key']}"

    # 2) 主题被多少源覆盖（rarity）
    topic_sources = {}
    for c in cards:
        for a in c["atoms"]:
            for t in a["topics"]:
                topic_sources.setdefault(t, set()).add(c["name"])

    # 3) P_校准
    for c in cards:
        for a in c["atoms"]:
            rarity = min(len(topic_sources[t]) for t in a["topics"])
            a["u_self"] = a.pop("exclusive", None)
            a["p_self"] = a.pop("priority", None)
            if a["u_self"] >= 2 and rarity <= 4:
                a["p_cal"] = "P0"
            elif a["level"] in ("L2", "L3", "L4"):
                a["p_cal"] = "P1"
            else:
                a["p_cal"] = "P2"

    # 4) 落点校验
    for c in cards:
        name = c["name"]
        lands = list(LANDING[name])
        full_rel = f"references/full/{name}.md"
        for rel in lands:
            if not (ROOT / rel).exists():
                raise SystemExit(f"落点不存在：{name} -> {rel}")
        if not (ROOT / full_rel).exists():
            raise SystemExit(f"全文存档不存在：{full_rel}")
        c["landing"] = {"primary": lands, "archive": full_rel}
        c["main_route_hits"] = c["measured"].get("main_route_hits", [])
        if not c["main_route_hits"]:
            raise SystemExit(f"主路由无指针：{name}")

    # 5) 汇总
    all_atoms = [a for c in cards for a in c["atoms"]]
    levels = {k: sum(1 for a in all_atoms if a["level"] == k) for k in ("L0", "L1", "L2", "L3", "L4")}
    totals = {
        "sources": len(cards),
        "atoms": len(all_atoms),
        "p0": sum(1 for a in all_atoms if a["p_cal"] == "P0"),
        "p1": sum(1 for a in all_atoms if a["p_cal"] == "P1"),
        "p2": sum(1 for a in all_atoms if a["p_cal"] == "P2"),
        "u_self_ge2": sum(1 for a in all_atoms if a["u_self"] >= 2),
        "levels": levels,
        "gaps": {k: sum(1 for c in cards for g in c["gaps"] if g["severity"] == k) for k in ("高", "中", "低")},
    }

    topics_out = []
    gap_theme_count, gap_sev = {}, {}
    for c in cards:
        for g in c["gaps"]:
            key = classify_gap(g["gap"] + g["evidence"])
            gap_theme_count[key] = gap_theme_count.get(key, 0) + 1
            gap_sev.setdefault(key, {"高": 0, "中": 0, "低": 0})[g["severity"]] += 1
    for tid, name, _pat in TOPICS + [("T00", "其他", "")]:
        srcs = sorted(topic_sources.get(tid, set()))
        atoms_n = sum(1 for a in all_atoms if tid in a["topics"])
        topics_out.append({"id": tid, "name": name, "sources": len(srcs), "atoms": atoms_n, "source_list": srcs})

    ledger = {
        "version": "2.7.0",
        "method": "FUSE-7 阶段一：27 源剖面卡 + 能力点台账",
        "source_count": len(cards),
        "alias": ALIAS,
        "totals": totals,
        "topics": topics_out,
        "gap_themes": {k: {"count": v, "severity": gap_sev[k]} for k, v in
                       sorted(gap_theme_count.items(), key=lambda kv: -kv[1])},
        "sources": cards,
    }
    OUT_JSON.write_text(json.dumps(ledger, ensure_ascii=False, indent=1), encoding="utf-8")

    # ---------- Markdown ----------
    L = []
    A = L.append
    A("# 源能力点台账（伟人 27 源 → 求是 v2.7.0）")
    A("")
    A("> 生成：`python scripts/ledger_build.py`（读 `references/index/source_cards/`，写本文件 + `references/index/source_ledger.json`）。")
    A("> 口径：D1/D2/D5/D6 为拆解评分（带证据，见各源卡片）；D3/D4/D7 不拍分，只列实测事实（最深 L / 载体 / 工程清单）。")
    A(f"> 合计：**{totals['sources']} 个唯一源**（另有 1 个整库重复 `xinqingnian-maoxuan-skill` 记为 `xinqingnian-skill` 的别名）；"
      f"**{totals['atoms']} 条能力点**（P0 {totals['p0']} / P1 {totals['p1']} / P2 {totals['p2']}）；"
      f"深度分布 L0–L4 = {levels['L0']}/{levels['L1']}/{levels['L2']}/{levels['L3']}/{levels['L4']}；"
      f"盲区 {sum(totals['gaps'].values())} 条（高 {totals['gaps']['高']} / 中 {totals['gaps']['中']} / 低 {totals['gaps']['低']}）。")
    A("")
    A("## 一 · 27 源剖面总账")
    A("")
    A("| 代号 | 源技能 | 定位 | 入口(深度) | 子技能 | 文本KB | 脚本 | 测试 | 最深L | D1 | D2 | D5 | D6 | atoms | P0 | 主路由命中 |")
    A("|---|---|---|---|---:|---:|---:|---:|---|---:|---:|---:|---:|---:|---:|---:|")
    for c in cards:
        m = c["measured"]
        depth = "根" if m.get("entry_depth") == 1 else (f"{m.get('entry_depth')}层" if m.get("entry_depth") else "无")
        maxL = max((a["level"] for a in c["atoms"]), key=lambda x: int(x[1]))
        A(f"| {c['code']} | {c['name']} | {c['positioning']} | {depth} | {c.get('skill_count', 1)} | {m['kb']:.1f} | "
          f"{m['script_files']} | {m['test_files']} | {maxL} | {c['dims']['D1']} | {c['dims']['D2']} | {c['dims']['D5']} | {c['dims']['D6']} | "
          f"{len(c['atoms'])} | {sum(1 for a in c['atoms'] if a['p_cal'] == 'P0')} | {len(c['main_route_hits'])} |")
    A("")
    A("> D1 触发域 / D2 能力点质量 / D5 场景覆盖 / D6 盲区治理 各 0–5 分，评分依据写在各源 `dim_evidence`；"
      "「主路由命中」= `SKILL.md`+`core/methods/modules/protocols/routing/templates/decision_trees` 中提及该源的文件数（指针可达性）。")
    A("")
    A("## 二 · 独占能力保全清单（P0 原子，合并后不得消失）")
    A("")
    A("> P0 口径：`U_自评 ≥ 2` 且 所命中主题被 ≤4 个源覆盖；`U_自评` 为拆解时对「其他源是否有等价实现」的判断。")
    A("")
    for c in cards:
        p0 = [a for a in c["atoms"] if a["p_cal"] == "P0"]
        if not p0:
            continue
        A(f"**{c['code']} · {c['name']}**（P0 {len(p0)} 条）")
        A("")
        for a in p0:
            A(f"- `{a['id']}` [{a['level']}] {a['question']} → 判据：{a['criterion']}（{a['src']}）")
        A("")
    A("## 三 · 主题重叠矩阵（能力点按主题归并后的源覆盖）")
    A("")
    A("| 主题 | 覆盖源数 | 能力点数 | 覆盖源代号 |")
    A("|---|---:|---:|---|")
    code_of = {c["name"]: c["code"] for c in cards}
    for t in topics_out:
        if t["atoms"] == 0:
            continue
        A(f"| {t['id']} {t['name']} | {t['sources']} | {t['atoms']} | {' '.join(code_of[s] for s in t['source_list'])} |")
    A("")
    A("> 读法：覆盖源数 ≥ 10 的主题是「通用方法层」（多源同题，合并时走「取同存异」，主答案唯一）；"
      "覆盖源数 ≤ 4 的主题是「专项层」（其 P0 原子进独占能力保全清单）。")
    A("")
    A("## 四 · 盲区主题汇总（来自 27 源 gaps）")
    A("")
    A("| 盲区主题 | 条数 | 高 | 中 | 低 |")
    A("|---|---:|---:|---:|---:|")
    for k, v in sorted(gap_theme_count.items(), key=lambda kv: -kv[1]):
        s = gap_sev[k]
        A(f"| {k} | {v} | {s['高']} | {s['中']} | {s['低']} |")
    A("")
    A("## 五 · 落点与存档对账")
    A("")
    A("| 代号 | 源技能 | 主路由落点（人工核定，全部校验存在） | 全文存档 | 源SKILL指令→主路由 | →按需层 | 含原文库总覆盖 |")
    A("|---|---|---|---|---:|---:|---:|")
    for c in cards:
        m = c["measured"]
        lands = "<br>".join(f"`{x}`" for x in c["landing"]["primary"])
        sr = m.get("sk_in_route")
        srk = m.get("sk_in_routeknow")
        aw = m.get("any_with_corpus")
        f2 = lambda v: "—" if v is None else f"{v * 100:.1f}%"
        A(f"| {c['code']} | {c['name']} | {lands} | `{c['landing']['archive']}` | {f2(sr)} | {f2(srk)} | {f2(aw)} |")
    A("")
    A("## 六 · 复算与校验")
    A("")
    A("```powershell")
    A("python scripts\\ledger_build.py     # 重建台账（json + md）")
    A("python evals\\check.py              # 台账结构 / 落点 / 主路由指针 / 预算 校验")
    A("```")
    A("")
    A("> 待办（登记，不在本表内解决）：P1/P2 原子对求是的逐条覆盖判定（A1 覆盖矩阵）与共享原子的 L 级对比（B 深度门）需逐条出证据题；"
      "C 实效门目前仅 5/27 源有同题盲评（见 `evals/fusion/REPORT.md`）。")
    OUT_MD.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"ledger: sources={totals['sources']} atoms={totals['atoms']} P0={totals['p0']} P1={totals['p1']} P2={totals['p2']} "
          f"levels={levels}")
    print(f"written {OUT_JSON.name} ({OUT_JSON.stat().st_size} B), {OUT_MD.name} ({OUT_MD.stat().st_size} B, {len(L)} lines)")


if __name__ == "__main__":
    main()
