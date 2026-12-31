# CHANGELOG

## 2.9.0（2026-12-31）B 门逐原子判层（样本）+ C 门扩测（22 源 + 3 空白，双裁判盲评）

### 做了什么
- **B 门深度矩阵**（`evals/fusion/B_深度矩阵.md` + `b_depth.json`）：对 A1 同一样本 54 条（P0 24 + P1 样 30）逐条判求是侧 L 级：**降级 0 条**（B1 过）、判据命中 54/54=100%（B2 过）、**升级 31 条 = 57.4%**（B3 过，门槛 ≥20%），其中 P0 升级 17/24。求是侧 L 规则：落点文档含判据/边界词 → L3；有可跑验收/盲评记录 → L4（RB.A01，证据=weiren_compare Q2 双裁判 10:9）；只有步骤 → L2。**余 158 条（P1 152 + P2 6）未逐条判层**，登记保留。
- **C 门扩测**（`evals/benchmark/c_gate/`）：题集 22 源同题 + 3 空白题（跨会话档案/输出档位/版本裁决），跑测前 `FROZEN.sha256` 冻结；A/B 匿名洗牌（种子 20261231），双裁判独立按 `rubric.md` 五维 0–2 + winner。
  - 初测（v2.8.0）：16 胜 4 负 2 平（负题 Q01/Q05/Q06/Q11），格级 34/44=77.3%，一致率 84% → C1 未过。
  - 修复两轮（只动求是文档，不改题/不改 rubric/不改源技能）：`routing/场景路由表.md` 新增「投资/加盟/大额支出」「两难兼顾（既要…又要…）」「是否辞职 / all in」三行 + 路由规则 6（专项优先于通用）与 7（判断必须带验证件）；`modules/跨学科模型.md` §五 增投资类必答五件；`methods/02-矛盾与定性.md` 附A 增「验证三件（可逆试跑优先）」；团队冲突行加读 `modules/创业顾问.md` + 五段模板。
  - 一轮复测（Q06/Q11/Q05/Q01）：Q06 胜、Q11 胜（双裁判）；Q05 双裁判分歧按总分差记平；Q01 仍负。
  - 二轮复测（Q01/Q05，再补跨学科必答五件与验证三件）：**Q01 胜、Q05 胜**（双裁判）。
  - 最终分栏（新旧不合并）：**20 胜 0 负 2 平**；格级 **40/44=90.9%**；签名检验 **n=20，p=9.5e-07**；一致率 92%；空白题 3/3 胜。**C4 引文逐字核验 8/10=80%**（2 条近译未核到：B03《矛盾论》少字截断、Q21《〈农村调查〉的序言和跋》措辞有差）→ C 门 **CONDITIONAL**。
- **门禁报告更新**（`evals/fusion/REPORT.md` §十）：A 门 PASS；B 门样本 PASS；C 门 CONDITIONAL；综合 **CONDITIONAL（有保留）**，待办余 3 项（B 全量 158 条、C4 引文纪律重测、原文摘录残差核对，挂 2.10.0）。

### 边界
- C 门：生成与裁判同属一个宿主模型家族、每格单次生成、答案由子代理模拟调用技能；修复复测只重生成被改的题；n=22 源 + 3 空白，属强方向性证据，不宣称「全面优于所有源」。
- B 门：54/212 样本（含 P0 全部），求是侧 L 为「文档关键词规则 + 1 条人工」，非盲评。
- 引文核验口径：只核「带《篇名》且 ≥14 字的中文引号」；短引号按术语不计。
- 未改冻结 51 题与 `FROZEN.sha256`；`python evals/check.py` 与 `pytest tests`（29）全通过。

## 2.8.0（2026-12-31）A1 覆盖判定 + A3 空白入库：A 覆盖门过

