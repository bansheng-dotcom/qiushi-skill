# 求是 · 方法论技能（v2.9）

> 一套自包含的方法体系：一套主干、一份方法手册、一组按主题归并的深读、一套模式卡、九个可执行模块。

- **入口**：`SKILL.md`（触发、边界、七步引擎、七条纪律、输出规范、路由、引用规范）
- **方法**：`references/methods/`——45 条方法（同主题多版合并为一条）+ 23 篇专论
- **深读**：`references/knowledge/`——20 个按主题归并的深读文件（产品 36 场景、创业 109 条、跨学科 189 模型与理论根基、10 位专家、毛蒋两席位与辩论示例、马克思引擎与第一人称、刷题资料、局面教练四族模型、追问澄清两册、终身参谋档案、表达与汇报、方法补遗、毛选摘编）
- **模式卡**：`references/patterns/`——393 张思维模式卡全文（14 个主题文件 + INDEX）
- **模块**：`references/modules/`——9 个可执行模块 + 索引/速查表
- **路由与模板**：`references/routing/`、`references/templates/`
- **原文核验**：`scripts/corpus_search.py` + GitHub 仓库 `bansheng-dotcom/qiushi-skill` 的 `求是原文库/`（399 篇，按需稀疏克隆并缓存到 `~/.cache/求是原文库`，可按篇名:行号逐段复核）

## 一、快速开始

```powershell
# 安装（复制技能 + 在技能同级挂接原文库 junction，装完自动探测语料）
cd 求是
.\install.ps1

# 自检
python evals\check.py

# 原文检索 / 引文核对
python scripts\corpus.py
python scripts\corpus_search.py --search 没有调查 发言权
python scripts\corpus_search.py --quote "你要知道梨子的滋味，你就得变革梨子，亲口吃一吃"
python scripts\corpus_search.py --validate

# 深库检索（methods / knowledge / patterns）
python scripts\archive_search.py --list-scopes
python scripts\archive_search.py --search 集中兵力 --scope patterns
python scripts\search_all.py "留存下降怎么排查" --top 8
```

不想走 Agent：双击 `求是终端.html`（单文件零安装，三模式：默认分析 / 深度追问 / 教员模式；终端不接原文库，故不给原话引用）。

## 二、目录

```
求是/
├── SKILL.md                    # 主入口（开机全景图/触发/边界/协议层/七步/七纪律/输出/路由/引用）
├── 求是终端.html               # 零安装网页终端（三模式）
├── README.md / CHANGELOG.md / VERSION / install.ps1
├── references/
│   ├── protocols/              # 11 个可执行协议 + 00-协议索引（开机/路由/前置校验/红线扫描/判决四档/输出档位/止损/连续性/反形式主义/反馈/训练）
│   ├── full/                   # 知识全文层（27 份，约 8.1 MB，不缩水）+ 00-索引
│   ├── assets/                 # 操作资产层（98 文件 / 705.0 KB：报告样例 / 提示词 / 工具 / 质检脚本）+ 00-索引
│   ├── core/                   # 12 篇方法论主干（约 59 KB）
│   ├── methods/                # 45 条方法手册（01–06 求是体例，含案例/边界补遗）+ 00 索引 + 90-MZT专论23篇（约 168 KB）
│   ├── knowledge/              # 20 份重写手册 + 细目 + 1 份原始附录（约 6.05 MB）
│   ├── patterns/               # 393 张模式卡 14 主题文件 + 使用手册 INDEX（求是体例头，约 1.7 MB）
│   ├── modules/                # 9 模块 + 索引/速查（约 100 KB）
│   ├── decision_trees/         # 3 棵决策树（triage 分流 / decision_flow 重大决策 / review_flow 复盘）
│   ├── routing/                # 场景路由表 / 模式卡速查 / 决策案例 / 终身参谋28卡 / 口径统一 / 原文库地图 / 库外引文 / 反模式 / 深库导航 / 源技能对标矩阵
│   ├── schemas/                # 7 个 JSON Schema（protocol/output/verdict/profile/decision/review/training）
│   ├── index/                  # 机器可读索引（module_catalog 103 项 / trigger_map 12 协议）
│   └── templates/              # 输出模板 + 写作样例
├── training/                   # 训练体系：00-训练路径 + 8 个周包（L0–L4）
├── scripts/                    # qiushi（档案/决策/复盘/训练/索引/自检）+ corpus / corpus_search / archive_search / search_all / absorb_full / absorb_assets / ledger_build / terminal_server
├── tests/test_scripts.py       # 29 条单测
└── evals/                      # 32 条用例 + 51 题冻结题库 + check.py + feedback + fusion/（融合门禁：metrics / 残差归因 / REPORT）
```