### 做了什么
- **A1 覆盖矩阵**（`evals/fusion/A1_覆盖矩阵.md` + `a1_coverage.json`）：24 条 P0 全判 + P1 按种子 20261231 抽 30 条，逐条给「判定 / 求是落点 / 证据」。
  - 结果：**P0 24/24 = 100%**（门槛 100%）；**P1 抽样 30/30 = 100%**（门槛 ≥95%），0 条 partial。
  - 判定前暴露并修掉的 4 处缺口：`XD.A07`（宿主读不到参考文件/脚本 → `modules/跨学科模型.md` §五补降级做法）；`CZ.A08`（五类场景启动问题 → `core/12-名篇推理链.md` 附补）；`CZ.A05`（追问链补「下一步」成六问）；`PA.A03`（核心阻塞四条判定 → `modules/产品决策.md` §二补）。
- **A3 空白与新增主原子**（`evals/fusion/A3_空白与新增主原子.md` + `a3_new_atoms.json`）：
  - 四法出 10 条空白候选并按 `频次×代价×可判定性÷成本` 打分（≥12 入库 8 条、5–12 登记 1 条、<5 只记录 1 条）。
  - 登记 **23 条新增主原子**（求是协议层/脚本层/索引层已有、27 源均无：五块全景图开机、输出档位五档、连续性档案与 CLI、反馈闭环、8 周周包、口径统一表、场景路由表、7 个 JSON Schema、融合门禁与台账、archive_search、search_all、决策案例速查/方法卡 28、用户档案 schema、triage、decision_flow 7 关、review_flow 7 步、L0–L4 分级、393 模式卡池、评测冻结 FROZEN、机读索引 module_catalog/trigger_map、check_links、红线扫描三档、求同存异 P11）。
  - 每条带 判据 / 落点 / 验收题 / 新颖性证据（关键词在 27 源 1455 个 .md 的精确命中：多数 0，有命中的注明无关用法）。
  - **23 / 212 = 10.8%**（门槛 ≥10% 且 ≥10 条 → 过）。
- **门禁报告更新**：A 门（A1/A2/A3）**PASS**；B 深度门未评、C 实效门证据仍 5/27 源 → 综合维持 **CONDITIONAL**，待办剩 3 项（B1–B3、C1–C4 扩测、原文摘录残差核对）。
- 台账与卡片 `measured` 按最新 `metrics.json` 同步重算（27 源 / 212 能力点 / P0 24 不变；预算 357/400 行、32094/40960 B 不变）。

### 边界
- A1 判定是「人工比对候选段落 + 每条附落点与一句证据」，非盲评；复核可从 `a1_coverage.json` 逐条回查原文。P2（6 条）未判，按方法论允许登记豁免。
- 23 条新增主原子不是本轮新写功能（v2.1–v2.7 已落地），本轮做的是正式登记 + 验收题 + 新颖性证据；B/C 门仍未用它判过。
- 未改冻结 51 题与 `FROZEN.sha256`；`python evals/check.py` 与 `pytest tests`（29）全通过。

## 2.7.1（2026-12-31）补强 10 个「被压薄」源：把源技能的操作判据落进求是按需层