技能外：`求是原文库/`（399 篇：静火版 1–7 卷 242 篇 + 补编 147 篇 + 马恩列原典 4 篇 + 毛泽东诗词 1 卷 20 首 + 党史文献与农村调查 5 篇 + index.json + 目录.md）

## 二·五、v2.1.0 产品化升级

| 能力 | 文件 | 说明 |
|---|---|---|
| 协议层 | `references/protocols/`（11 协议 + 索引） | 每个协议带 frontmatter（protocol_id / triggers / priority / load_when）+ 契约（用途 / 触发 / 输入证据 / 步骤 / 失败条件） |
| 开机全景图 | `protocols/session-boot.md` | 新会话第一条先给五块能力全景图 + 只问 1 个关键问题 |
| 判决四档 | `protocols/verdict.md` | 可行 / 有条件可行 / 暂不可行 / 不可行，必带置信度 + 失效条件 |
| 输出档位 | `protocols/output-modes.md` | 短判 / 标准三段 / 完整参谋 / 教学 / 原文核对 |
| 止损 | `protocols/stop.md` | 四问 + 三选一 + 止损线（可观测、可判定） |
| 红线扫描 | `protocols/gate-scan.md` | PASS / SOFT / STOP 三档，红线高于一切框架 |
| 连续性档案 | `protocols/continuity.md` + `scripts/qiushi.py` | 用户档案 / 决策日志 / 复盘 / 训练进度；跨会话记住你（`QIUSHI_FLOW_ROOT`，默认 `~/.qiushi-flow`） |
| 反馈闭环 | `protocols/feedback.md` | 决策日志 `decisions.jsonl` → 复盘 `reviews.jsonl` |
| 反形式主义 | `protocols/anti-decay.md` | 七条纪律 + 交付前 3 秒自检 |
| 训练体系 | `training/`（00-训练路径 + 8 周周包） | L0–L4 分级；每周：必读 1 个文件 + 3 个练习 + 验收标准 |
| 决策树 | `references/decision_trees/` | triage 分流 / decision_flow 重大决策 / review_flow 复盘 |
| 索引 | `references/index/` | module_catalog.json / trigger_map.json（`qiushi.py index build` 重建） |
| Schema | `references/schemas/` | 7 个 JSON Schema |

**CLI 一览**（`python scripts/qiushi.py …`）：`context` / `profile set` / `decision add|list` / `review add|list` / `train status|start|complete` / `index build` / `check`。

**全量知识全文（v2.4.0）**：`references/full/`（27 份，7.4 MB，不缩水；`full/00-索引.md` 逐份对账，比例 1.00×~1.07×）；`python scripts/absorb_full.py` 可复算；检索用 `scripts/archive_search.py --search 词 --scope full`。

**求同存异（v2.5.0）**：`references/protocols/converge.md`（P11 裁决协议：同题多版先给唯一「同」，只三种情况取「异」，禁止 A1/A2/A1+ 并列）+ `references/routing/求同存异表.md`（45 条「同」× 另一版本「异」）+ `references/index/converge_map.json`；重建 `python scripts/converge_build.py`。

**源技能对标与资产补强（v2.6.0）**：
- 修复 `absorb_full.py` 去重规则对嵌套 `SKILL.md` 的误判，`full/` 从 7414 KB / 27 源的回补到 **7993 KB 源知识 → 8058 KB 吸收**（找回：`mindwiki` 10 位专家卡、`mao-chiang` 毛泽东 SKILL、`chinapathbreaker` 70 文件、`qiushi-skill` 18 文件等）；
- 新增操作资产层 `references/assets/`（`scripts/absorb_assets.py`，95 文件 / 558.3 KB：产品决策 13 个 HTML 案例与评测样例、毛蒋 `debate_arena`、刷题 CLI、跨学科 CLI、六层认知工具集）；
- 输出档位放宽：标准三段 400–800 字、引文 1–3 条；战略/重大不可逆与专业模块题**直接升完整参谋**，不等用户点名；
- 实测与审计：`evals/benchmark/weiren_compare/REPORT.md`（5 对同题双盲评：求是 99/100 vs 伟人 84/100，Q3 产品决策判伟人胜）+ `references/routing/源技能对标矩阵.md`（28 源逐项覆盖与差距处置）。