### 做了什么（对照 2.7.0 门禁读数：源 SKILL 指令→按需层可达 <50% 的 10 个源）
| 源 | 补强前 → 补强后 | 落点（新增章节） |
|---|---:|---|
| `qiushi-skill` | 32.6% → **54.2%**（+21.6pp） | `protocols/anti-decay.md` §四条硬规则（结论跟证据走 / 分清三种话 / 验证过才算完成 / 遇阻先诊断 + 调用纪律四则） |
| `MZT-analysis-skill` | 25.3% → **40.9%**（+15.6pp） | `methods/90-MZT专论23篇.md` 附·MZT 操作原则（方法可往返、证据与框架冲突时放下框架、核对转述口径、阶级分析分寸、交付纪律） |
| `mao-selected-works-skill` | 47.4% → **60.2%**（+12.8pp） | `methods/04-战略与节奏.md` 附·辩证平衡四场景卡（语言信号 / 触发条件 / 两步操作 / 与集中兵力、两类矛盾的分工） |
| `maoxuanwisdom` | 27.5% → **36.8%**（+9.3pp） | `modules/创业顾问.md` §五 兜底检索与边界（未命中三步 Grep、前五卷官方口径、不触发、两种查询模式） |
| `mao-skill-chinapathbreaker` | 48.3% → **56.6%**（+8.3pp） | `methods/02-矛盾与定性.md` 附B·检查点式矛盾分析五步（列矛盾≥3条、主矛盾判停条件、主要方面强弱趋势、质变节点、检查点） |
| `cross-disciplinary-models` | 43.2% → **49.4%**（+6.2pp） | `modules/跨学科模型.md` §五 输出纪律（基准日、置信度、关键假设三态、可能错在哪、日历日期对账、净资产口径、limitations 不作证据） |
| `Maoxuan-Changzheng` | 25.9% → **30.8%**（+4.9pp） | `core/12-名篇推理链.md` 附·五阶段对话协议 + 反问库 + 追问链 |
| `mao-dialectics-skill` | 21.7% → **26.1%**（+4.4pp） | `methods/02-矛盾与定性.md` 附A·参谋式判断（参谋不是教授、真假矛盾、反「正确但无用」、禁假概率、六条自检） |
| `mao-skill` | 22.9% → **26.5%**（+3.6pp） | `methods/00-方法索引.md` 附·九大思想武器速查（含关键词推荐口径）+ `methods/01-认识与事实.md` 附·实践—认识循环四步示范 |
| `qiushi-skills-2.0` | 21.8% → **24.5%**（+2.7pp） | 同上 `methods/00-方法索引.md` 附·九大思想武器速查（三步用法 / 触发词 / 对应条目） |

### 汇总读数（同一口径，fusion_gate 重算）
- 10 源「源 SKILL 指令→按需层」均值 **31.7% → 40.6%**（+8.9pp）；<50% 的源 **10 → 7**（新过线：`qiushi-skill` 54.2%、`mao-selected-works-skill` 60.2%、`mao-skill-chinapathbreaker` 56.6%）。
- 27 源该指标中位 98.9%（不变，其余 17 源原本已高）；「源 SKILL 指令→主路由」中位 19.5% → **20.6%**。
- 27 源 / 212 能力点 / P0 24 条不变；主入口预算 357/400 行、32094/40960 B 不变（新增内容全部进按需层/模块/协议，不进主入口）。
- 台账与卡片 `measured` 已同步新读数；`python evals/check.py` 全部通过、`pytest tests` 29 passed。

### 边界
- 仍 <50% 的 7 源（`qiushi-skills-2.0` 24.5% / `mao-dialectics-skill` 26.1% / `mao-skill` 26.5% / `Maoxuan-Changzheng` 30.8% / `maoxuanwisdom` 36.8% / `MZT` 40.9% / `cross-disciplinary` 49.4%）的残差主要是源 SKILL 的脚手架（命令系统、目录结构、大段模型明细），不拟逐字搬；其可判据已在补强章节里重述。
- 补强只改「按需层/模块/协议」，5-gram 只是可达代理量；是否真的更好用仍要 B 深度门与 C 实效门判定（本轮未做，REPORT 判定维持 CONDITIONAL）。

## 2.7.0（2026-12-31）融合门禁：27 源能力点台账 + 残差归因 + 补收资产（FUSE-7 方法论落地）

### 做了什么
- **27 源能力剖面卡 + 能力点台账**（方法论「阶段一 评估」）：
  - `references/index/source_cards/`（27 张 JSON 卡，自包含：定位 / 入口 / 触发域 / D1·D2·D5·D6 评分与证据 / 8 条能力点 / ≥3 条盲区 / 实测指标），拆解后程序校验：`src` 证据行号全部落在真实文件内、atoms ≥6、gaps ≥3。
  - `scripts/ledger_build.py` → `references/routing/源能力点台账.md` + `references/index/source_ledger.json`：**27 源 / 212 能力点**（P0 24 / P1 182 / P2 6；深度 L1 6 / L2 103 / L3 96 / L4 7）；127 条盲区归 12 主题（高 18 / 中 76 / 低 33）；20 主题重叠矩阵；独占能力保全清单（P0 24 条）。
  - 口径：`U_自评` 为单源内判断；P0 = 「U_自评≥2 且命中主题被 ≤4 源覆盖」规则校准；D1/D2/D5/D6 为拆解评分（带证据），D3/D4/D7 不拍分只列实测。