**能力点台账与融合门禁（v2.7.0）**：
- `references/routing/源能力点台账.md` + `references/index/source_ledger.json`：27 源剖面卡与 **212 条能力点**（P0 24 / P1 182 / P2 6；深度 L1 6 / L2 103 / L3 96 / L4 7），每条带 问句 / 输入 / 交付物 / 判据 / L 级 / 证据行号；127 条盲区归 12 主题；20 主题重叠矩阵 + 独占能力保全清单（P0）；机读卡片在 `references/index/source_cards/`（27 张）；重建 `python scripts/ledger_build.py`。
- `evals/fusion/fusion_gate.py` + `metrics.json`：预算（357/400 行、32094/40960 B=78.4%）、27/27 主路由指针、5-gram 分层覆盖（主路由 6.3% / 按需层 67.2% / 存档 97.1% / 含原文库 99.8%）、残差逐文件原料、内容判重（剔样板后 `xinqingnian` 双库共享 78 文件、包含度 0.963）。
- `evals/fusion/残差归因.md`：9 个 <98% 源的残差 100% 归因（工程件 7 源、评测件 2 源、原文摘录 1 项，未归因 0）；`evals/fusion/REPORT.md`：三门状态（A 门 CONDITIONAL、B 门未评、C 门证据仅 5/27 源），一票否决 0 项。
- 补收资产：`xinqingnian-skill` HTML 报告模板 / 样例 / 校验脚本 → 资产层 95→**98 文件、558.3→705.0 KB**，该源覆盖 82.8%→**99.8%**。
- `evals/check.py` 新增 `check_fusion_layer()`：卡片 / 台账对账 / 落点存在 / 主路由指针 / 主入口预算。
- **v2.7.1 补强 10 个被压薄源**（源 SKILL 指令→按需层 <50%）：`qiushi-skill` 32.6→54.2%、`MZT` 25.3→40.9%、`mao-selected-works` 47.4→60.2%、`maoxuanwisdom` 27.5→36.8%、`mao-skill-chinapathbreaker` 48.3→56.6%、`cross-disciplinary` 43.2→49.4%、`Maoxuan-Changzheng` 25.9→30.8%、`mao-dialectics` 21.7→26.1%、`mao-skill` 22.9→26.5%、`qiushi-skills-2.0` 21.8→24.5%；10 源均值 31.7%→40.6%，<50% 源数 10→7。落点：`methods/02`（附A/附B）、`methods/00`（九大武器速查）、`methods/01`、`methods/04`、`methods/90`、`core/12`、`modules/跨学科模型`、`modules/创业顾问`、`protocols/anti-decay`。
- **v2.8.0 A1 覆盖判定 + A3 空白（A 覆盖门 PASS）**：A1 24 条 P0 全判 **24/24=100%**、P1 抽样 30/30=100%（判定暴露并修 4 处缺口：XD.A07/CZ.A08/CZ.A05/PA.A03）；A3 10 条空白候选打分（≥12 入库 8 条）+ 登记 **23 条新增主原子**（23/212=10.8%，每条带判据/落点/验收题/新颖性证据）；见 `evals/fusion/A1_覆盖矩阵.md`、`A3_空白与新增主原子.md`；B 门与 C 门仍未评/未过（C 门 5/27 源），综合维持 CONDITIONAL。
- **v2.9.0 B 门逐原子判层（样本）+ C 门扩测（27 源全覆盖）**：B 深度矩阵 54 条样本 **降级 0、判据命中 100%、升级 57.4%**（`evals/fusion/B_深度矩阵.md`）；C 门 22 源同题 + 3 空白双裁判盲评（`evals/benchmark/c_gate/REPORT.md`）：初测 16 胜 4 负 2 平 → 两轮修复（路由表新增 3 行 + 路由规则 6/7、跨学科投资必答五件、验证三件、创业顾问五段）→ **最终 20 胜 0 负 2 平、格胜率 90.9%、p=9.5e-07、空白 3/3 胜；C4 引文 8/10 未达** → C 门 CONDITIONAL；综合 CONDITIONAL（有保留），待办挂 2.10.0。