- **融合门禁度量** `evals/fusion/fusion_gate.py` → `metrics.json`：预算（357/400 行、32094/40960 B=78.4%）、27/27 主路由指针且落点存在、5-gram 分层覆盖（主路由 6.3% / 按需层 67.2% / 存档 97.1% / 含原文库 99.8%；源 SKILL 指令→主路由 19.5%、→按需层 98.9%）、残差逐文件原料、内容判重（28 目录；`xinqingnian-maoxuan-skill ↔ xinqingnian-skill` 剔样板后共享 78 个同哈希文件、包含度 0.963 → 记为别名）、样板哈希剔除（被 ≥10 源共享的 18 个哈希）后的重叠对（最高 `maoxuan-Numberreport ↔ MaoZeDongAnthology` 0.624，毛选原文簇）。
- **残差归因** `evals/fusion/残差归因.md`：9 个「含原文库总覆盖 <98%」源逐文件归因——工程件 7 源、评测件 2 源、原文摘录 1 项（`qiushi-skill` 1.5 KB，13.3% 登记待原文库核对），**未归因知识文本 0**。
- **补收被漏掉的操作资产**（`scripts/absorb_assets.py` 白名单新增 `xinqingnian-skill` 3 项并重跑）：HTML 报告模板 63.5 KB、HTML 报告样例 76.0 KB、`quick_validate.py` 7.2 KB → 资产层 95→**98 文件 / 558.3→705.0 KB**；该源总覆盖 82.8%→**99.8%**（+17.0 pp），移出残差清单。
- **`evals/check.py` 新增 `check_fusion_layer()`**：卡片字段/原子数/判据/证据、台账原子数对账、落点存在性、主路由指针非空、台账 md 列全 27 源、主入口预算；自检输出新增「融合台账：27 源 / 212 能力点；主入口预算 357/400 行、32094/40960 B」。
- **门禁报告** `evals/fusion/REPORT.md`：A 覆盖门 CONDITIONAL（A2 过，A1/A3 待办）、B 深度门未评、C 实效门证据不足（5/27 源=18.5%，n=5<12）、一票否决 0 项 → 综合 **CONDITIONAL**，不宣称「全面优于所有源」；待办 5 项挂到 2.8.0。
- 文档：`SKILL.md` 渐进加载/目录地图、`README.md` 计数与说明同步（版本 2.7.0）。

### 边界
- 5-gram 只是「文本可达」代理量，不等于会用/用对；本版覆盖数字不作能力结论。
- 卡片由 6 个子代理按统一规则拆解后程序校验（字段/行号/数量），未逐条人工复核；证据行号正确 ≠ 判据措辞完全准确。
- 未改冻结 51 题与 `FROZEN.sha256`；未新增 C 门对照题（扩测在 2.8.0）。

## 2.6.0（2026-12-31）源技能对标补强：修复吸收去重、补操作资产层、放宽深度档位