## 三、体系怎么组织的

1. **方法分册**：45 条方法卡按主题编排成 6 册方法手册（认识与事实 / 矛盾与定性 / 力量与联盟 / 战略与节奏 / 资源与突破 / 组织与复盘）。同主题多版合并为**一条**：统一给「核心问句 / 何时用 / 做法详解 / 另一写法要点」；另将 23 篇专论收进 `methods/90-MZT专论23篇.md`。
2. **深读主题化**：把产品 36 场景、创业 109 条、跨学科 189 模型+理论根基、10 位专家、毛蒋两席位+辩论示例+提示词、马克思引擎+第一人称、刷题资料、局面教练四族模型、追问澄清协议与风险、终身参谋档案、表达与汇报、方法补遗、毛选著作摘编——按主题归并成 20 个文件（`knowledge/`）。
3. **模式卡归池**：393 张模式卡全文 14 个主题文件进 `references/patterns/`（保留行号，检索与卡号直查一致）。
4. **自包含**：模块与索引指针全部为求是自有路径，不依赖其它外部目录。

## 四、验证（2026-12-31 实跑）

```text
> python evals\check.py
==== 求是 自检 ====
SKILL.md 条目：357 行
用例总数：32（trigger=17, boundary=6, corpus=9）
  · 融合台账：27 源 / 212 能力点；主入口预算 357/400 行、32094/40960 B
  · 原文库：d:\求是\求是原文库
  · 索引篇目：399
  · validate：通过（399 篇）
  · corpus 用例：9 条
  · 题库：51 题（24 场景 × 2 = 48 + 边界 3）
  · 长对话触发例：12 条（正 6 / 负 6）
  · 冻结校验：3 个文件 sha256 一致
全部通过 ✓
```

- 29/29 单测通过；引文真/误传拦截用例保持有效（「把朋友搞得多多的」未核到）。
- 结构自检：手写主层文档的互相引用全部可达（`check_links()`）；23 条 trigger/boundary 用例需模型/人工评审。
- 新增加 `check_assets_layer()`：`references/assets/` 实际文件数（98）与 `assets_absorb.json` manifest 对账；`check_fusion_layer()`：27 张源卡片 / 能力点台账 / 落点 / 主路由指针 / 主入口预算。

## 五、已知限制

- 主 `SKILL.md` 是「总纲 + 工作流 + 路由」，深水区在 `methods/`、`knowledge/`、`patterns/`、`full/`、`assets/`，依赖宿主能读文件；按需加载，别整库读。
- 原文库为网页转录/OCR 清洗文本，个别字词有误；静火版与官方版有文字差异。库内分卷：静火版 1–7 卷 + 补编（毛泽东著作 389 篇）+ 马恩列原典 4 篇 + 毛泽东诗词 1 卷 20 首 + 党史文献与农村调查 5 篇（含《寻乌调查》《长冈乡调查》《才溪乡调查》）；《毛泽东文集》其余篇目、《建国以来毛泽东文稿》《年谱》《毛泽东哲学批注集》等仍未入，只能标「未核到」或按库外规则转述。
- 资产层只收白名单操作资产（报告样例/提示词/CLI/质检脚本，98 文件 / 705.0 KB）；`Maoxuan-Changzheng` 前端 tsx 应用、`redbook` 微调数据、各仓库站点/评测日志/评测夹具判为工程件，不收（逐项归因见 `evals/fusion/残差归因.md`）。
- trigger/boundary 用例需模型或人工评审；`check.py` 只保证结构、文件、语料与检索行为正确。
- 评测证据有限：v5 已按冻结 51 题做**三基线盲评**（baseline_a/b/c，四选一，双裁判），第 4 个基线只入机械分；但生成与裁判仍同属一个宿主模型家族、每格只生成 1 次，只能算方向性证据，不足以断言绝对领先（见 `evals/benchmark/REPORT_v5.md`）。