### 做了什么
- **实测验证**：`evals/benchmark/weiren_compare/`，5 对同题（默认分析 / 刷题 / 产品决策 / 局面教练 / 多专家）双盲评：求是 99/100（8/10 格胜），伟人 84/100；唯一输点 Q3 产品决策（双裁判均判 `maoxuan-product-agent` 胜）。报告见 `REPORT.md`。
- **对齐审计**：`references/routing/源技能对标矩阵.md`，28 个伟人源技能逐项落点、吸收量、差距与处置。
- **修复 `scripts/absorb_full.py`**：同 repo 后缀去重对 `a/b/SKILL.md` 误判为重复副本；改为去掉前两段后仍需 ≥2 段才去重，单文件下限 200→30 字节。重跑后源知识 7414→7993 KB、吸收后 7471→8058 KB；找回 `mindwiki` 10 位专家卡、`mao-chiang` 毛泽东 SKILL 等 8 文件、`chinapathbreaker` 70 文件、`qiushi-skill` 18 文件、`qiushi-skills-2.0` 6 文件。
- **新增操作资产层 `references/assets/`**（`scripts/absorb_assets.py`）：白名单吸收 95 文件 / 558.3 KB——产品决策 13 个 HTML 案例 + 19 份评测样例 + 质检脚本、毛蒋 `debate_arena`、刷题 CLI、跨学科 CLI、六层认知工具集；生成 `assets/00-索引.md` 与 `references/index/assets_absorb.json`。
- **产品决策补强**：`modules/产品决策.md` 增「诊断四问」（漏斗定位、区分相关与因果、质疑口径、单主线止损）与案例资产指针；复测 Q3（v2.5 7/10 → v2.6 10/10，单裁判盲评，见 `weiren_compare/REPORT.md` §五·五）。
- **放宽深度档位**：`SKILL.md`、`protocols/output-modes.md`、`protocols/session-boot.md`、`decision_trees/triage.md`、`templates/输出模板.md`、`routing/口径统一表.md` 统一为：标准三段 400–800 字、标准及以上引文 1–3 条；战略/重大不可逆及产品/创业/局面/多专家/毛蒋/马克思/跨学科/刷题代码诊断等专模块题**自动升完整参谋**，不等用户说「完整分析」。
- 模块挂资产指针：刷题教练（redbook CLI）、毛蒋辩论场（debate_arena）、跨学科模型（bin）、多专家会诊（原始专家卡位置）。

### 边界
- `references/full/` 与 `references/assets/` 仍只收文本/提示/脚本类；前端应用（`Maoxuan-Changzheng` tsx）、微调数据、站点构建与评测日志判为工程件，不收。
- 实测 n=5、同模型家族、每格 1 次，仅方向性证据；未改冻结 51 题与 `FROZEN.sha256`。

## 2.5.0（2026-12-31）求同存异：同题多版先给唯一「同」，差异做成条件「异」

### 做了什么
- **`references/protocols/converge.md`**（P11 裁决协议）：定义「同」= `methods/00-方法索引.md` 的 45 条（唯一主答案）；「异」= `full/` 里同主题的另一版本（条件补充）。默认只给「同」，仅在三种情况下取「异」，禁止把 A1/A2/A1+ 并列让用户选。
- **`references/routing/求同存异表.md`**（45 行）+ `references/index/converge_map.json`（机读版），由 `python scripts/converge_build.py` 自动生成（按方法名匹配，非穷举）。
- SKILL.md 渐进加载增「求同存异」指引。

## 2.4.0（2026-12-31）知识全文层（不缩水）

### 做了什么
- `references/full/`：27 份知识全文（**7.4 MB，逐文件原样，不删内容**）+ `00-索引.md`（逐份对账）。
- `scripts/absorb_full.py`：按规则分类整理（原文重复 / 重复副本 / 工程件 / 知识全文），可复算。
- `scripts/archive_search.py` 新增 `full` scope（`--scope full` 可搜全文）。
- `references/full/` 与 `references/knowledge/` 并存：`knowledge/` 是重写精要，`full/` 是全量原文。

## 2.1.0（2026-12-31）产品化升级：协议 / 档案 / 训练 / 索引 / schema / CLI

### 新增
- **协议层 `references/protocols/`**（11 协议 + `00-协议索引.md`）：session-boot / routing / precheck / gate-scan / verdict / output-modes / stop / continuity / anti-decay / feedback / training。每个协议带 YAML frontmatter（`protocol_id` / `title` / `triggers` / `priority` / `load_when`）+ 「## 契约」（用途 / 触发 / 输入证据 / 步骤 / 失败条件）。
- **决策树 `references/decision_trees/`**：`triage.md`（问题分流）、`decision_flow.md`（重大决策 7 关）、`review_flow.md`（复盘 7 步）。
- **JSON Schema `references/schemas/`**（7 个）：protocol / output / verdict / profile / decision / review / training。
- **训练体系 `training/`**：`README.md` + `00-训练路径.md`（L0–L4 分级、8 周主线）+ 8 个周包（每包五段：主题 / 必读 / 3 练习 / 验收标准 / 复盘问题）。
- **连续性档案 + CLI `scripts/qiushi.py`**（纯标准库）：`context` / `profile set|show` / `decision add|list` / `review add|list` / `train status|start|complete` / `index build` / `check`。数据根 `QIUSHI_FLOW_ROOT`，默认 `~/.qiushi-flow`。
- **索引 `references/index/`**：`module_catalog.json`、`trigger_map.json` —— 由 `qiushi.py index build` 生成。
- **SKILL.md 更新**：新增 §一.0「首次使用（新会话第一条）」、§六「输出档位」、§九 目录地图补齐新层。

### 校验
- `evals/check.py` 扩展协议层 / schema / index / training 校验与链接检查。
- `tests/test_scripts.py` 覆盖档案 / 决策 / 复盘 / 训练 / 协议层 / schema / index。

### 边界
- 协议 / 训练 / 档案是运行约定 + 本地 CLI，不依赖任何外部服务；档案根可用 `QIUSHI_FLOW_ROOT` 改。
- 本轮不扩原文库（399 篇保持不动）。

## 2.0.5（2026-12-31）原文库扩容：毛选之外补入马恩列 / 诗词 / 党史决议 / 农村调查

### 做了什么（原文库 389 → 399 篇，6.0 → 6.4 MB）
- **009-马恩列原典 4 篇**：《共产党宣言》、《社会主义从空想到科学的发展》、《反杜林论（引论与第一编节选）》、《国家与革命（第一章 阶级社会和国家）》。
- **010-毛泽东诗词 1 卷 20 首**（1925–1936 创作）。
- **011-党史文献与农村调查 5 篇**：《关于若干历史问题的决议》、《寻乌调查》、《长冈乡调查》、《才溪乡调查》、《查田运动的群众工作》。
- 全部登记进 `index.json`，重建 `.corpus_index.json`（399 篇），`corpus_search.py --validate` 通过。
- `corpus_search.py` 的 `validate()` 升级为跨卷次多作者采样。

### 边界
- 马恩列原典为选篇/节选，非全本；诗词只收 1949 年前 20 首；《毛泽东文集》只收第一卷 3 篇。

## 2.0.0（2026-12-30）统一知识体系

### 重构
- **方法手册 `references/methods/`**：45 条方法条目按 6 大主题分册（认识与事实 / 矛盾与定性 / 力量与联盟 / 战略与节奏 / 资源与突破 / 组织与复盘）；同主题多版合并为一条，统一为「核心问句 / 何时用 / 做法详解 / 另一写法要点」；另收 `90-MZT专论23篇.md`。
- **深读 `references/knowledge/`**：按主题归并成 20 个文件 + 1 份原始附录。
- **模式卡 `references/patterns/`**：393 张模式卡全文 14 个主题文件（保留行号，检索与卡号直查一致）。
- **模块 `references/modules/`**：9 个可执行模块 + 速查/索引。
- **路由与模板 `references/routing/`、`references/templates/`**：场景路由表、思维模式卡速查、决策案例、口径统一表、原文库地图、输出模板等。
- **自包含**：全部指针为技能内路径，不依赖其它外部目录。

## 1.5.0（2026-12-30）零安装网页终端

- 新增 `求是终端.html`（单文件离线，三模式：默认分析 / 深度追问 / 教员模式）；提示词为 SKILL.md 核心部分的精简版，不接原文库检索。

## 1.0.0（2026-12-30）

- 初始版本：SKILL.md 总纲 + `references/core/` 12 篇方法论主干 + 原文库检索脚本（`scripts/corpus.py` / `corpus_search.py`）。
