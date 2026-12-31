# 求是 · 知识全文：cross-disciplinary-models

> 求是体例说明：本文件是 `d:\求是\伟人/cross-disciplinary-models` 的**知识全文**（已剔除毛选原文重复、重复副本、工程件），逐文件原样收录，未删内容。
> 与 `references/knowledge/` 的关系：那里是重写精要（二手融合）；本文件是全量原文（不缩水），供深读与检索。
> 源知识：33 文件 / 539 KB；本文件：33 文件 / 539 KB。


## `data/models.json`（183 KB）

{
  "$schema": "./models.schema.json",
  "schema_version": "1.0.0",
  "library_version": "2.0.0",
  "models": [
    {
      "id": "capital.commodity-duality",
      "name": "商品二重性",
      "discipline": "资本论",
      "description": "任何商品（含服务、内容、流量）同时是具有使用价值的物和承载交换价值的价值体；二者的背离是理解定价、泡沫与品牌溢价的钥匙",
      "applicable_scenarios": [
        "比较同等功能的品牌商品为何售价悬殊",
        "评估软件升级节省的工时能否抵消费用涨幅"
      ],
      "questions": [
        "这个东西的使用价值（真实效用）和交换价值（市场价格）各是多少？二者的裂口是机会还是泡沫？"
      ],
      "limitations": [
        "先核对目标用户看重的服务、便利与身份认同，不能仅凭功能相近就认定溢价是泡沫。"
      ],
      "related_models": [
        "economics.supply-and-demand",
        "marketing.marketing-mix"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 14,
        "label": "商品二重性（使用价值/交换价值）"
      }
    },
    {
      "id": "capital.general-formula-of-capital",
      "name": "价值形式与资本总公式",
      "discipline": "资本论",
      "description": "货币不是目的而是价值形式；资本的运动是货币—商品—更多货币，增殖（G′>G）是资本存在的理由，不增殖的钱只是货币不是资本",
      "applicable_scenarios": [
        "比较薄利快销与高毛利长账期订单的资金回报",
        "追踪一批货从采购到回款的增值来源"
      ],
      "questions": [
        "这笔钱的循环一周能增殖多少、多快？增殖来自真实价值创造还是纯粹的价差搬运？"
      ],
      "limitations": [
        "按完整周转周期扣除各环节投入并核实回款，不能把发货时的账面毛利当成可再投的资金。"
      ],
      "related_models": [
        "accounting.cash-flow",
        "finance.time-value-and-discounting"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 16,
        "label": "价值形式与资本总公式（G-W-G′，补充）"
      }
    },
    {
      "id": "capital.labor-power-as-a-commodity",
      "name": "劳动力成为商品",
      "discipline": "资本论",
      "description": "劳动者出卖的不是劳动而是劳动力；劳动力的价值（维持再生产所需）与其使用价值（能创造更多价值）之间的差额，是一切利润的来源",
      "applicable_scenarios": [
        "拆解外包人员工资与客户支付的服务费之差",
        "比较设计师受雇与独立接单时的收益归属"
      ],
      "questions": [
        "这笔交易里谁在出售『能生产更多价值的能力』？买方赚取的差额来自哪里？"
      ],
      "limitations": [
        "核算获客、设备和空闲期成本及风险承担后，再解释客户报价与工资之间的差额。"
      ],
      "related_models": [
        "capital.surplus-value",
        "economics.opportunity-cost"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 18,
        "label": "劳动力成为商品"
      }
    },
    {
      "id": "capital.surplus-value",
      "name": "剩余价值",
      "discipline": "资本论",
      "description": "绝对剩余价值靠延长劳动时间、提高强度取得；相对剩余价值靠技术进步压缩必要劳动时间取得——这是企业压榨利润的两条基本路径",
      "applicable_scenarios": [
        "区分工厂增产中加班与工艺改进的贡献",
        "核查客服人均结单量上升是否靠压缩休息时间"
      ],
      "questions": [
        "这家公司的利润增长，是靠『多干』（加班、扩张）还是靠『少花』（技术、效率）？哪条路快到头了？"
      ],
      "limitations": [
        "比较同等质量下的实际工时、劳动强度和单位产出，排除涨价带来的利润增长。"
      ],
      "related_models": [
        "capital.productive-forces-and-relations-of-production",
        "functions.variable-isolation"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 20,
        "label": "剩余价值（绝对/相对）"
      }
    },
    {
      "id": "capital.accumulation-and-concentration",
      "name": "资本积累与集中",
      "discipline": "资本论",
      "description": "剩余价值再投入形成积累，竞争与信用推动资本向头部集中（积聚+集中），规模壁垒由此而来",
      "applicable_scenarios": [
        "追踪连锁企业如何用门店利润扩张网点",
        "评估行业并购后小企业的进入成本"
      ],
      "questions": [
        "这个行业的利润正在被谁再投资、向谁集中？分散格局还能维持多久？"
      ],
      "limitations": [
        "区分利润再投资、并购和短期补贴的作用，核实规模能否持续降低成本或提高进入门槛。"
      ],
      "related_models": [
        "systems.feedback-loops",
        "investing.economic-moat"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 22,
        "label": "资本积累与集中"
      }
    },
    {
      "id": "capital.alienated-labor",
      "name": "异化劳动",
      "discipline": "资本论",
      "description": "劳动者同劳动产品、劳动过程、类本质、他人相异化——当工作只剩谋生手段、人与成果彻底分离，效率与忠诚都会系统性流失",
      "applicable_scenarios": [
        "调查流水线员工长期看不到成品对工作投入的影响",
        "复盘客服失去处理问题的自主权后为何频繁离职"
      ],
      "questions": [
        "这个岗位上的人能感受到自己劳动的意义和成果吗？异化程度是否在透支组织？"
      ],
      "limitations": [
        "核实员工是否长期脱离成果、决策或协作关系，不能凭一次抱怨就判定劳动异化。"
      ],
      "related_models": [
        "psychology.self-determination-theory",
        "systems.structure-drives-behavior"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 24,
        "label": "异化劳动"
      }
    },
    {
      "id": "capital.productive-forces-and-relations-of-production",
      "name": "生产力与生产关系",
      "discipline": "资本论",
      "description": "生产力（技术、工具、劳动者）发展会冲击既有生产关系（产权、分配、组织形式）；不相适应时变革必然发生",
      "applicable_scenarios": [
        "评估自动化上线后按工时计酬是否阻碍推广",
        "排查跨部门数据共享受哪些权限和分成规则限制"
      ],
      "questions": [
        "新技术（生产力）正在被哪种旧的生产关系（股权、雇佣、分配制度）束缚？谁先松绑谁先赢？"
      ],
      "limitations": [
        "先查工具性能与人员技能，再用小范围规则调整检验制度是否确实限制了产出。"
      ],
      "related_models": [
        "economics.incentives",
        "history.path-dependence"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 26,
        "label": "生产力与生产关系"
      }
    },
    {
      "id": "capital.cyclical-crises",
      "name": "危机的周期性",
      "discipline": "资本论",
      "description": "生产无限扩张与有支付能力的需求相对不足的矛盾，使危机呈周期性爆发；过热—出清—复苏是资本运动的内在节律",
      "applicable_scenarios": [
        "在行业库存积压时评估新建产线计划",
        "判断降价清库存后是否具备恢复生产的需求基础"
      ],
      "questions": [
        "当前处于周期的哪个阶段？过剩产能（库存、泡沫、冗余组织）会以什么形式出清？"
      ],
      "limitations": [
        "结合订单、库存和产能利用率判断供需变化，不能用上轮周期长度推算本轮见底日期。"
      ],
      "related_models": [
        "finance.cycles",
        "systems.stocks-and-flows"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 28,
        "label": "危机的周期性"
      }
    },
    {
      "id": "capital.value-creation-delivery-and-capture",
      "name": "价值创造—传递—获取三段分析",
      "discipline": "资本论",
      "description": "把一家公司的业务拆到「价值创造—价值传递—价值获取」三段，检查每一段由谁承担、由谁获益",
      "applicable_scenarios": [
        "核对创作者、内容平台与广告代理的贡献和分成",
        "重谈厂家与经销商之间的售后责任和利润分配"
      ],
      "questions": [
        "创造价值的人、传递价值的渠道、获取价值的股东，三者是否错位？错位处在积累什么怨气？"
      ],
      "limitations": [
        "逐段列明成本、风险与实际所得，避免用抽成比例直接推断各方净收益或贡献大小。"
      ],
      "related_models": [
        "capital.labor-power-as-a-commodity",
        "systems.boundaries"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 30,
        "label": "价值创造—传递—获取三段分析（补充）"
      }
    },
    {
      "id": "contradiction.universality",
      "name": "矛盾的普遍性",
      "discipline": "矛盾论",
      "description": "矛盾存在于一切事物的发展过程中，贯穿每一过程的始终；没有矛盾就没有世界——分析时先默认「矛盾一定存在，没找到是我的问题」",
      "applicable_scenarios": [
        "上线前排查进度、质量和预算之间的冲突",
        "梳理销售承诺与交付能力之间的潜在分歧"
      ],
      "questions": [
        "这个局面里相互对立又相互依存的力量各是什么？我真的把矛盾找全了吗？"
      ],
      "limitations": [
        "指出双方争用的资源或相互制约的机制，避免把所有差异都列成冲突。"
      ],
      "related_models": [
        "contradiction.unity-of-opposites",
        "engineering.constraints-and-tradeoffs"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 65,
        "label": "矛盾的普遍性"
      }
    },
    {
      "id": "contradiction.particularity",
      "name": "矛盾的特殊性",
      "discipline": "矛盾论",
      "description": "不同事物的矛盾各有特点，同一事物在不同发展阶段的矛盾也各有特点；具体问题具体分析是马克思主义活的灵魂",
      "applicable_scenarios": [
        "判断直营店的管理办法能否移植到加盟店",
        "评估初创团队扩编后是否仍适合全员共同决策"
      ],
      "questions": [
        "这个矛盾和别人家的、和上一阶段的有什么不同？照搬的方案哪里会水土不服？"
      ],
      "limitations": [
        "说明情境差异如何改变原方案的成立条件，不能以情况特殊为由排除一切可借鉴经验。"
      ],
      "related_models": [
        "practice.avoiding-dogmatism-and-empiricism",
        "history.path-dependence"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 67,
        "label": "矛盾的特殊性"
      }
    },
    {
      "id": "contradiction.principal-and-secondary-contradictions",
      "name": "主要矛盾与次要矛盾",
      "discipline": "矛盾论",
      "description": "在复杂过程中，必有一种矛盾居于支配地位、对发展起决定作用；全力找出并捉住主要矛盾，次要矛盾随之易解",
      "applicable_scenarios": [
        "在获客不足与客户流失并存时安排增长预算",
        "项目延期时确定先稳定需求还是先补充人手"
      ],
      "questions": [
        "所有问题里，哪一个一解决、其他问题就好办？我现在的资源是否正砸在主要矛盾上？"
      ],
      "limitations": [
        "逐项检验解决后还有哪些问题会随之缓解，避免按催促次数排序。"
      ],
      "related_models": [
        "contradiction.principal-aspect",
        "systems.leverage-points"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 69,
        "label": "主要矛盾与次要矛盾"
      }
    },
    {
      "id": "contradiction.principal-aspect",
      "name": "矛盾的主要方面",
      "discipline": "矛盾论",
      "description": "矛盾双方中处于支配地位、决定事物性质的一方叫主要方面；事物的性质由主要方面规定",
      "applicable_scenarios": [
        "判断交货量主要受订单不足还是产能不足制约",
        "识别劳资谈判中哪一方更能决定合同条款"
      ],
      "questions": [
        "这对矛盾里目前是哪一方占上风、决定着事情的性质？我评价它时用对了主导面吗？"
      ],
      "limitations": [
        "先固定一对矛盾，再用实际结果辨认主导方，避免把不同问题的优先级混入判断。"
      ],
      "related_models": [
        "contradiction.conditions-for-reversal",
        "economics.supply-and-demand"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 71,
        "label": "矛盾的主要方面"
      }
    },
    {
      "id": "contradiction.unity-of-opposites",
      "name": "对立统一",
      "discipline": "矛盾论",
      "description": "矛盾双方既相互排斥斗争，又相互依存、互为存在条件；只见对立不见统一，或只讲调和不见斗争，都是片面性",
      "applicable_scenarios": [
        "协调平台抽成与商户持续经营的需要",
        "设计既保留门店自主权又维护品牌一致性的规则"
      ],
      "questions": [
        "这对立的两方各自以对方为存在条件的地方在哪？我是否把可以共存的力量当成了你死我活？"
      ],
      "limitations": [
        "列出双方各自依赖对方的条件和不能让步的利益，避免用共同目标掩盖分配冲突。"
      ],
      "related_models": [
        "contradiction.antagonistic-and-non-antagonistic-contradictions",
        "capital.value-creation-delivery-and-capture"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 73,
        "label": "对立统一"
      }
    },
    {
      "id": "contradiction.balance-and-priorities",
      "name": "两点论与重点论",
      "discipline": "矛盾论",
      "description": "既要看到矛盾双方、看到主要与次要（两点论），又要分清主次、抓住重点（重点论）；反对一点论，也反对均衡论",
      "applicable_scenarios": [
        "集中人手修复核心故障时安排其他风险的监测",
        "制定以回款为先又兼顾老客户续约的销售计划"
      ],
      "questions": [
        "我的分析是不是只讲了一面？或者面面俱到却没有重点？哪20%的矛盾决定80%的走向？"
      ],
      "limitations": [
        "写明哪项优先投入、哪些只需监测及何时升级，避免把兼顾各方变成平均分配资源。"
      ],
      "related_models": [
        "contradiction.principal-and-secondary-contradictions",
        "self-management.first-things-first"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 75,
        "label": "两点论与重点论"
      }
    },
    {
      "id": "contradiction.conditions-for-reversal",
      "name": "矛盾双方的转化条件",
      "discipline": "矛盾论",
      "description": "主要与次要矛盾、矛盾的主要与次要方面，在一定条件下相互转化；条件变化，主次易位，策略必须跟着变",
      "applicable_scenarios": [
        "设定从扩张市场转向保全现金的预警条件",
        "判断订单增长何时会使交付能力取代获客成为瓶颈"
      ],
      "questions": [
        "什么条件出现时，现在的次要矛盾会升级为主要矛盾？哪个先行信号提示转化正在发生？"
      ],
      "limitations": [
        "预先写明主次互换的触发条件和观察期，避免看到单日波动就更换策略。"
      ],
      "related_models": [
        "complexity.phase-transition",
        "systems.time-delays"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 77,
        "label": "矛盾双方的转化条件"
      }
    },
    {
      "id": "contradiction.antagonistic-and-non-antagonistic-contradictions",
      "name": "对抗性矛盾与非对抗性矛盾",
      "discipline": "矛盾论",
      "description": "矛盾的性质分对抗（利益根本冲突）与非对抗（同一目标下的方式分歧）两类；不同性质的矛盾只能用不同的方法解决，混淆性质会把内部讨论变成敌我斗争",
      "applicable_scenarios": [
        "区分合伙人对控制权的争夺与经营方式分歧",
        "判断跨部门争议适合联合试验还是重新谈判利益分配"
      ],
      "questions": [
        "这个分歧是对抗性还是非对抗性的？我用的解决方法匹配矛盾的性质吗？"
      ],
      "limitations": [
        "核实各方目标和不可让步的条件是否相容，不能以争论的激烈程度定性。"
      ],
      "related_models": [
        "contradiction.unity-of-opposites",
        "anthropology.perspective-taking"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 79,
        "label": "对抗性矛盾与非对抗性矛盾（补充）"
      }
    },
    {
      "id": "practice.knowledge-and-action-cycle",
      "name": "实践-认识-再实践-再认识",
      "discipline": "实践论",
      "description": "认识从实践开始，经实践得到理论，再回到实践去检验和发展；认识运动是无限上升的螺旋，没有一次到位的终极方案",
      "applicable_scenarios": [
        "根据首批付费用户反馈调整下一轮产品试验",
        "复盘交付争议后在下个项目试用新版验收流程"
      ],
      "questions": [
        "我现在的认知处在第几循环？下一轮实践要检验什么假设？"
      ],
      "limitations": [
        "每轮都记录哪条假设因何种证据得到修正，以及下一轮要检验的变化，避免重复原有做法。"
      ],
      "related_models": [
        "engineering.mvp-iteration",
        "self-management.after-action-review"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 113,
        "label": "实践-认识-再实践-再认识"
      }
    },
    {
      "id": "practice.from-perception-to-reason",
      "name": "感性认识到理性认识的飞跃",
      "discipline": "实践论",
      "description": "实践产生感觉、印象等感性认识；积累足够材料后经过去粗取精、去伪存真、由此及彼、由表及里的改造制作，飞跃为概念与规律性的理性认识",
      "applicable_scenarios": [
        "从访谈和售后记录中归纳顾客退货的原因",
        "对照多次故障日志归纳共同触发条件"
      ],
      "questions": [
        "我手上的原始材料够多够真吗？我对它做过『十六字』加工，还是停留在印象层面就下了结论？"
      ],
      "limitations": [
        "区分原始观察与推断，用反例检验归纳出的规律，避免把重复转述当成多份独立证据。"
      ],
      "related_models": [
        "information.signal-to-noise-ratio",
        "statistics.correlation-and-causation"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 115,
        "label": "感性认识到理性认识的飞跃"
      }
    },
    {
      "id": "practice.practice-as-the-test-of-truth",
      "name": "实践是检验真理的唯一标准",
      "discipline": "实践论",
      "description": "理论是否正确，不依主观感觉而定，而依社会实践的结果而定；判定认识之是否真理，只能靠实践",
      "applicable_scenarios": [
        "用实际续费检验新增功能是否值得付费",
        "按预定观察期核对培训后返工率是否下降"
      ],
      "questions": [
        "我这个判断打算用什么可观察的实践结果来验收？验收标准和时间点写清楚了吗？"
      ],
      "limitations": [
        "事先确定验收指标和观察期限，不能用一次试点的短期波动裁定长期效果。"
      ],
      "related_models": [
        "modern-philosophy.falsifiability",
        "systems.time-delays"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 117,
        "label": "实践是检验真理的唯一标准"
      }
    },
    {
      "id": "practice.direct-and-indirect-experience",
      "name": "直接经验与间接经验",
      "discipline": "实践论",
      "description": "一切真知最终发源于直接经验；但人不能事事直接经验，多数知识是间接经验——而间接经验在源头处仍是前人与他人的直接经验，故须以我之实践加以消化验证",
      "applicable_scenarios": [
        "用自己的订单样本复核供应商宣称的处理效率",
        "转岗前通过跟岗核对他人描述的工作内容"
      ],
      "questions": [
        "这个结论是我亲验的，还是转手的？转手了几道？我该用哪个小实验亲自验证关键一环？"
      ],
      "limitations": [
        "追溯转述的原始条件，再亲自验证最影响判断的一环，避免用一次亲历否定全部外部证据。"
      ],
      "related_models": [
        "practice.investigation-before-judgment",
        "anthropology.participant-observation"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 119,
        "label": "直接经验与间接经验"
      }
    },
    {
      "id": "practice.unity-of-knowledge-and-action",
      "name": "知行合一",
      "discipline": "实践论",
      "description": "认识的能动作用须表现为从理性认识到实践的第二次飞跃——拿规律性的认识去能动地改造世界；知而不行，只是未知",
      "applicable_scenarios": [
        "把事故复盘结论落实为每次发布前的检查动作",
        "将保护专注时间的计划落实到每周日程"
      ],
      "questions": [
        "这个『知道』改变了我的哪个动作？如果行为没变，我是真的知道了吗？"
      ],
      "limitations": [
        "核对下一次遇到同类情境时行为是否改变，避免把口头认同或写完计划当作执行。"
      ],
      "related_models": [
        "praxis.from-models-to-action",
        "self-management.habit-loop"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 121,
        "label": "知行合一"
      }
    },
    {
      "id": "practice.investigation-before-judgment",
      "name": "没有调查就没有发言权",
      "discipline": "实践论",
      "description": "你对某个问题没有调查，就停止你对某个问题的发言权；一切结论产生于调查情况的末尾，而不是在它的先头",
      "applicable_scenarios": [
        "调整排班前跟访不同班次的一线员工",
        "判断客户流失原因前访谈已退订用户并核对服务记录"
      ],
      "questions": [
        "我这个观点背后是调查还是想象？发言权我挣到了吗？"
      ],
      "limitations": [
        "主动接触与初步判断不符的样本，避免只访谈方便联系或赞同自己的人。"
      ],
      "related_models": [
        "anthropology.participant-observation",
        "cognition.confirmation-bias"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 123,
        "label": "没有调查就没有发言权（毛泽东，补充）"
      }
    },
    {
      "id": "practice.avoiding-dogmatism-and-empiricism",
      "name": "反对教条主义与经验主义",
      "discipline": "实践论",
      "description": "教条主义抱住本本拒绝对具体实践做具体分析，经验主义拘守局部经验误把一时一地当普遍真理——两者都以主观与客观相分裂为特征",
      "applicable_scenarios": [
        "检验行业标准流程是否适合小批量定制订单",
        "审查单店促销经验能否在其他城市复制"
      ],
      "questions": [
        "我现在是拿书本/惯例压事实（教条），还是拿个案当规律（经验主义）？"
      ],
      "limitations": [
        "列出原方法成立的条件并检查失败案例，避免仅凭权威推荐或一次成功就全面推广。"
      ],
      "related_models": [
        "contradiction.particularity",
        "statistics.survivorship-bias"
      ],
      "source": {
        "file": "references/00-three-methodologies.md",
        "line": 125,
        "label": "反对教条主义与经验主义（补充）"
      }
    },
    {
      "id": "thermodynamics.entropy-increase",
      "name": "熵增定律",
      "discipline": "熵与热力学",
      "description": "孤立系统的熵（无序度）只增不减，混乱是默认状态，秩序是例外且需持续付出代价",
      "applicable_scenarios": [
        "追查共享文档为何越积越乱",
        "估算设备停保后积压的检修任务"
      ],
      "questions": [
        "这个系统是在封闭运行还是与外界交换？如果切断一切外部输入，它多久会退化到无序？"
      ],
      "limitations": [
        "用于组织管理时只作类比，先记录重复文档或漏检次数，再判断哪些维护工作中断了。"
      ],
      "related_models": [
        "thermodynamics.open-systems",
        "systems.stocks-and-flows"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 16,
        "label": "熵增定律"
      }
    },
    {
      "id": "thermodynamics.dissipative-structures",
      "name": "耗散结构",
      "discipline": "熵与热力学",
      "description": "远离平衡态的开放系统可通过持续耗散能量与物质，自发涌现出更高层级的有序（城市、生命、企业皆然）",
      "applicable_scenarios": [
        "盘点开源项目保持更新所需的贡献",
        "评估志愿者流失后社区食堂能否持续供餐"
      ],
      "questions": [
        "这份有序靠哪几条'流'维持（能量流、物质流、信息流、人才流、资金流）？哪条流先断，系统就先垮？"
      ],
      "limitations": [
        "持续投入也可能被浪费，需要追踪每项投入怎样维持分工或服务，并核对中断后的变化。"
      ],
      "related_models": [
        "systems.stocks-and-flows",
        "complexity.self-organization"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 18,
        "label": "耗散结构"
      }
    },
    {
      "id": "thermodynamics.open-systems",
      "name": "开放系统",
      "discipline": "熵与热力学",
      "description": "只有与外界交换物质、能量、信息的系统才能对抗熵增；封闭等于缓慢死亡",
      "applicable_scenarios": [
        "决定研发团队何时引入外部评审",
        "为长期服务老客户的产品收集新用户反馈"
      ],
      "questions": [
        "它的开放接口是什么（新人、新技术、新市场、新信息）？当前的封闭是主动保护还是惰性？保护的代价是不是慢性死亡？"
      ],
      "limitations": [
        "开放前先划定保密范围和筛选标准，再比较外部信息带来的纠错收益与处理成本。"
      ],
      "related_models": [
        "systems.boundaries",
        "information.signal-to-noise-ratio"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 20,
        "label": "开放系统"
      }
    },
    {
      "id": "thermodynamics.maxwells-demon",
      "name": "麦克斯韦妖",
      "discipline": "熵与热力学",
      "description": "思想实验中的\"妖\"靠获取分子速度信息做分拣，不直接做功即可降熵——信息是负熵，但获取和处理信息本身有成本",
      "applicable_scenarios": [
        "比较人工分派和自动分派客服工单的成本",
        "决定投稿初审需要收集哪些信息"
      ],
      "questions": [
        "这个系统里谁在扮演'分拣者'（筛选机制、规则、把关人）？它靠信息还是靠蛮力维持秩序？获取关键信息的成本是否被低估？"
      ],
      "limitations": [
        "核算筛选收益时要扣除信息采集、规则维护和误筛后重新处理的成本。"
      ],
      "related_models": [
        "information.channel-capacity",
        "functions.marginal-analysis"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 22,
        "label": "麦克斯韦妖（信息对抗熵增）"
      }
    },
    {
      "id": "thermodynamics.free-energy",
      "name": "自由能",
      "discipline": "熵与热力学",
      "description": "能做有用功的是自由能而非总能量；资源总量≠可调动资源",
      "applicable_scenarios": [
        "核算本周能抽调多少人手支援交付",
        "盘点紧急付款前能动用的现金"
      ],
      "questions": [
        "账面资源里有多少是真正可支配的'自由能'（可动用现金、可投入人力、可分配时间），多少是被锁死的名义存量？"
      ],
      "limitations": [
        "按任务截止日扣除已承诺、受限和来不及调拨的资源，避免把账面余额全算进去。"
      ],
      "related_models": [
        "finance.liquidity",
        "engineering.constraints-and-tradeoffs"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 24,
        "label": "自由能"
      }
    },
    {
      "id": "thermodynamics.irreversibility",
      "name": "不可逆性",
      "discipline": "熵与热力学",
      "description": "打碎容易复原难，大量过程不可逆，修复成本远高于预防成本",
      "applicable_scenarios": [
        "决定迁移后何时删除旧数据库",
        "评估拆除旧产线前是否保留试产能力"
      ],
      "questions": [
        "这个动作造成的损伤可逆吗？若不可逆或修复极贵，值得用多高的前置成本去预防？"
      ],
      "limitations": [
        "先演练恢复步骤并估算耗时和损失，再区分无法恢复与恢复代价过高。"
      ],
      "related_models": [
        "engineering.redundancy",
        "engineering.failure-mode-analysis"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 26,
        "label": "不可逆性（时间之箭）"
      }
    },
    {
      "id": "systems.elements-connections-purpose",
      "name": "要素-连接-目标",
      "discipline": "系统论",
      "description": "系统三件套：看得见的要素、看不见但更要命的连接、决定整体行为的目标；换要素影响最小，换目标影响最大",
      "applicable_scenarios": [
        "排查客服增员后投诉仍然积压的原因",
        "分析销售承诺与交付能力为何脱节"
      ],
      "questions": [
        "要素有哪些？连接关系是什么？系统真正的目标是什么（由实际行为反推，而非听其宣称）？三者中动哪个会根本改变局面？"
      ],
      "limitations": [
        "从实际考核和资源分配核对团队追求的目标，避免只看组织图和口号。"
      ],
      "related_models": [
        "systems.structure-drives-behavior",
        "economics.incentives"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 47,
        "label": "要素-连接-目标"
      }
    },
    {
      "id": "systems.feedback-loops",
      "name": "正/负反馈回路",
      "discipline": "系统论",
      "description": "正反馈（增强回路）滚雪球、自我强化；负反馈（调节回路）求稳定、拉向目标；系统行为是两者博弈的结果",
      "applicable_scenarios": [
        "分析用户推荐如何带来更多推荐者",
        "排查反复补货却时常缺货的原因"
      ],
      "questions": [
        "主导回路是哪个？正反馈的滚雪球引擎是什么？负反馈的刹车装在哪、会不会踩得太迟？"
      ],
      "limitations": [
        "先追踪结果怎样反过来改变起因，只有单向影响时不能认定存在反馈回路。"
      ],
      "related_models": [
        "systems.time-delays",
        "complexity.network-effects"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 49,
        "label": "正/负反馈回路"
      }
    },
    {
      "id": "systems.stocks-and-flows",
      "name": "存量与流量",
      "discipline": "系统论",
      "description": "存量是浴缸水位（积累量），流量是进出水龙头（变化率）；人盯流量，系统由存量决定",
      "applicable_scenarios": [
        "按新增和解决工单数估计积压量",
        "核对每月收付款与账户余额变化"
      ],
      "questions": [
        "关键存量是什么（信任、技能、现金、用户、口碑）？流入流出各是多少？要改变存量，拧哪个水龙头杠杆最大？"
      ],
      "limitations": [
        "流入和流出须按同一时段、同一单位计算，并用期初和期末存量核对差额。"
      ],
      "related_models": [
        "accounting.financial-statement-linkages",
        "functions.exponential-growth-and-compounding"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 51,
        "label": "存量与流量"
      }
    },
    {
      "id": "systems.time-delays",
      "name": "时间延迟",
      "discipline": "系统论",
      "description": "行动与结果之间必有延迟；延迟导致过度反应、振荡与误判，在负反馈回路中尤其危险",
      "applicable_scenarios": [
        "决定广告投放多久后评估成交效果",
        "安排新员工培训后的独立上岗评估"
      ],
      "questions": [
        "这个决策的效果多久才显现？当前数据反映的是多久之前的动作？我们会不会因等不及而过度加码，或因没耐心而提前放弃？"
      ],
      "limitations": [
        "按行动批次追踪结果并预设复查日期，超期仍无改善时应重查因果假设。"
      ],
      "related_models": [
        "systems.feedback-loops",
        "statistics.correlation-and-causation"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 53,
        "label": "时间延迟"
      }
    },
    {
      "id": "systems.leverage-points",
      "name": "系统杠杆点",
      "discipline": "系统论",
      "description": "干预点效力由弱到强：参数调节 < 缓冲器与存量结构 < 信息流 < 规则与激励 < 自组织能力 < 系统目标 < 范式（心智模式）",
      "applicable_scenarios": [
        "在增加审批人和下放审批权之间取舍",
        "比较增设质检岗与调整计件奖励的效果"
      ],
      "questions": [
        "我们拧的是哪一层杠杆？是不是只在调参数（加钱、加人、加KPI），而回避了改规则、改目标、改范式？"
      ],
      "limitations": [
        "改变规则前先小范围试行，同时观察目标指标和转移给其他环节的负担。"
      ],
      "related_models": [
        "contradiction.principal-and-secondary-contradictions",
        "economics.incentives"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 55,
        "label": "系统杠杆点（Meadows）"
      }
    },
    {
      "id": "systems.system-traps",
      "name": "系统陷阱",
      "discipline": "系统论",
      "description": "经典病态结构——公地悲剧（个体理性集体毁灭）、目标侵蚀（标准悄悄滑坡）、富者愈富（正反馈垄断）、转嫁负担（治标成瘾损害治本能力）、政策阻抗（子系统目标互搏）",
      "applicable_scenarios": [
        "追查团队为何反复靠加班赶工",
        "分析多个部门抢占共享设备的原因"
      ],
      "questions": [
        "这个困局对应哪种经典陷阱？大家在薅公共资源吗？标准在滑坡吗？是在用止痛药掩盖病灶吗？"
      ],
      "limitations": [
        "先还原各方短期获益和长期代价如何相互强化，单次失误不足以判定系统陷阱。"
      ],
      "related_models": [
        "economics.externalities",
        "systems.feedback-loops"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 57,
        "label": "系统陷阱"
      }
    },
    {
      "id": "systems.boundaries",
      "name": "系统边界",
      "discipline": "系统论",
      "description": "边界划在哪决定你看见什么、漏掉什么；被划到界外的\"外部性\"常常恰是问题根源",
      "applicable_scenarios": [
        "测算外包后内部协调与返工的成本",
        "评估自助结账给顾客增加的操作时间"
      ],
      "questions": [
        "我画的系统边界把谁排除在外了？被归为'外部环境'的因素里，有没有其实应纳入系统内的关键互动方？"
      ],
      "limitations": [
        "逐项列出被排除的参与者和成本，优先纳入足以改变决策的影响。"
      ],
      "related_models": [
        "economics.externalities",
        "capital.value-creation-delivery-and-capture"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 59,
        "label": "系统边界"
      }
    },
    {
      "id": "systems.structure-drives-behavior",
      "name": "结构决定行为",
      "discipline": "系统论",
      "description": "同样的人放进不同结构会做出不同行为；归因于人品之前，先归因于结构",
      "applicable_scenarios": [
        "调查换人后仍发生的交接遗漏",
        "排查销售员普遍偏向短期订单的原因"
      ],
      "questions": [
        "这个'人的问题'换谁来都会发生吗？如果换谁都犯错，那是结构的错——结构错在哪一环？"
      ],
      "limitations": [
        "比较不同人在同一岗位和同一人在不同规则下的表现，再区分制度影响与个人差异。"
      ],
      "related_models": [
        "economics.incentives",
        "history.structure-and-agency"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 61,
        "label": "结构决定行为"
      }
    },
    {
      "id": "engineering.modularity",
      "name": "分解与模块化",
      "discipline": "工程学",
      "description": "把复杂系统拆成高内聚、低耦合的模块，接口清晰、可独立开发测试替换",
      "applicable_scenarios": [
        "拆分经常一起出错的导入和校验流程",
        "为更换支付服务商设计独立接口"
      ],
      "questions": [
        "这个大问题能否切成模块？各模块的接口是什么？哪个模块最脆弱、最该可替换？是否存在'改一处动全身'的恶性耦合？"
      ],
      "limitations": [
        "用一次真实变更检查需要同步改动的模块数量，若依赖反而增多就重新划分边界。"
      ],
      "related_models": [
        "systems.boundaries",
        "engineering.reuse-and-standardization"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 82,
        "label": "分解与模块化"
      }
    },
    {
      "id": "engineering.redundancy",
      "name": "冗余设计",
      "discipline": "工程学",
      "description": "关键路径必须有备份（双引擎、备胎、数据多副本）；冗余看似浪费，实为可靠性的价格",
      "applicable_scenarios": [
        "为订单服务安排备用数据库",
        "给只有一人掌握的关键岗位安排替补"
      ],
      "questions": [
        "单点故障在哪里？它挂了是不是全链条全挂？为关键节点加备份的成本，比起故障损失是否划算？"
      ],
      "limitations": [
        "检查主备是否依赖同一故障点，并在主方案不可用时实际演练切换。"
      ],
      "related_models": [
        "engineering.failure-mode-analysis",
        "thermodynamics.irreversibility"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 84,
        "label": "冗余设计"
      }
    },
    {
      "id": "engineering.reuse-and-standardization",
      "name": "复用与标准化",
      "discipline": "工程学",
      "description": "成熟方案不重复造轮子；标准件、标准流程降低成本与出错率，把创造力留给真正的创新点",
      "applicable_scenarios": [
        "为多个项目提取共用的日期处理组件",
        "统一门店交接时的库存核对清单"
      ],
      "questions": [
        "这件事里哪些部分已有现成可靠方案可直接复用？真正需要原创的是哪10%？我们是否在重复发明一个更差的轮子？"
      ],
      "limitations": [
        "把各场景的例外逐项列出，若适配例外比单独维护更费力就缩小共用范围。"
      ],
      "related_models": [
        "engineering.modularity",
        "contradiction.particularity"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 86,
        "label": "复用与标准化"
      }
    },
    {
      "id": "engineering.mvp-iteration",
      "name": "MVP与快速迭代",
      "discipline": "工程学",
      "description": "先做最小可行产品验证核心假设，用真实反馈代替闭门推演，小步快跑、快速纠错",
      "applicable_scenarios": [
        "用人工接单验证预约服务需求",
        "用小样本原型验证重写工具能否提速"
      ],
      "questions": [
        "这个计划的核心假设是什么？验证它所需的最小版本是什么、多久能拿到真实反馈？大而全的设计里，哪些是未经验证的幻想？"
      ],
      "limitations": [
        "试验前写清哪些结果会推翻核心假设，并保留安全和数据完整性所需的检查。"
      ],
      "related_models": [
        "modern-philosophy.falsifiability",
        "practice.knowledge-and-action-cycle"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 88,
        "label": "MVP与快速迭代"
      }
    },
    {
      "id": "engineering.robustness",
      "name": "鲁棒性",
      "discipline": "工程学",
      "description": "好系统不依赖理想条件，能在输入波动、环境恶化、操作失误下仍然工作",
      "applicable_scenarios": [
        "测试网络间歇中断时表单能否保存",
        "核对原料延迟到货时生产计划能否兑现"
      ],
      "questions": [
        "这个方案对前提假设有多敏感？假设偏了20%还成立吗？压力测试（最坏情况）下它会优雅降级还是直接崩溃？"
      ],
      "limitations": [
        "明确可承受的扰动范围和最低服务要求，单次正常运行无法证明方案能抵抗波动。"
      ],
      "related_models": [
        "engineering.failure-mode-analysis",
        "investing.margin-of-safety"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 90,
        "label": "鲁棒性"
      }
    },
    {
      "id": "engineering.constraints-and-tradeoffs",
      "name": "约束与权衡",
      "discipline": "工程学",
      "description": "工程即权衡——成本、质量、速度、范围不可兼得，任何方案先问约束",
      "applicable_scenarios": [
        "在固定交付日下决定删减哪些功能",
        "在有限电池容量下平衡采样频率与续航"
      ],
      "questions": [
        "硬约束是什么（预算、时间、物理极限、法规）？我们宣称'全都要'的地方，实际正在牺牲哪一项？"
      ],
      "limitations": [
        "先区分不可突破的底线和可协商的偏好，排除越过底线的方案后再比较得失。"
      ],
      "related_models": [
        "economics.opportunity-cost",
        "contradiction.balance-and-priorities"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 92,
        "label": "约束与权衡（没有银弹）"
      }
    },
    {
      "id": "engineering.failure-mode-analysis",
      "name": "故障模式分析",
      "discipline": "工程学",
      "description": "预先枚举一切可能的故障模式，按概率×严重度×可检测性排优先级，对高危项先行设防",
      "applicable_scenarios": [
        "给上线前的支付异常测试排优先级",
        "检查冷链运输中容易漏报的温控故障"
      ],
      "questions": [
        "最可能以哪几种方式失败？每种失败的概率、后果、事前可检测性如何？排第一的故障模式有预案吗？"
      ],
      "limitations": [
        "对后果严重且难以及时发现的故障单独审查，避免粗略的概率评分掩盖风险。"
      ],
      "related_models": [
        "statistics.base-rate",
        "engineering.redundancy"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 94,
        "label": "故障模式分析（FMEA）"
      }
    },
    {
      "id": "functions.input-output-mapping",
      "name": "输入-输出映射",
      "discipline": "函数思维",
      "description": "任何结果都可视为若干输入变量的函数；改变不了输出，就先检查输入与映射关系",
      "applicable_scenarios": [
        "拆解工厂日产量受哪些工序影响",
        "梳理报名人数与曝光量和报名完成率的关系"
      ],
      "questions": [
        "想改变的这个输出是哪些输入的函数？各输入的权重与可控性如何？花在不可控变量上的精力是否过多？"
      ],
      "limitations": [
        "区分可控输入和外部条件，未用实际数据验证前只列候选变量，不给出精确权重。"
      ],
      "related_models": [
        "functions.variable-isolation",
        "systems.elements-connections-purpose"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 115,
        "label": "输入-输出映射"
      }
    },
    {
      "id": "functions.variable-isolation",
      "name": "变量分离",
      "discipline": "函数思维",
      "description": "多变量纠缠时固定其余、单变量分析（偏导思维），先找出主变量",
      "applicable_scenarios": [
        "固定流量来源测试不同页面标题",
        "用同一份数据比较两种排序算法的耗时"
      ],
      "questions": [
        "这几个纠缠变量能否分离考察？一次只动一个，哪个的边际影响最大？相关性里是否藏着混淆变量？"
      ],
      "limitations": [
        "若某项改动的效果随另一项条件变化，应补做组合对照，再判断哪个因素更重要。"
      ],
      "related_models": [
        "statistics.correlation-and-causation",
        "statistics.simpsons-paradox"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 117,
        "label": "变量分离"
      }
    },
    {
      "id": "functions.exponential-growth-and-compounding",
      "name": "指数与复利",
      "discipline": "函数思维",
      "description": "增长率作用于存量本身则呈指数；前期平缓得令人怀疑，后期陡峭得超出直觉；时间与增长率比本金更重要",
      "applicable_scenarios": [
        "比较收益再投入与定期提取的长期差异",
        "估算老用户持续邀请新用户时的增长"
      ],
      "questions": [
        "这是线性增长还是复利增长？若是复利，'利率'是什么、能否再提高一个点？我们是否在用线性直觉预判指数过程（传播、口碑、技术采纳）？"
      ],
      "limitations": [
        "先确认新增量能参与下一轮增长，再检验增长率下降或中途退出时结果如何变化。"
      ],
      "related_models": [
        "systems.feedback-loops",
        "functions.s-curve"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 119,
        "label": "指数与复利"
      }
    },
    {
      "id": "functions.marginal-analysis",
      "name": "边际",
      "discipline": "函数思维",
      "description": "决策不看总量看边际——下一单位投入带来多少产出；边际收益递减是普遍规律，理性人在边际收益=边际成本处停手",
      "applicable_scenarios": [
        "判断是否值得再增加一班配送",
        "比较多一小时复习投给不同科目的收益"
      ],
      "questions": [
        "再多投一份资源，边际产出多少、是否已低于边际成本？我们是在边际收益最高的环节加码，还是在已递减的领域继续堆量？"
      ],
      "limitations": [
        "比较下一单位投入的新增收益与新增成本，若跨过扩容门槛还要计入整笔扩容费用。"
      ],
      "related_models": [
        "economics.opportunity-cost",
        "engineering.constraints-and-tradeoffs"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 121,
        "label": "边际"
      }
    },
    {
      "id": "functions.extrema-and-inflection-points",
      "name": "极值与拐点",
      "discipline": "函数思维",
      "description": "最优值常在导数为零处；拐点（二阶导变号）是加速变减速、量变转质变的前兆",
      "applicable_scenarios": [
        "寻找使订单总利润最高的折扣幅度",
        "判断新增用户的增长速度何时开始放缓"
      ],
      "questions": [
        "这个指标是否并非越大越好、而是存在极值点？当前是否正接近拐点（增速见顶、成本陡升的临界区）？"
      ],
      "limitations": [
        "分别核对指标和增速的变化方向，增速回落时指标本身仍可能上升。"
      ],
      "related_models": [
        "functions.marginal-analysis",
        "systems.stocks-and-flows"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 123,
        "label": "极值与拐点"
      }
    },
    {
      "id": "functions.s-curve",
      "name": "S曲线",
      "discipline": "函数思维",
      "description": "技术、业务、技能的成长多呈S形：起步慢、爆发快、成熟平；一条曲线见顶前要启动第二条",
      "applicable_scenarios": [
        "判断现有产品的用户覆盖是否接近饱和",
        "决定技能进步放缓后何时尝试新练法"
      ],
      "questions": [
        "我们在这条S曲线的哪一段——酝酿期、爆发期还是平台期？平台期的投入产出比还划算吗？第二曲线何时启动（答案：第一条还在增长时）？"
      ],
      "limitations": [
        "先排查短期波动、渠道中断和测量口径变化，再把持续放缓视为接近平台期的信号。"
      ],
      "related_models": [
        "functions.extrema-and-inflection-points",
        "neuroscience.deliberate-practice"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 125,
        "label": "S曲线"
      }
    },
    {
      "id": "functions.convexity-and-concavity",
      "name": "凸性与凹性",
      "discipline": "函数思维",
      "description": "凸函数（损失有底、收益无上限，如期权、低成本试错）从波动中受益；凹函数相反，厌恶波动",
      "applicable_scenarios": [
        "比较小额多次试销与一次大批进货的损益",
        "评估固定报酬且承担延期赔偿的合同风险"
      ],
      "questions": [
        "这个策略的收益函数是凸还是凹？下行有底、上行不封顶的事可以大胆多试；上行有限、下行无底的事要极度小心——当前是哪种？"
      ],
      "limitations": [
        "比较同等幅度的有利和不利波动后，还要核对多次试错的累计损失是否超过承受上限。"
      ],
      "related_models": [
        "statistics.expected-value",
        "finance.risk-return-tradeoff"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 127,
        "label": "凸性与凹性"
      }
    },
    {
      "id": "complexity.emergence",
      "name": "涌现",
      "discipline": "复杂性科学",
      "description": "整体大于部分之和；宏观性质（意识、市场、蚁群智慧）无法从个体属性直接推导，也无法还原",
      "applicable_scenarios": [
        "排查没有事故却反复出现的堵车",
        "分析各部门按时交付但项目整体延期的原因"
      ],
      "questions": [
        "这个整体现象是哪个层级涌现的？只盯着个体层面（员工、神经元、单只股票）分析，是否漏掉了互动结构这个真正成因？"
      ],
      "limitations": [
        "先追踪个体间的互动，若单个故障已能解释全局现象，就不必诉诸涌现。"
      ],
      "related_models": [
        "complexity.self-organization",
        "systems.structure-drives-behavior"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 148,
        "label": "涌现"
      }
    },
    {
      "id": "complexity.self-organization",
      "name": "自组织",
      "discipline": "复杂性科学",
      "description": "无需中央指挥，简单规则+局部互动即可自下而上形成秩序（鸟群、市场、开源社区）",
      "applicable_scenarios": [
        "设计开源社区的任务认领规则",
        "让志愿者根据值班缺口自行换班"
      ],
      "questions": [
        "这里的秩序是设计出来的还是长出来的？能否不加强控制，而改几条简单规则（激励、信息透明、局部互动机制）让秩序自己涌现？"
      ],
      "limitations": [
        "试行自主分工时记录无人认领的任务，并为关键空缺指定兜底人。"
      ],
      "related_models": [
        "economics.incentives",
        "systems.leverage-points"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 150,
        "label": "自组织"
      }
    },
    {
      "id": "complexity.chaos-and-butterfly-effect",
      "name": "混沌与蝴蝶效应",
      "discipline": "复杂性科学",
      "description": "确定性系统对初始条件极端敏感，微小误差被指数放大，长期行为原则上不可预测（天气、股市）",
      "applicable_scenarios": [
        "评估天气预报能支撑多远的活动安排",
        "比较交通仿真中初始车距微调后的拥堵走势"
      ],
      "questions": [
        "这个系统是混沌型的吗？若是，长期精确预测本就是幻觉——是否该转向'情景预案+快速响应'，而非追求精确点预测？"
      ],
      "limitations": [
        "先固定外部条件并微调初值做对照，单次预测失准不足以证明系统混沌。"
      ],
      "related_models": [
        "functions.variable-isolation",
        "engineering.robustness"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 152,
        "label": "混沌与蝴蝶效应"
      }
    },
    {
      "id": "complexity.power-law",
      "name": "幂律分布",
      "discipline": "复杂性科学",
      "description": "复杂系统常产出幂律（长尾）而非正态：少数节点占绝大多数资源与影响，均值无意义，尾部不可忽视",
      "applicable_scenarios": [
        "评估店铺营收对少数爆款的依赖",
        "核查少数热门页面对站点流量均值的影响"
      ],
      "questions": [
        "这个领域的分布是正态还是幂律？若是幂律，'平均值'是否在误导决策？头部效应有多极端——该押注头部还是广撒网赌长尾？"
      ],
      "limitations": [
        "头部集中只能提示分布偏斜，外推极端值前还需比较其他长尾分布的拟合。"
      ],
      "related_models": [
        "statistics.expected-value",
        "networks.centrality"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 154,
        "label": "幂律分布"
      }
    },
    {
      "id": "complexity.phase-transition",
      "name": "相变与临界点",
      "discipline": "复杂性科学",
      "description": "连续量变积累到阈值引发不连续质变（水结冰、舆情爆发、生态崩溃）；临界点附近系统极度敏感",
      "applicable_scenarios": [
        "压测请求量增加到何处会引发排队激增",
        "观察社区争论何时从局部扩散到全站"
      ],
      "questions": [
        "系统存在临界阈值吗？当前距相变多远？有没有先行指标（波动加剧、恢复变慢）显示正在逼近临界点？"
      ],
      "limitations": [
        "一次突增可能源于外部冲击，先比较多轮相近负载下的响应和恢复过程。"
      ],
      "related_models": [
        "systems.feedback-loops",
        "contradiction.conditions-for-reversal"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 156,
        "label": "相变与临界点"
      }
    },
    {
      "id": "complexity.network-effects",
      "name": "网络效应",
      "discipline": "复杂性科学",
      "description": "节点价值随连接数增长（价值∝n²量级），强者愈强；冷启动是生死关，枢纽节点决定传播",
      "applicable_scenarios": [
        "决定二手交易平台先在哪个城区聚集买卖双方",
        "检验协作工具新增同事后老用户是否更常使用"
      ],
      "questions": [
        "这个产品的价值随用户增长而增长吗？冷启动的最小网络密度怎么达到？网络中的关键枢纽是谁——拿下或失去它们各意味着什么？"
      ],
      "limitations": [
        "排除补贴和推广影响后，再看新增用户是否改善老用户的匹配或协作体验。"
      ],
      "related_models": [
        "networks.density-and-redundancy",
        "economics.externalities"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 158,
        "label": "网络效应"
      }
    },
    {
      "id": "complexity.fractals-and-self-similarity",
      "name": "分形与自相似",
      "discipline": "复杂性科学",
      "description": "复杂系统的局部与整体常自相似，同一模式在不同尺度重复出现",
      "applicable_scenarios": [
        "比较小组和部门之间反复出现的审批瓶颈",
        "核对不同时间尺度下客流高峰的形态"
      ],
      "questions": [
        "这个问题在更大或更小尺度上是否重演（个人-团队-公司-行业）？某尺度验证过的解法能否迁移到相邻尺度？"
      ],
      "limitations": [
        "跨尺度迁移做法前要核实产生模式的机制，外观相似不足以证明机制相同。"
      ],
      "related_models": [
        "systems.boundaries",
        "contradiction.particularity"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 160,
        "label": "分形与自相似"
      }
    },
    {
      "id": "statistics.bayesian-updating",
      "name": "贝叶斯更新",
      "discipline": "概率统计",
      "description": "先验概率×证据似然→后验概率；观点应随证据持续修正，更新幅度取决于证据的区分度",
      "applicable_scenarios": [
        "根据试销订单修正新品需求判断",
        "用新增日志调整各个故障原因的排查顺序"
      ],
      "questions": [
        "我的先验是多少？这条证据在假设成立/不成立两种情况下出现的概率各是多少（似然比）？更新后的后验是多少——我是否看了证据却纹丝不动，或反应过度？"
      ],
      "limitations": [
        "核实证据是否同源，避免把同一条消息的多次转述当作独立证据反复更新。"
      ],
      "related_models": [
        "statistics.base-rate",
        "cognition.confirmation-bias"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 181,
        "label": "贝叶斯更新"
      }
    },
    {
      "id": "statistics.base-rate",
      "name": "基础概率",
      "discipline": "概率统计",
      "description": "个案判断前先查该类事件的基础发生率；罕见事件+不完美的检测=阳性大多是假阳性",
      "applicable_scenarios": [
        "结合历史故障率判断告警有多可信",
        "参考同类岗位的录取比例安排投递量"
      ],
      "questions": [
        "这类事的基础发生率是多少？我是否被鲜活个案带跑、忘了分母多大？罕见病检测阳性时，真患病的概率其实有多低？"
      ],
      "limitations": [
        "先核对统计对象、时间范围和分母，旧流程下的发生率未必适用于新流程。"
      ],
      "related_models": [
        "statistics.bayesian-updating",
        "cognition.availability-heuristic"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 183,
        "label": "基础概率（基率）"
      }
    },
    {
      "id": "statistics.law-of-large-numbers",
      "name": "大数定律",
      "discipline": "概率统计",
      "description": "样本量越大，观测均值越收敛于真实期望；小样本波动巨大，极端表现多出自小样本",
      "applicable_scenarios": [
        "判断新店首批访客的转化率能否代表常态",
        "比较不同样本量下配送平均耗时的波动"
      ],
      "questions": [
        "这个结论基于多大样本？小样本的惊人数字（某小店转化率50%、某新股民翻倍）是否只是噪音？多少样本才够下结论？"
      ],
      "limitations": [
        "先检查抽样范围和重复观测，若只调查回头客，问卷再多也无法代表全部顾客。"
      ],
      "related_models": [
        "statistics.survivorship-bias",
        "practice.from-perception-to-reason"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 185,
        "label": "大数定律"
      }
    },
    {
      "id": "statistics.regression-to-the-mean",
      "name": "均值回归",
      "discipline": "概率统计",
      "description": "极端表现之后倾向回归平均；极高极低的单期结果多含运气，下一次大概率没那么极端",
      "applicable_scenarios": [
        "评估只给低分学员补课后的成绩回升",
        "判断销售冠军下月业绩回落是否值得干预"
      ],
      "questions": [
        "这次极好/极差的表现里实力占多少、运气占多少？我们是否在奖励/惩罚一个即将自动回归均值的随机波动？"
      ],
      "limitations": [
        "选取起点同样极端的对照组，再把超出自然回落或反弹的差异纳入效果评估。"
      ],
      "related_models": [
        "statistics.correlation-and-causation",
        "functions.variable-isolation"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 187,
        "label": "均值回归"
      }
    },
    {
      "id": "statistics.survivorship-bias",
      "name": "幸存者偏差",
      "discipline": "概率统计",
      "description": "只看到\"活下来\"的样本，系统性忽略沉默的失败者，归因严重失真（成功学、返航轰炸机的弹孔）",
      "applicable_scenarios": [
        "复盘创业经验时追查已经停业的同行",
        "评估课程效果时纳入中途退课的学员"
      ],
      "questions": [
        "这个数据集里失败者、退出者、沉默者在哪？只采访了赢家吗？正确的问题或许是'失败者有什么不同'？"
      ],
      "limitations": [
        "从最初参与者名单追踪去向，将无法联系者单列，避免擅自判定其成败。"
      ],
      "related_models": [
        "statistics.base-rate",
        "history.whig-history-critique"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 189,
        "label": "幸存者偏差"
      }
    },
    {
      "id": "statistics.correlation-and-causation",
      "name": "相关≠因果",
      "discipline": "概率统计",
      "description": "相关可能来自因果、反向因果、共同原因或纯巧合；坐实因果需随机对照、自然实验或机制证据",
      "applicable_scenarios": [
        "检验使用新功能是否让用户留得更久",
        "判断培训参与度与工作表现为何同时提升"
      ],
      "questions": [
        "有没有可能是反过来的（B导致A）？有没有第三变量同时驱动两者？有什么机制或准实验证据能坐实因果？"
      ],
      "limitations": [
        "先核对时间顺序和共同影响因素，缺乏可信对照时只报告关联。"
      ],
      "related_models": [
        "functions.variable-isolation",
        "history.multiple-causation"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 191,
        "label": "相关≠因果"
      }
    },
    {
      "id": "statistics.expected-value",
      "name": "期望值",
      "discipline": "概率统计",
      "description": "决策价值=各结果概率×损益之和；长期重复中选期望为正的策略，同时盯住方差与破产风险",
      "applicable_scenarios": [
        "比较不同投标项目的中标机会与准备成本",
        "权衡设备预防性维护开销与停机损失"
      ],
      "questions": [
        "期望值是多少？即使期望为正，极端坏结果会否一次让我出局（仓位管理）？期望为负的事，我们是否因'万一呢'一直在做？"
      ],
      "limitations": [
        "算完平均收益还要检查最坏损失，单次失败就无法继续时不能只按期望值排序。"
      ],
      "related_models": [
        "finance.risk-return-tradeoff",
        "investing.margin-of-safety"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 193,
        "label": "期望值"
      }
    },
    {
      "id": "statistics.simpsons-paradox",
      "name": "辛普森悖论",
      "discipline": "概率统计",
      "description": "分组数据中成立的趋势，合并后可能反转（混杂变量在各组分布不均所致）",
      "applicable_scenarios": [
        "追查各渠道转化率上升但全站下滑的原因",
        "按工单难度复核客服团队的处理速度排名"
      ],
      "questions": [
        "这个总体结论按关键维度分组后还成立吗？合并数据是否掩盖了分组内相反的趋势？"
      ],
      "limitations": [
        "先按业务机制选分组变量并比较各组权重，避免反复切分直到找到想要的趋势。"
      ],
      "related_models": [
        "statistics.correlation-and-causation",
        "functions.variable-isolation"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 195,
        "label": "辛普森悖论"
      }
    },
    {
      "id": "statistics.gamblers-fallacy",
      "name": "赌徒谬误",
      "discipline": "概率统计",
      "description": "独立随机事件没有记忆，人们却从小样本强行读出规律（\"连涨必跌\"\"连败该转运\"）",
      "applicable_scenarios": [
        "判断连续抛出正面后反面的概率",
        "辨别抽奖连败后加注的理由是否成立"
      ],
      "questions": [
        "这些事件相互独立吗？若独立，'已经连输这么多该赢了'纯属幻觉；若不独立，真正的依赖机制是什么？"
      ],
      "limitations": [
        "先查是否有保底、无放回抽取等规则，只有独立且概率固定时才能忽略前次结果。"
      ],
      "related_models": [
        "statistics.law-of-large-numbers",
        "cognition.loss-aversion"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 197,
        "label": "赌徒谬误"
      }
    },
    {
      "id": "information.shannon-entropy",
      "name": "香农熵",
      "discipline": "信息论",
      "description": "信息熵度量不确定性的总量：事件越不可预测，其发生携带的信息量越大；各结果等概时熵最大",
      "applicable_scenarios": [
        "比较不同问卷选项能否区分受访者",
        "评估每日状态报告中哪些字段几乎不变"
      ],
      "questions": [
        "这个信源的不确定性有多高？若结果总是八九不离十，每次'汇报'传递的信息量其实接近零——这个信息流真的需要存在吗？"
      ],
      "limitations": [
        "删除低熵字段前先检查罕见取值的后果，低频异常也可能需要立即处置。"
      ],
      "related_models": [
        "information.surprisal",
        "engineering.failure-mode-analysis"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 218,
        "label": "香农熵"
      }
    },
    {
      "id": "information.signal-to-noise-ratio",
      "name": "信噪比",
      "discipline": "信息论",
      "description": "信号是有用信息，噪音是干扰；提升信噪比两条路：增强信号或削减噪音，后者常被忽视且更便宜",
      "applicable_scenarios": [
        "合并重复告警以突出待处理故障",
        "精简周报让负责人快速找出待决事项"
      ],
      "questions": [
        "这个沟通/报告/界面的信噪比是多少？读者要的信息被多少噪音稀释？砍掉哪些内容能不加新信息反而提高传递效率？"
      ],
      "limitations": [
        "按接收者要做的决定区分信号和噪音，删减后用历史案例检查是否漏掉关键信息。"
      ],
      "related_models": [
        "communication.audience-adaptation",
        "information.channel-capacity"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 220,
        "label": "信噪比"
      }
    },
    {
      "id": "information.redundancy",
      "name": "冗余度",
      "discipline": "信息论",
      "description": "冗余是抗噪的保险费——关键信息要重复、多渠道、多形式传递以防丢包；但冗余过多=啰嗦，信息量趋零",
      "applicable_scenarios": [
        "安排停机通知的备用渠道和回执",
        "交接班时让接班人复述尚未处理的风险"
      ],
      "questions": [
        "这条关键信息只传了一次、走了一个渠道吗？丢包风险多大，值得加多少冗余（复述、确认、备份）？反过来，冗余是否已高到让读者直接跳过？"
      ],
      "limitations": [
        "检查备用渠道是否依赖同一系统，并用实际确认率判断重复通知是否有用。"
      ],
      "related_models": [
        "engineering.redundancy",
        "information.signal-to-noise-ratio"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 222,
        "label": "冗余度"
      }
    },
    {
      "id": "information.coding-and-compression",
      "name": "编码与压缩",
      "discipline": "信息论",
      "description": "好编码用最短符号表达最高频信息（霍夫曼编码思想）；压缩=提炼本质模式，有损压缩先丢最不重要的",
      "applicable_scenarios": [
        "把长篇研究报告压缩成一页决策摘要",
        "为手机界面上的常见操作设计短标签"
      ],
      "questions": [
        "这份表达能否压缩——用更少的字传达同样信息？高频概念有没有'短码'（术语、图标、约定俗成的暗号）？压缩时会丢掉哪些关键限定？"
      ],
      "limitations": [
        "请目标读者复述摘要中的适用条件和例外，若理解偏离原意就补回限定语。"
      ],
      "related_models": [
        "communication.pyramid-principle",
        "communication.feynman-technique"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 224,
        "label": "编码与压缩"
      }
    },
    {
      "id": "information.surprisal",
      "name": "信息即意外",
      "discipline": "信息论",
      "description": "信息量=惊讶程度；完全可预期的话不含信息，意外越大信息越多、但也越难被相信",
      "applicable_scenarios": [
        "在复盘会上突出实测与预期差距最大的结果",
        "用反直觉案例引出课堂讨论"
      ],
      "questions": [
        "这条信息里真正'意外'的部分是什么？若每句对方都能预判，我的信息量就是零——核心意外点提炼出来了吗？它意外到让人不信了吗？"
      ],
      "limitations": [
        "先记录受众原来的预期，再核验意外结果的来源，避免把惊讶程度当作可信度。"
      ],
      "related_models": [
        "neuroscience.predictive-processing",
        "statistics.bayesian-updating"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 226,
        "label": "信息即意外"
      }
    },
    {
      "id": "information.channel-capacity",
      "name": "信道容量",
      "discipline": "信息论",
      "description": "任何信道都有传输上限，超载必然丢包失真；对方的时间与注意力是硬约束",
      "applicable_scenarios": [
        "安排短会中必须当场决定的议题",
        "拆分新员工首日需要掌握的操作步骤"
      ],
      "questions": [
        "这条信道（对方的时间、注意力、会议时长、带宽）容量还剩多少？我要传的信息超载了吗——该压缩信息，还是换更宽的信道？"
      ],
      "limitations": [
        "用复述或实际操作检查接收效果，不能从讲完的页数推断对方理解了多少。"
      ],
      "related_models": [
        "information.coding-and-compression",
        "communication.elevator-pitch"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 228,
        "label": "信道容量"
      }
    },
    {
      "id": "neuroscience.triune-brain",
      "name": "三重大脑",
      "discipline": "脑科学",
      "description": "爬行脑（本能、生存反射）、哺乳脑（情绪、边缘系统）、理性脑（新皮层）依次演化叠装；情绪与本能的优先级高于理性，理智常被\"劫持\"",
      "applicable_scenarios": [
        "在争执升级时判断是否暂缓讨论方案",
        "安排投诉沟通中倾听与解释的先后顺序"
      ],
      "questions": [
        "当事人此刻被哪层大脑驱动？我在用理性论证回应一个情绪/生存层面的反应吗？要改变行为，是否该先安抚情绪脑再谈道理？"
      ],
      "limitations": [
        "仅作区分情绪与推理需求的比喻，勿据此推断脑区活动或给当事人贴标签。"
      ],
      "related_models": [
        "cognition.dual-process-thinking",
        "praxis.map-is-not-the-territory"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 249,
        "label": "三重大脑"
      }
    },
    {
      "id": "neuroscience.neuroplasticity",
      "name": "神经可塑性",
      "discipline": "脑科学",
      "description": "大脑终身可塑，\"一起放电的神经元连在一起\"（赫布定律）；重复的行为与思维会物理性重塑神经通路",
      "applicable_scenarios": [
        "用分段练习纠正长期形成的打字指法",
        "为外语发音训练安排重复练习和回听"
      ],
      "questions": [
        "这个习惯/能力对应的回路被重复激活了多少次？想弱化旧回路，是在强行压制，还是在用新回路替代（替代比戒断有效）？"
      ],
      "limitations": [
        "用隔一段时间后的独立表现检验学习效果，练习次数本身不能证明神经通路改变。"
      ],
      "related_models": [
        "neuroscience.deliberate-practice",
        "physiology.use-and-disuse"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 251,
        "label": "神经可塑性"
      }
    },
    {
      "id": "neuroscience.dopamine-reward-circuit",
      "name": "多巴胺奖赏回路",
      "discipline": "脑科学",
      "description": "多巴胺驱动\"想要\"而非\"喜欢\"，由预期奖励与不确定性激发（变动比率强化最成瘾）；习惯=触发→行为→奖励的回路",
      "applicable_scenarios": [
        "追踪睡前反复刷新消息的触发点",
        "评估关闭随机推送后查看手机的次数"
      ],
      "questions": [
        "这个行为背后的奖赏回路是什么（触发点、行为、即时奖励）？产品/机制是否在用间歇性不确定奖励制造沉迷？戒断方案是砍回路还是换奖励？"
      ],
      "limitations": [
        "分别记录想点开的冲动和使用后的满足感，不能仅凭点击次数推断多巴胺水平。"
      ],
      "related_models": [
        "self-management.habit-loop",
        "psychology.self-determination-theory"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 253,
        "label": "多巴胺奖赏回路"
      }
    },
    {
      "id": "neuroscience.peak-end-rule",
      "name": "峰终定律",
      "discipline": "脑科学",
      "description": "人对一段体验的记忆≈峰值时刻与结束时刻的平均，过程时长几乎被忽略",
      "applicable_scenarios": [
        "复盘一次售后服务中最难忘的环节",
        "设计课程收尾并回访学员记住的内容"
      ],
      "questions": [
        "这段体验（服务、旅行、会议、课程）的情绪峰值和结尾分别是什么？资源该砸在制造一个高峰+一个好结尾，还是均匀铺开？现在的结尾是否草草收场？"
      ],
      "limitations": [
        "将事后回忆与过程记录对照，结尾的好评不能抵消长时间等待造成的损失。"
      ],
      "related_models": [
        "cognition.availability-heuristic",
        "communication.story-arc"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 255,
        "label": "峰终定律"
      }
    },
    {
      "id": "neuroscience.deliberate-practice",
      "name": "刻意练习",
      "discipline": "脑科学",
      "description": "有效练习=明确目标+走出舒适区+即时反馈+高度专注+专攻薄弱环节；单纯重复一万次只是熟练地固化错误",
      "applicable_scenarios": [
        "针对演讲中反复卡顿的转场做录像复练",
        "从编程错题中挑出边界条件单独训练"
      ],
      "questions": [
        "当前练习是在舒适区重复还是在学习区拉伸？反馈是否即时且具体？训练内容瞄准的是最弱的子技能，还是最顺手的部分？"
      ],
      "limitations": [
        "先确定可观察的错误和反馈标准，再用陌生任务检验进步，避免只练熟原题。"
      ],
      "related_models": [
        "engineering.modularity",
        "self-management.after-action-review"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 257,
        "label": "刻意练习"
      }
    },
    {
      "id": "neuroscience.flow",
      "name": "心流",
      "discipline": "脑科学",
      "description": "挑战略高于技能（约4%法则）+明确目标+即时反馈时，进入全神贯注的最优体验，产出与幸福感双高",
      "applicable_scenarios": [
        "为练琴者挑选难度合适的曲段",
        "给长时间写作设置阶段目标和反馈点"
      ],
      "questions": [
        "当前任务的挑战-技能匹配落在哪区——太难焦虑、太易无聊、还是恰在心流通道？能否调难度或提技能，把人推回通道内？"
      ],
      "limitations": [
        "根据分心、挫败和完成情况逐步调难度，避免用固定百分比推算个人最佳挑战。"
      ],
      "related_models": [
        "psychology.self-determination-theory",
        "self-management.energy-management"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 259,
        "label": "心流"
      }
    },
    {
      "id": "neuroscience.predictive-processing",
      "name": "大脑是预测机器",
      "discipline": "脑科学",
      "description": "大脑不断预测输入、用预测误差修正模型；惊讶=预测误差=学习的原料，完全在预料之中的输入几乎不被加工",
      "applicable_scenarios": [
        "让学生先预测实验结果再解释偏差",
        "用用户点击前的预期排查界面误操作"
      ],
      "questions": [
        "什么会让人真正记住——重复还是意外？我的教学/沟通/内容制造并利用'预测误差'了吗？还是全在对方的预测之内、左耳进右耳出？"
      ],
      "limitations": [
        "提前记录预测并在揭示结果后追问原因，只制造意外无法证明对方修正了理解。"
      ],
      "related_models": [
        "information.surprisal",
        "statistics.bayesian-updating"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 261,
        "label": "大脑是预测机器"
      }
    },
    {
      "id": "physiology.homeostasis",
      "name": "内稳态",
      "discipline": "生理学",
      "description": "机体通过负反馈把核心指标（体温、血糖、pH）维持在狭窄区间；扰动会被系统自动拉回，改变需要持续超阈值的刺激",
      "applicable_scenarios": [
        "观察日常活动结束后心率如何回落",
        "比较不同环境温度下出汗与体温变化"
      ],
      "questions": [
        "这个'体质/状态'是不是一个内稳态设定点？单次干预为何总被弹回（节食反弹）？移动设定点需要多大幅度、多持久的刺激？"
      ],
      "limitations": [
        "记录扰动前后的变化过程，单次测量不足以推断个人调节范围或诊断异常。"
      ],
      "related_models": [
        "systems.feedback-loops",
        "systems.time-delays"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 282,
        "label": "内稳态"
      }
    },
    {
      "id": "physiology.supercompensation",
      "name": "应激与超量恢复",
      "discipline": "生理学",
      "description": "适度压力造成微小损伤，充分恢复后机能超过原有水平（健身、免疫、心理韧性同此理）；只有压力没有恢复=损耗，没有压力=萎缩",
      "applicable_scenarios": [
        "安排跑步训练中高强度日和休息日",
        "复盘连续训练后成绩下降与疲劳的关系"
      ],
      "questions": [
        "当前的压力-恢复配比健康吗？剂量落在'超量恢复区'还是'崩溃区'或'无效区'？恢复时间给够了吗——增长发生在恢复期，而非压力期？"
      ],
      "limitations": [
        "若疲劳持续且表现下降，先暂停加量并评估恢复，勿把每次疲劳都视作进步前兆。"
      ],
      "related_models": [
        "systems.time-delays",
        "self-management.energy-management"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 284,
        "label": "应激与超量恢复"
      }
    },
    {
      "id": "physiology.circadian-rhythm",
      "name": "昼夜节律",
      "discipline": "生理学",
      "description": "生物钟调控激素、体温、认知与代谢的24小时周期；顺应节律事半功倍，熬夜与倒班的代价是全身系统的长期错位",
      "applicable_scenarios": [
        "比较早晚写作时的专注程度",
        "评估轮班调整前后的清醒程度与差错记录"
      ],
      "questions": [
        "关键任务（决策、创造、运动）是否排在个人节律的峰值时段？当前的透支方案是否在借昼夜节律的高利贷——利息何时显现？"
      ],
      "limitations": [
        "比较不同时段时同步记录睡眠时长和任务难度，避免把缺觉影响归为个人节律。"
      ],
      "related_models": [
        "functions.variable-isolation",
        "self-management.energy-management"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 286,
        "label": "昼夜节律"
      }
    },
    {
      "id": "physiology.use-and-disuse",
      "name": "用进废退",
      "discipline": "生理学",
      "description": "器官与能力遵循\"用则强化、不用则退化\"（肌肉、骨密度、认知、语言）；维持需要持续的最小剂量刺激",
      "applicable_scenarios": [
        "评估停练后原有运动技能的保留程度",
        "为不常使用的外语口语安排维持练习"
      ],
      "questions": [
        "这项能力/资产多久没用了，正以什么速率退化？维持它的最小有效剂量是多少？哪些'暂时搁置'其实是永久退化的开始？"
      ],
      "limitations": [
        "用相同任务复测保持程度，再调整练习间隔，避免把一次生疏当成永久退化。"
      ],
      "related_models": [
        "neuroscience.neuroplasticity",
        "functions.marginal-analysis"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 288,
        "label": "用进废退"
      }
    },
    {
      "id": "physiology.hormesis",
      "name": "毒物兴奋效应",
      "discipline": "生理学",
      "description": "剂量决定毒性——低剂量有害刺激（运动、寒冷、禁食）激活修复机制反而有益，高剂量才致命；\"一点都不能碰\"的线性外推是错的",
      "applicable_scenarios": [
        "比较不同日常运动负荷下的恢复记录",
        "审查宣称低剂量刺激有益的健康报道"
      ],
      "questions": [
        "这个'有害因素'的剂量-效应曲线是什么形状？我们是在完全规避它（可能丧失低剂量收益），还是在安全剂量内利用它？规避本身的成本是什么？"
      ],
      "limitations": [
        "先核对具体刺激、剂量和适用人群的证据，切勿据此自行尝试有害物质或极端暴露。"
      ],
      "related_models": [
        "functions.extrema-and-inflection-points",
        "physiology.supercompensation"
      ],
      "source": {
        "file": "references/01-hard-sciences.md",
        "line": 290,
        "label": "毒物兴奋效应（Hormesis）"
      }
    },
    {
      "id": "cognition.dual-process-thinking",
      "name": "系统1/系统2",
      "discipline": "认知心理学",
      "description": "人脑有直觉快思考（系统1）与理性慢思考（系统2）两套机制，多数决策由系统1自动完成",
      "applicable_scenarios": [
        "面试后用工作样本复核第一印象",
        "值班时区分能按惯例处理和需复查的告警"
      ],
      "questions": [
        "这个判断是直觉自动给出的，还是经过慢思考验证的？哪个环节容易被直觉劫持？"
      ],
      "limitations": [
        "慢思考也可能替直觉找理由，复核时要引入独立证据或事先约定的判据。"
      ],
      "related_models": [
        "cognition.confirmation-bias",
        "investing.munger-checklist"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 15,
        "label": "系统1/系统2"
      }
    },
    {
      "id": "cognition.anchoring",
      "name": "锚定效应",
      "discipline": "认知心理学",
      "description": "先接触的数字或信息会成为后续判断的基准点，即使它无关或荒谬",
      "applicable_scenarios": [
        "谈薪前独立估算同类岗位的薪酬区间",
        "采购议价时检验首轮报价对预算的影响"
      ],
      "questions": [
        "对方给出的第一个数字/参照物是什么？它在多大程度上扭曲了后续估值？"
      ],
      "limitations": [
        "首个报价可能包含配置或服务差异，先统一比较口径，再判断锚定造成的偏差。"
      ],
      "related_models": [
        "cognition.dual-process-thinking",
        "economics.supply-and-demand"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 16,
        "label": "锚定效应"
      }
    },
    {
      "id": "cognition.loss-aversion",
      "name": "损失厌恶",
      "discipline": "认知心理学",
      "description": "失去某物的痛苦约为得到同等之物快感的 2 倍，人对损失比对收益敏感",
      "applicable_scenarios": [
        "复盘因不愿认亏而推迟卖出的决定",
        "评估取消旧会员权益引发的反弹"
      ],
      "questions": [
        "这个方案被感知为『获得』还是『失去』？能否把成本框架改写成避免损失？"
      ],
      "limitations": [
        "先确认当事人以什么为得失基准，不能用固定倍数推算个人对损失的反应。"
      ],
      "related_models": [
        "cognition.framing-effect",
        "economics.sunk-cost"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 17,
        "label": "损失厌恶"
      }
    },
    {
      "id": "cognition.confirmation-bias",
      "name": "确认偏误",
      "discipline": "认知心理学",
      "description": "人倾向寻找、记忆支持既有观点的证据，忽视反证",
      "applicable_scenarios": [
        "检查产品访谈是否只采纳支持上线的反馈",
        "投资前列出能推翻买入理由的证据"
      ],
      "questions": [
        "我们是在寻找真相，还是在为已有结论收集证据？什么证据会推翻当前假设？"
      ],
      "limitations": [
        "主动找反例时也要核实来源和代表性，不能为了平衡意见给孤例与系统数据相同权重。"
      ],
      "related_models": [
        "modern-philosophy.falsifiability",
        "statistics.bayesian-updating"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 18,
        "label": "确认偏误"
      }
    },
    {
      "id": "cognition.availability-heuristic",
      "name": "可得性启发",
      "discipline": "认知心理学",
      "description": "越容易想起的案例被认为越常见，记忆鲜明度替代了真实概率",
      "applicable_scenarios": [
        "读到重大事故报道后重新评估出行风险",
        "用工单记录核对印象最深的投诉是否常见"
      ],
      "questions": [
        "这个风险判断是基于统计数据，还是基于最近/最轰动的案例？"
      ],
      "limitations": [
        "若近期事件伴随风险条件变化，应查同等条件下的发生率，不能直接套用历史均值。"
      ],
      "related_models": [
        "statistics.base-rate",
        "information.signal-to-noise-ratio"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 19,
        "label": "可得性启发"
      }
    },
    {
      "id": "cognition.framing-effect",
      "name": "框架效应",
      "discipline": "认知心理学",
      "description": "同一事实用不同方式表述（收益/损失、存活率/死亡率）会导致不同选择",
      "applicable_scenarios": [
        "对照成功率与失败率两种项目汇报",
        "测试强调节省金额或额外支出的定价文案"
      ],
      "questions": [
        "换一种表述方式，受众的决策会反转吗？当前框架是谁设定的、利于谁？"
      ],
      "limitations": [
        "先核对分母、时间范围和实际得失是否相同，否则无法把选择变化归因于措辞。"
      ],
      "related_models": [
        "cognition.loss-aversion",
        "functions.variable-isolation"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 20,
        "label": "框架效应"
      }
    },
    {
      "id": "cognition.endowment-effect",
      "name": "禀赋效应",
      "discipline": "认知心理学",
      "description": "人一旦拥有某物就会高估其价值，『我的』比『同样的』更值钱",
      "applicable_scenarios": [
        "比较旧车出售底价与自己愿为同款车支付的价格",
        "检查团队是否高估自建工具的价值"
      ],
      "questions": [
        "用户不愿放弃现状，是因为现状真的好，还是仅仅因为『已经拥有』？"
      ],
      "limitations": [
        "先扣除迁移成本和专属用途带来的真实价值，再看持有者与买方的估值差距。"
      ],
      "related_models": [
        "cognition.loss-aversion",
        "history.path-dependence"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 21,
        "label": "禀赋效应"
      }
    },
    {
      "id": "cognition.peak-end-rule",
      "name": "峰终定律",
      "discipline": "认知心理学",
      "description": "人对一段体验的记忆取决于峰值时刻与结束时刻，而非全程平均",
      "applicable_scenarios": [
        "追踪售后结案方式对事后评价的影响",
        "对照旅行日记与返程后最常提起的片段"
      ],
      "questions": [
        "这段体验的峰值和结尾设计在哪里？用户记住的会是哪一刻？"
      ],
      "limitations": [
        "事后回忆不能替代全程记录，评估服务时仍要检查累计等待时间和反复出错的环节。"
      ],
      "related_models": [
        "neuroscience.peak-end-rule",
        "communication.story-arc"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 22,
        "label": "峰终定律"
      }
    },
    {
      "id": "networks.structural-holes",
      "name": "结构洞",
      "discipline": "社会网络学",
      "description": "两个不互通群体之间的空隙即结构洞，占据桥接位置者掌握信息差与控制权",
      "applicable_scenarios": [
        "寻找能把一线客户反馈带给研发的人",
        "为互不往来的行业社群搭建合作渠道"
      ],
      "questions": [
        "这个网络里哪些群体彼此隔绝？谁/什么位置能桥接它们并从中获益？"
      ],
      "limitations": [
        "先核实两边有互补需求且愿意交换信息，缺少直接联系本身不能证明中介有价值。"
      ],
      "related_models": [
        "networks.centrality",
        "economics.comparative-advantage"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 36,
        "label": "结构洞"
      }
    },
    {
      "id": "networks.strong-and-weak-ties",
      "name": "强弱连接",
      "discipline": "社会网络学",
      "description": "强连接提供信任与情感支持，弱连接带来异质信息与新机会（找工作多靠弱连接）",
      "applicable_scenarios": [
        "转行时向圈外熟人打听岗位线索",
        "创业组队时寻找能长期协作的伙伴"
      ],
      "questions": [
        "要解决的问题缺的是信任还是新信息？该激活强连接还是拓展弱连接？"
      ],
      "limitations": [
        "联系频率无法单独说明信任或信息新鲜度，要分别核实合作记录和消息来源。"
      ],
      "related_models": [
        "networks.density-and-redundancy",
        "practice.direct-and-indirect-experience"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 37,
        "label": "强弱连接"
      }
    },
    {
      "id": "networks.centrality",
      "name": "中心度",
      "discipline": "社会网络学",
      "description": "度中心度（连接多）、中介中心度（卡位要冲）、特征向量中心度（连接重要的人）衡量不同类型的权力",
      "applicable_scenarios": [
        "从工单转派记录中定位跨组瓶颈",
        "为新政策寻找能触达各团队负责人的传达者"
      ],
      "questions": [
        "网络中真正的关键节点是谁？他的权力来自连接数量、卡位还是连接对象的质量？"
      ],
      "limitations": [
        "先定义连线代表咨询、审批还是转发，不能用通讯录人数直接推断决策权。"
      ],
      "related_models": [
        "networks.structural-holes",
        "systems.boundaries"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 38,
        "label": "中心度"
      }
    },
    {
      "id": "networks.small-world-effect",
      "name": "小世界效应",
      "discipline": "社会网络学",
      "description": "任何两个人之间平均只需约 6 步即可连接，短路径让信息与病毒传播极快",
      "applicable_scenarios": [
        "通过共同联系人安排专家引荐",
        "追踪消息从一个分部传到另一个分部的路径"
      ],
      "questions": [
        "从这个起点出发，几步能触达目标人群？最短传播路径经过哪些超级节点？"
      ],
      "limitations": [
        "最短路径上的人未必愿意转介，要核实每一环的可达性，不能用平均步数承诺触达。"
      ],
      "related_models": [
        "networks.strong-and-weak-ties",
        "systems.time-delays"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 39,
        "label": "小世界效应"
      }
    },
    {
      "id": "networks.tipping-point-rules",
      "name": "传播三法则",
      "discipline": "社会网络学",
      "description": "个别人物法则（关键人）、附着力法则（信息粘性）、环境威力法则（情境触发）共同决定能否引爆",
      "applicable_scenarios": [
        "排查社群活动邀请在哪一环停止转发",
        "为公益倡议测试发起人、口号和发布时机"
      ],
      "questions": [
        "这次传播失败，是缺关键人物、信息不够粘，还是环境时机没到？"
      ],
      "limitations": [
        "若传播者、文案和时间同时变化，单次传播量无法区分三者贡献，应分开测试。"
      ],
      "related_models": [
        "networks.centrality",
        "marketing.aarrr-funnel"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 40,
        "label": "传播三法则"
      }
    },
    {
      "id": "networks.density-and-redundancy",
      "name": "网络密度与冗余",
      "discipline": "社会网络学",
      "description": "高密度网络信任强但信息同质化，低密度网络信息新但协作难",
      "applicable_scenarios": [
        "检查投资交流群的多条消息是否同源",
        "判断跨部门项目是否缺少日常协作联系"
      ],
      "questions": [
        "这个团队的网络是过度封闭形成回音室，还是过度松散导致信任不足？"
      ],
      "limitations": [
        "高密度团队也可能拥有多元的外部信源，判断信息重复程度要追溯原始出处。"
      ],
      "related_models": [
        "networks.structural-holes",
        "information.redundancy"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 41,
        "label": "网络密度与冗余"
      }
    },
    {
      "id": "finance.risk-return-tradeoff",
      "name": "风险收益对称",
      "discipline": "金融学",
      "description": "预期收益是对承担风险的补偿，不存在免费的午餐，高收益必然对应高风险",
      "applicable_scenarios": [
        "核查高息理财产品由谁承担违约损失",
        "比较不同担保条件下的债券收益率"
      ],
      "questions": [
        "这个『低风险高回报』的机会，隐藏的风险被转移到谁身上了？"
      ],
      "limitations": [
        "承担更多风险未必能获得补偿，比较预期收益时要计入违约概率和违约后的回收金额。"
      ],
      "related_models": [
        "statistics.expected-value",
        "finance.liquidity"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 55,
        "label": "风险收益对称"
      }
    },
    {
      "id": "finance.leverage",
      "name": "杠杆",
      "discipline": "金融学",
      "description": "用少量本金撬动大额资本，同时放大收益与亏损，是加速器而非发动机",
      "applicable_scenarios": [
        "测算融资买入后触发追加保证金的跌幅",
        "评估举债扩产后销量下滑对股东权益的冲击"
      ],
      "questions": [
        "当前杠杆倍数下，多大的反向波动会导致爆仓/断裂？最坏情形能否承受？"
      ],
      "limitations": [
        "只看负债倍数会漏掉中途被迫卖出的风险，还要核对利息、还款日和担保条款。"
      ],
      "related_models": [
        "accounting.accounting-equation",
        "finance.maturity-mismatch"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 56,
        "label": "杠杆"
      }
    },
    {
      "id": "finance.liquidity",
      "name": "流动性",
      "discipline": "金融学",
      "description": "资产能多快以合理价格变现；流动性溢价平时被忽视，危机时流动性瞬间消失",
      "applicable_scenarios": [
        "核对家庭应急资产能否在付款日前到账",
        "估算企业急售库存时需要接受的折价"
      ],
      "questions": [
        "这笔资产在急需变现时打几折能卖出？现金流能否撑过流动性枯竭期？"
      ],
      "limitations": [
        "日常小额成交价不能代表紧急大额变现价格，应按所需数量核实买盘和到账时间。"
      ],
      "related_models": [
        "finance.maturity-mismatch",
        "accounting.cash-flow"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 57,
        "label": "流动性"
      }
    },
    {
      "id": "finance.time-value-and-discounting",
      "name": "时间价值与贴现",
      "discipline": "金融学",
      "description": "未来的钱不如今天的钱值钱，用贴现率把未来现金流折算为现值",
      "applicable_scenarios": [
        "比较一次性收款与分期收款的现值",
        "评估回款周期不同的设备投资方案"
      ],
      "questions": [
        "把未来承诺的收益按合理贴现率折回今天还值多少？贴现率假设是否激进？"
      ],
      "limitations": [
        "现金流和贴现率要统一计息周期与通胀口径，并检查贴现率变化是否会颠倒方案排序。"
      ],
      "related_models": [
        "functions.exponential-growth-and-compounding",
        "economics.opportunity-cost"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 58,
        "label": "时间价值与贴现"
      }
    },
    {
      "id": "finance.cycles",
      "name": "周期",
      "discipline": "金融学",
      "description": "信贷、库存、资本开支等力量使经济呈周期波动，繁荣孕育萧条，反之亦然",
      "applicable_scenarios": [
        "结合库存和新订单判断是否扩产",
        "在信贷收紧时重估下一轮融资难度"
      ],
      "questions": [
        "当前处于周期的哪个位置？哪些信号表明趋势即将反转而非延续？"
      ],
      "limitations": [
        "历史周期长度不能用来推算本轮拐点，应核对库存、信贷与需求信号是否一致。"
      ],
      "related_models": [
        "systems.time-delays",
        "history.historical-cycles"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 59,
        "label": "周期"
      }
    },
    {
      "id": "finance.reflexivity",
      "name": "反身性",
      "discipline": "金融学",
      "description": "参与者的认知会改变市场基本面，基本面又反过来强化认知，形成自我实现/自我毁灭循环",
      "applicable_scenarios": [
        "分析股价上涨如何通过增发融资影响经营",
        "追踪抵押物降价、信贷收缩与被迫抛售的连锁反应"
      ],
      "questions": [
        "当前的上涨/下跌是否正在改变基本面本身？反馈回路在自我加强还是趋于衰竭？"
      ],
      "limitations": [
        "价格与预期同向变化还不足以确认反馈回路，要查到融资或交易行为改变基本面的证据。"
      ],
      "related_models": [
        "systems.feedback-loops",
        "statistics.correlation-and-causation"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 60,
        "label": "反身性"
      }
    },
    {
      "id": "finance.maturity-mismatch",
      "name": "期限错配",
      "discipline": "金融学",
      "description": "用短期负债支持长期资产是金融脆弱性的经典来源",
      "applicable_scenarios": [
        "排查用短期贷款建设长期项目的续贷风险",
        "核对基金赎回安排与底层资产回款日期"
      ],
      "questions": [
        "这个主体的资金来源与用途在期限上匹配吗？短钱长用的断裂点在哪？"
      ],
      "limitations": [
        "平均期限会掩盖集中到期的缺口，应按期列出现金收支并测算无法续借时的余额。"
      ],
      "related_models": [
        "finance.liquidity",
        "accounting.cash-flow"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 61,
        "label": "期限错配"
      }
    },
    {
      "id": "psychology.maslow-hierarchy-of-needs",
      "name": "马斯洛需求层次",
      "discipline": "心理学",
      "description": "需求从生理、安全、归属、尊重到自我实现逐级上升，低层未满足时高层动机难以激活",
      "applicable_scenarios": [
        "访谈新员工对工作稳定性和团队归属的需求",
        "判断社区服务应先改善安全保障还是增加社交活动"
      ],
      "questions": [
        "这个人群当前最紧迫的需求在哪一层？产品在解决低层焦虑还是高层追求？"
      ],
      "limitations": [
        "多种需求可以并存，应询问当事人此刻愿意怎样取舍，避免按固定层级替人排序。"
      ],
      "related_models": [
        "psychology.self-determination-theory",
        "anthropology.emic-and-etic"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 75,
        "label": "马斯洛需求层次"
      }
    },
    {
      "id": "psychology.self-determination-theory",
      "name": "自我决定论",
      "discipline": "心理学",
      "description": "内在动机由自主感、胜任感、归属感三要素支撑，外在奖励可能挤出内在动机",
      "applicable_scenarios": [
        "改进志愿者的任务选择与反馈方式",
        "评估取消打卡奖励后学员是否继续练习"
      ],
      "questions": [
        "这个激励机制在滋养还是破坏自主/胜任/归属？奖励停掉后行为还会持续吗？"
      ],
      "limitations": [
        "奖励结束后参与减少也可能源于时间成本，要分别询问选择空间、胜任感和同伴支持。"
      ],
      "related_models": [
        "economics.incentives",
        "psychology.flow"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 76,
        "label": "自我决定论"
      }
    },
    {
      "id": "psychology.flow",
      "name": "心流",
      "discipline": "心理学",
      "description": "挑战与能力匹配时人进入全神投入的最优体验，挑战过高则焦虑、过低则无聊",
      "applicable_scenarios": [
        "根据学员的焦虑和无聊反馈调节练习难度",
        "为熟练员工重新设计缺乏挑战的日常任务"
      ],
      "questions": [
        "任务难度与参与者能力的比值是否落在心流通道内？如何动态调节难度？"
      ],
      "limitations": [
        "长时间投入也可能源于截止压力，需结合个人体验和任务难度判断是否进入心流。"
      ],
      "related_models": [
        "neuroscience.deliberate-practice",
        "self-management.flow"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 77,
        "label": "心流"
      }
    },
    {
      "id": "psychology.cognitive-dissonance",
      "name": "认知失调",
      "discipline": "心理学",
      "description": "行为与信念冲突时人会感到不适，往往通过改变认知而非改变行为来缓解",
      "applicable_scenarios": [
        "复盘大额消费后为超支寻找理由的过程",
        "梳理团队公开承诺质量优先却反复跳过测试的原因"
      ],
      "questions": [
        "对方在用什么说辞合理化与信念矛盾的行为？让他承认事实需要多大代价？"
      ],
      "limitations": [
        "言行不一也可能来自外部约束，先还原当时的可选方案，再核对事后解释有无改变。"
      ],
      "related_models": [
        "cognition.confirmation-bias",
        "systems.structure-drives-behavior"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 78,
        "label": "认知失调"
      }
    },
    {
      "id": "psychology.defense-mechanisms",
      "name": "防御机制",
      "discipline": "心理学",
      "description": "压抑、投射、合理化、否认等无意识策略保护自我免受焦虑，但扭曲现实感知",
      "applicable_scenarios": [
        "复盘绩效面谈中突然出现的激烈反驳",
        "处理事故复盘会上相互推责的局面"
      ],
      "questions": [
        "这种激烈反应背后防御的是什么？他是在回应事实，还是在防御某种威胁感？"
      ],
      "limitations": [
        "不能凭一次反应推断无意识动机，应先核对争议事实并让当事人说明顾虑。"
      ],
      "related_models": [
        "psychology.cognitive-dissonance",
        "anthropology.perspective-taking"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 79,
        "label": "防御机制"
      }
    },
    {
      "id": "psychology.growth-mindset",
      "name": "成长型思维",
      "discipline": "心理学",
      "description": "相信能力可成长的人拥抱挑战，相信能力固定的人回避失败",
      "applicable_scenarios": [
        "帮助考试失利的学生定位可练习的薄弱环节",
        "把试用期反馈中的能力标签改成具体改进目标"
      ],
      "questions": [
        "这个组织/个人把失败解读为能力判决，还是学习反馈？"
      ],
      "limitations": [
        "不能把停滞都归因于心态，增加练习量前要检查方法、反馈质量和可用资源。"
      ],
      "related_models": [
        "neuroscience.deliberate-practice",
        "self-management.after-action-review"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 80,
        "label": "成长型思维"
      }
    },
    {
      "id": "communication.pyramid-principle",
      "name": "金字塔原理",
      "discipline": "语言表达",
      "description": "结论先行、以上统下、归类分组、逻辑递进，先说答案再给支撑",
      "applicable_scenarios": [
        "把项目周报改写成供主管决策的摘要",
        "按核心建议和支撑证据重组预算申请"
      ],
      "questions": [
        "核心结论能否一句话说清并放在最前？下面的论据是否相互独立、完全穷尽（MECE）？"
      ],
      "limitations": [
        "证据不足时应把结论标为暂定，并在对应论点下保留反证与待核实条件。"
      ],
      "related_models": [
        "information.coding-and-compression",
        "cognition.confirmation-bias"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 94,
        "label": "金字塔原理"
      }
    },
    {
      "id": "communication.scqa",
      "name": "SCQA框架",
      "discipline": "语言表达",
      "description": "用情境(S)-冲突(C)-疑问(Q)-回答(A)的叙事结构引出观点，制造认知张力",
      "applicable_scenarios": [
        "用交付延期引出流程改造提案",
        "从客户现有做法与新需求的冲突引出演示主题"
      ],
      "questions": [
        "听众已接受的背景是什么？打破平静的冲突是什么？他们心里自然浮现的问题是什么？"
      ],
      "limitations": [
        "听众若对背景事实尚无共识，先核对分歧，避免把预设答案藏进提问。"
      ],
      "related_models": [
        "communication.pyramid-principle",
        "contradiction.principal-and-secondary-contradictions"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 95,
        "label": "SCQA框架"
      }
    },
    {
      "id": "communication.story-arc",
      "name": "故事弧线",
      "discipline": "语言表达",
      "description": "平凡世界→遭遇挑战→低谷挣扎→转折顿悟→蜕变归来，大脑对故事结构的记忆远强于对观点的记忆",
      "applicable_scenarios": [
        "把客户从受阻到解决问题的过程写成案例",
        "在新人培训中讲述团队如何从事故中改进流程"
      ],
      "questions": [
        "要传递的观点能否装进一个『主角遇冲突并改变』的故事？情感低谷和高潮放在哪？"
      ],
      "limitations": [
        "叙事中的转折点未必是结果的成因，讲述真实案例时要保留并行因素和不确定性。"
      ],
      "related_models": [
        "cognition.peak-end-rule",
        "history.multiple-causation"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 96,
        "label": "故事弧线"
      }
    },
    {
      "id": "communication.feynman-technique",
      "name": "费曼技巧",
      "discipline": "语言表达",
      "description": "能用简单语言向外行讲明白才算真正理解；讲不清的地方就是理解的缺口",
      "applicable_scenarios": [
        "备考时尝试用日常例子向同学讲解抽象概念",
        "向非技术同事解释故障原理并回答追问"
      ],
      "questions": [
        "能否不用任何术语向一个 12 岁孩子解释这个概念？卡壳之处在哪里？"
      ],
      "limitations": [
        "类比讲得顺畅仍可能遗漏适用条件，要用一个类比失效的例子检验理解。"
      ],
      "related_models": [
        "communication.audience-adaptation",
        "practice.practice-as-the-test-of-truth"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 97,
        "label": "费曼技巧"
      }
    },
    {
      "id": "communication.elevator-pitch",
      "name": "电梯演讲",
      "discipline": "语言表达",
      "description": "30 秒内说清「为谁、解决什么、凭什么不同」，用一句话价值主张抓住注意力",
      "applicable_scenarios": [
        "在展会初次接触潜在客户时介绍产品",
        "在路演开场概括目标用户、问题和独特优势"
      ],
      "questions": [
        "如果只有 30 秒，砍掉所有铺垫后剩下的那一句话是什么？"
      ],
      "limitations": [
        "一句话主张只能帮助听众判断是否继续了解，涉及承诺时还要交代证据和适用条件。"
      ],
      "related_models": [
        "marketing.positioning",
        "information.channel-capacity"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 98,
        "label": "电梯演讲"
      }
    },
    {
      "id": "communication.audience-adaptation",
      "name": "听众适配",
      "discipline": "语言表达",
      "description": "同一内容须按听众的知识背景与利益关切重构表达",
      "applicable_scenarios": [
        "为管理层和工程师分别撰写故障通报",
        "按新手与熟练用户的知识起点改写操作指南"
      ],
      "questions": [
        "对方最关心什么、已知什么？我的表达起点应设在他认知地图的哪一点？"
      ],
      "limitations": [
        "调整术语和详略时应保持事实、风险与关键限制一致，不能按听众偏好筛掉不利信息。"
      ],
      "related_models": [
        "anthropology.perspective-taking",
        "information.channel-capacity"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 99,
        "label": "听众适配"
      }
    },
    {
      "id": "economics.supply-and-demand",
      "name": "供需",
      "discipline": "经济学",
      "description": "价格由供给与需求的交点决定，短缺与过剩都会推动价格回归均衡",
      "applicable_scenarios": [
        "排查旺季原料涨价的原因",
        "判断门店缺货时要不要扩产"
      ],
      "questions": [
        "当前价格异动背后，是需求侧变了、供给侧变了，还是两者间的传导被卡住了？"
      ],
      "limitations": [
        "仅凭涨价无法区分需求增加和供应收缩，还要核对成交量、库存和交货周期。"
      ],
      "related_models": [
        "systems.stocks-and-flows",
        "economics.marginal-analysis"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 113,
        "label": "供需"
      }
    },
    {
      "id": "economics.opportunity-cost",
      "name": "机会成本",
      "discipline": "经济学",
      "description": "任何选择的真实成本是被放弃的最佳替代选项，而非账面支出",
      "applicable_scenarios": [
        "比较全职读研与继续工作的得失",
        "在提前还贷和投资之间分配闲钱"
      ],
      "questions": [
        "把同样的时间/资金/精力投到次优选项上能得到什么？这个选择真的比它更好吗？"
      ],
      "limitations": [
        "只计入同等资源下可行的最佳替代方案的净收益，别把互斥选项的收益相加。"
      ],
      "related_models": [
        "economics.sunk-cost",
        "economics.comparative-advantage"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 114,
        "label": "机会成本"
      }
    },
    {
      "id": "economics.marginal-analysis",
      "name": "边际分析",
      "discipline": "经济学",
      "description": "决策应比较「再多一单位」的成本与收益，最优解在边际收益等于边际成本处",
      "applicable_scenarios": [
        "决定是否追加一轮广告预算",
        "测算工厂多开一个夜班是否合算"
      ],
      "questions": [
        "下一份投入带来的增量回报是多少？从哪一刻起继续投入开始不划算？"
      ],
      "limitations": [
        "新增投入一旦触发扩容或增员，就要计入整笔新增成本，不能沿用原来的平均成本。"
      ],
      "related_models": [
        "functions.marginal-analysis",
        "economics.opportunity-cost"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 115,
        "label": "边际分析"
      }
    },
    {
      "id": "economics.comparative-advantage",
      "name": "比较优势",
      "discipline": "经济学",
      "description": "即使全面落后，专注于相对劣势最小的领域并交换，双方都能获益",
      "applicable_scenarios": [
        "安排合伙人分担销售和交付",
        "决定哪些生产环节适合外包"
      ],
      "questions": [
        "各方的相对（而非绝对）优势在哪里？当前分工是否违反了比较优势？"
      ],
      "limitations": [
        "先比较各方完成同一任务放弃的其他产出，再扣除交接、运输和协调成本。"
      ],
      "related_models": [
        "economics.opportunity-cost",
        "engineering.modularity"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 116,
        "label": "比较优势"
      }
    },
    {
      "id": "economics.incentives",
      "name": "激励机制",
      "discipline": "经济学",
      "description": "人会对激励做出反应，且常以设计者意想不到的方式钻空子",
      "applicable_scenarios": [
        "设计销售提成与退货扣款规则",
        "排查客服结单加快却投诉增多的原因"
      ],
      "questions": [
        "这个制度实际奖励的行为是什么？会不会出现『指标达成、目标落空』的扭曲？"
      ],
      "limitations": [
        "指标改善可能来自挑选容易达标的任务，需抽查被拒绝或被转交的案例。"
      ],
      "related_models": [
        "systems.structure-drives-behavior",
        "psychology.self-determination-theory"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 117,
        "label": "激励机制"
      }
    },
    {
      "id": "economics.sunk-cost",
      "name": "沉没成本",
      "discipline": "经济学",
      "description": "已投入且无法收回的成本不应影响未来决策，但人常被它绑架",
      "applicable_scenarios": [
        "判断亏损项目是否继续追加投资",
        "决定是否放弃已付费的培训课程"
      ],
      "questions": [
        "如果今天从零开始还会做这个选择吗？继续投入的理由是新价值还是不甘心？"
      ],
      "limitations": [
        "只剔除已无法收回的投入，仍可退回的款项和退出时要付的违约金都要参与比较。"
      ],
      "related_models": [
        "economics.opportunity-cost",
        "cognition.loss-aversion"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 118,
        "label": "沉没成本"
      }
    },
    {
      "id": "economics.rational-choice-and-behavioral-economics",
      "name": "理性人假设与行为经济学修正",
      "discipline": "经济学",
      "description": "经典模型假设人完全理性自利，行为经济学用有限理性、双曲贴现、损失厌恶修正它",
      "applicable_scenarios": [
        "解释用户为何保留闲置订阅",
        "排查员工推迟参加储蓄计划的原因"
      ],
      "questions": [
        "按理性人假设人们应该怎么做？实际偏差在哪里、由哪种系统性偏误造成？"
      ],
      "limitations": [
        "把偏离预期的行为归因于认知偏误前，先核实当事人的信息、资金约束和切换成本。"
      ],
      "related_models": [
        "cognition.framing-effect",
        "finance.time-value-and-discounting"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 119,
        "label": "理性人假设与行为经济学修正"
      }
    },
    {
      "id": "economics.externalities",
      "name": "外部性",
      "discipline": "经济学",
      "description": "交易双方之外的第三方承担了成本或获得了收益，市场价格对此失灵",
      "applicable_scenarios": [
        "评估夜间配送对周边居民的噪声影响",
        "讨论开源工具维护费用由哪些受益方分担"
      ],
      "questions": [
        "这笔交易中谁没上桌却在买单/受益？外部性该如何内部化？"
      ],
      "limitations": [
        "先比较有无这笔交易时第三方的处境，再区分实际损害与已获补偿，避免重复计算。"
      ],
      "related_models": [
        "systems.boundaries",
        "economics.incentives"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 120,
        "label": "外部性"
      }
    },
    {
      "id": "anthropology.perspective-taking",
      "name": "他者视角",
      "discipline": "人类学",
      "description": "把陌生群体当作有自己完整逻辑的世界来理解，而非用「落后/怪异」来评判",
      "applicable_scenarios": [
        "理解异地团队为何避免在会上直接反驳",
        "了解老年用户坚持到柜台办理业务的理由"
      ],
      "questions": [
        "如果完全不带我的文化预设，这个行为在对方的意义系统里如何讲得通？"
      ],
      "limitations": [
        "代入对方处境得出的解释仍需向多位当事人核实，尤其要听取做出不同选择的成员的说法。"
      ],
      "related_models": [
        "anthropology.emic-and-etic",
        "communication.audience-adaptation"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 134,
        "label": "他者视角"
      }
    },
    {
      "id": "anthropology.participant-observation",
      "name": "田野调查/参与观察",
      "discipline": "人类学",
      "description": "长期浸入现场、与被研究者共同生活，获得问卷与访谈触达不到的真实",
      "applicable_scenarios": [
        "跟班观察护士交接时如何传递信息",
        "随店员走完退货流程并核对操作手册"
      ],
      "questions": [
        "我掌握的是对方『说的』还是『做的』？如果浸入现场一周，会推翻哪些假设？"
      ],
      "limitations": [
        "观察者在场可能改变参与者的行为，应在取得同意后分时段观察并与日常记录核对。"
      ],
      "related_models": [
        "practice.investigation-before-judgment",
        "anthropology.emic-and-etic"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 135,
        "label": "田野调查/参与观察"
      }
    },
    {
      "id": "anthropology.rituals-and-symbols",
      "name": "仪式与符号",
      "discipline": "人类学",
      "description": "群体通过重复性仪式和共享符号确认身份、凝聚认同，功能远大于表面形式",
      "applicable_scenarios": [
        "评估入职仪式能否帮助新人融入团队",
        "分析社群徽章和行话如何影响新成员参与"
      ],
      "questions": [
        "这个群体的仪式和符号在确认什么身份边界？谁在维护、谁被排除在外？"
      ],
      "limitations": [
        "仪式出席率无法单独证明认同感，需分别询问自愿参加者、被要求参加者和缺席者。"
      ],
      "related_models": [
        "networks.strong-and-weak-ties",
        "psychology.self-determination-theory"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 136,
        "label": "仪式与符号"
      }
    },
    {
      "id": "anthropology.emic-and-etic",
      "name": "主位/客位视角",
      "discipline": "人类学",
      "description": "主位（emic）是局内人自己的解释，客位（etic）是研究者的分析框架，两者需对照使用",
      "applicable_scenarios": [
        "核对平台的活跃用户定义与成员自述",
        "对照员工离职叙述与人事部门的原因分类"
      ],
      "questions": [
        "局内人自己怎么解释这件事？我的外部框架会漏掉哪些他们才知道的意义？"
      ],
      "limitations": [
        "整理访谈时要分列当事人原话与研究者分类，保留无法归类和彼此冲突的解释。"
      ],
      "related_models": [
        "anthropology.participant-observation",
        "praxis.map-is-not-the-territory"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 137,
        "label": "主位/客位视角"
      }
    },
    {
      "id": "anthropology.cultural-relativism",
      "name": "文化相对主义",
      "discipline": "人类学",
      "description": "理解先于评判，文化实践需放在其自身语境中评估，但理解不等于放弃价值立场",
      "applicable_scenarios": [
        "评估跨国团队的节庆休假安排",
        "讨论当地送礼习俗与企业合规规则的冲突"
      ],
      "questions": [
        "我是在理解差异，还是已经在用我的标准打分？理解的边界和评判的起点各在哪里？"
      ],
      "limitations": [
        "理解习俗的当地含义后，仍须单独核查参与是否自愿、谁承担损害以及适用的法律约束。"
      ],
      "related_models": [
        "anthropology.perspective-taking",
        "contradiction.particularity"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 138,
        "label": "文化相对主义"
      }
    },
    {
      "id": "marketing.positioning",
      "name": "定位",
      "discipline": "营销学",
      "description": "竞争的战场不在产品而在顾客心智，成为某个品类的第一联想即获胜",
      "applicable_scenarios": [
        "为新品牌选择顾客容易记住的卖点",
        "检验品牌改名后顾客能否在同类产品中先想到它"
      ],
      "questions": [
        "消费者想到这个品类时第一个蹦出的名字是谁？我们能在哪个细分词上做到第一联想？"
      ],
      "limitations": [
        "提示品牌名后得到的认可度会高估主动联想，应先让目标顾客在没有选项时自行说出品牌。"
      ],
      "related_models": [
        "marketing.stp",
        "cognition.availability-heuristic"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 152,
        "label": "定位（心智占位）"
      }
    },
    {
      "id": "marketing.stp",
      "name": "STP",
      "discipline": "营销学",
      "description": "市场细分(Segmentation)→目标选择(Targeting)→定位(Positioning)，先选战场再定打法",
      "applicable_scenarios": [
        "为新产品选择首批付费客户",
        "决定是否给家庭和企业用户分别设计套餐"
      ],
      "questions": [
        "按什么维度切分市场最有区分度？我们明确放弃了哪些人群、主攻哪群人？"
      ],
      "limitations": [
        "按人口特征分组后还要验证需求、支付意愿和触达渠道是否确有差异。"
      ],
      "related_models": [
        "marketing.positioning",
        "anthropology.participant-observation"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 153,
        "label": "STP"
      }
    },
    {
      "id": "marketing.marketing-mix",
      "name": "4P/4C",
      "discipline": "营销学",
      "description": "4P 从企业出发（产品/价格/渠道/推广），4C 从顾客出发（需求/成本/便利/沟通），互为镜像",
      "applicable_scenarios": [
        "比较直营与经销渠道的购置和售后成本",
        "排查降价促销后顾客仍放弃下单的原因"
      ],
      "questions": [
        "我们的产品/定价/渠道/推广，翻译成顾客的收益/代价/便利/对话后分别是什么？"
      ],
      "limitations": [
        "产品、价格、渠道和推广同时调整后，很难归因于某一项，应分批试验并记录顾客反馈。"
      ],
      "related_models": [
        "marketing.stp",
        "functions.variable-isolation"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 154,
        "label": "4P/4C"
      }
    },
    {
      "id": "marketing.aarrr-funnel",
      "name": "AARRR增长漏斗",
      "discipline": "营销学",
      "description": "获客(Acquisition)→激活(Activation)→留存(Retention)→收益(Revenue)→推荐(Referral)，逐层诊断漏点",
      "applicable_scenarios": [
        "定位新用户从注册到首次付费的流失环节",
        "比较拉新和老用户留存的预算回报"
      ],
      "questions": [
        "漏斗哪一层转化率最低？把资源从获客移到留存/推荐，总账是否更划算？"
      ],
      "limitations": [
        "跨渠道比较转化率前，应按注册时间分组并统一观察期，避免把尚未到续费日的用户算作流失。"
      ],
      "related_models": [
        "statistics.simpsons-paradox",
        "economics.marginal-analysis"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 155,
        "label": "AARRR增长漏斗"
      }
    },
    {
      "id": "marketing.pain-aspiration-and-gratification",
      "name": "痛点-痒点-爽点",
      "discipline": "营销学",
      "description": "痛点是恐惧（必须解决）、痒点是渴望（理想自我）、爽点是即时满足（立刻爽）",
      "applicable_scenarios": [
        "区分健身课程用户的健康担忧与形象期待",
        "测试学习工具的即时反馈能否促成复购"
      ],
      "questions": [
        "产品打中的是痛点的恐惧、痒点的向往，还是爽点的即时反馈？与竞品是否打在同一点上？"
      ],
      "limitations": [
        "同一用户可能同时有多种动机，需用取舍测试和真实付费行为核实哪一种影响购买。"
      ],
      "related_models": [
        "neuroscience.dopamine-reward-circuit",
        "psychology.maslow-hierarchy-of-needs"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 156,
        "label": "痛点-痒点-爽点"
      }
    },
    {
      "id": "marketing.category-creation",
      "name": "品类创新",
      "discipline": "营销学",
      "description": "与其在旧品类争份额，不如开创新品类并定义它，新品类的开创者天然是头部",
      "applicable_scenarios": [
        "决定跨品类产品应沿用旧名称还是另起新名",
        "验证顾客是否会用新品类词搜索和比较产品"
      ],
      "questions": [
        "能否重新定义一个品类词并占据它，而不是在旧品类里做『更好』的第 N 名？"
      ],
      "limitations": [
        "命名新颖不代表需求独立，须验证顾客会在什么场景替换原有方案并为此付费。"
      ],
      "related_models": [
        "marketing.positioning",
        "engineering.mvp-iteration"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 157,
        "label": "品类创新"
      }
    },
    {
      "id": "history.longue-duree",
      "name": "长时段视角",
      "discipline": "历史学",
      "description": "区分事件（短时段）、局势（中时段）、结构（长时段），慢变量决定快变量的舞台",
      "applicable_scenarios": [
        "区分楼市短期波动与人口迁移趋势",
        "评估交通设施变化对城市商业中心的长期影响"
      ],
      "questions": [
        "眼前的热点是事件层的噪音，还是结构层的位移？哪些慢变量正在悄悄改写规则？"
      ],
      "limitations": [
        "跨年代比较趋势前需核对行政边界、统计定义和资料覆盖范围是否发生变化。"
      ],
      "related_models": [
        "systems.time-delays",
        "history.multiple-causation"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 171,
        "label": "长时段视角"
      }
    },
    {
      "id": "history.historical-cycles",
      "name": "历史周期",
      "discipline": "历史学",
      "description": "治乱兴衰、帝国起落、技术革命呈现可辨识的节奏，历史不重复但押韵",
      "applicable_scenarios": [
        "比较两轮技术投资热潮的融资条件",
        "复盘不同年代行业扩张与产能出清的过程"
      ],
      "questions": [
        "当前局面与历史上哪个阶段押韵？相似处的驱动力与不同处的约束各是什么？"
      ],
      "limitations": [
        "用历史类比前要核对制度、技术和资金约束，不能按上轮持续年数推算本轮拐点。"
      ],
      "related_models": [
        "finance.cycles",
        "cognition.confirmation-bias"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 172,
        "label": "历史周期"
      }
    },
    {
      "id": "history.path-dependence",
      "name": "路径依赖",
      "discipline": "历史学",
      "description": "早期偶然选择通过自我强化锁定后续演化方向，切换成本随时间递增",
      "applicable_scenarios": [
        "评估旧软件系统的迁移阻力",
        "追溯行业标准为何在替代方案出现后仍被沿用"
      ],
      "questions": [
        "今天的格局是当下最优解，还是被历史偶然锁定的结果？解锁需要多大代价？"
      ],
      "limitations": [
        "要找出兼容性、技能积累等持续强化旧方案的机制，单凭沿用时间长无法证明锁定。"
      ],
      "related_models": [
        "systems.feedback-loops",
        "economics.sunk-cost"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 173,
        "label": "路径依赖"
      }
    },
    {
      "id": "history.whig-history-critique",
      "name": "辉格史观批判",
      "discipline": "历史学",
      "description": "以今天的价值观剪裁历史、把历史写成通向今天的必然进步，是危险的倒放电影",
      "applicable_scenarios": [
        "复盘创业团队早期放弃的技术路线",
        "评估改革初期决策者当时可选的政策方案"
      ],
      "questions": [
        "我是不是在拿结果倒推必然性？当事人当时面对的真实选项和不确定性是什么？"
      ],
      "limitations": [
        "还原当时的选择时应优先查阅同期材料，把事后才知道的结果和当时可得的信息分开。"
      ],
      "related_models": [
        "statistics.survivorship-bias",
        "history.path-dependence"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 174,
        "label": "辉格史观批判"
      }
    },
    {
      "id": "history.structure-and-agency",
      "name": "结构与个人",
      "discipline": "历史学",
      "description": "大势（结构）约束个人选择，关键个人在转折点上也能撬动结构",
      "applicable_scenarios": [
        "评估换帅对企业扭亏的贡献",
        "分析关键人物如何影响改革的推进时机"
      ],
      "questions": [
        "这个结果是结构趋势的必然，还是关键人物的偶然？换个时点的同一个人还能成事吗？"
      ],
      "limitations": [
        "领导更替与业绩改善同时发生时，需对照同期同行表现并追踪具体决策的影响。"
      ],
      "related_models": [
        "systems.structure-drives-behavior",
        "history.multiple-causation"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 175,
        "label": "结构与个人"
      }
    },
    {
      "id": "history.multiple-causation",
      "name": "多重因果",
      "discipline": "历史学",
      "description": "历史结果由长因、短因、导火索叠加而成，单一归因必然失真",
      "applicable_scenarios": [
        "追溯供应链中断的长期隐患与直接诱因",
        "梳理一家老牌企业从失去市场到破产的过程"
      ],
      "questions": [
        "把成因按『深层结构-中期趋势-直接导火索』分层后，各是什么？"
      ],
      "limitations": [
        "按时间排列事件后还要逐项核查作用机制，避免把先后发生的所有事件都列为原因。"
      ],
      "related_models": [
        "statistics.correlation-and-causation",
        "history.longue-duree"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 176,
        "label": "多重因果"
      }
    },
    {
      "id": "accounting.accounting-equation",
      "name": "资产=负债+所有者权益",
      "discipline": "会计学",
      "description": "会计恒等式，资产的每一块钱都有来源，不是欠别人的就是自己的",
      "applicable_scenarios": [
        "拆解企业扩产的资金来源",
        "比较借款购置设备与股东增资对财务结构的影响"
      ],
      "questions": [
        "这家公司的资产里多大比例是借来的？扩张靠内生积累还是外部输血？"
      ],
      "limitations": [
        "恒等式成立无法证明资产可按账面价值变现，还要核查资产质量和负债到期日。"
      ],
      "related_models": [
        "finance.leverage",
        "accounting.financial-statement-linkages"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 190,
        "label": "资产=负债+所有者权益"
      }
    },
    {
      "id": "accounting.financial-statement-linkages",
      "name": "三张表联动",
      "discipline": "会计学",
      "description": "资产负债表是时点快照、利润表是期间成绩、现金流量表是血液流动，三者勾稽互证",
      "applicable_scenarios": [
        "核查利润增长但经营现金流下降的原因",
        "追踪新建厂房的资金来源和后续折旧"
      ],
      "questions": [
        "利润表好看时现金流是否同步？资产扩张的资金来源在三张表里能否对得上？"
      ],
      "limitations": [
        "核对三张表前要统一报告期和合并范围，并单独标记未发生现金收付的交易。"
      ],
      "related_models": [
        "systems.stocks-and-flows",
        "accounting.accrual-vs-cash"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 191,
        "label": "三张表联动"
      }
    },
    {
      "id": "accounting.double-entry-bookkeeping",
      "name": "复式记账",
      "discipline": "会计学",
      "description": "每笔交易至少在两个账户等额记录，有借必有贷，借贷必相等",
      "applicable_scenarios": [
        "核对应收账款回款时的银行入账记录",
        "排查收到客户预付款时是否误记为收入"
      ],
      "questions": [
        "这笔『收入』对应的另一笔记在哪里？钱进了哪个口袋、又从哪里出去？"
      ],
      "limitations": [
        "借贷平衡仍可能漏记整笔交易或用错科目，需与合同、原始凭证和银行流水核对。"
      ],
      "related_models": [
        "accounting.accounting-equation",
        "accounting.accrual-vs-cash"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 192,
        "label": "复式记账"
      }
    },
    {
      "id": "accounting.cash-flow",
      "name": "现金流为王",
      "discipline": "会计学",
      "description": "利润是观点，现金流是事实；企业死于现金流断裂而非账面亏损",
      "applicable_scenarios": [
        "估算创业公司现有现金能维持几个月",
        "判断旺季备货后能否按时发薪还贷"
      ],
      "questions": [
        "经营性现金流是否为正且与利润匹配？按当前烧钱速度还能撑几个月？"
      ],
      "limitations": [
        "用月均净支出推算资金余量容易漏掉集中还款和季节性缺口，应按预计收付款日期排表。"
      ],
      "related_models": [
        "finance.maturity-mismatch",
        "accounting.financial-statement-linkages"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 193,
        "label": "现金流为王"
      }
    },
    {
      "id": "accounting.net-worth",
      "name": "净资产口径",
      "discipline": "会计学",
      "description": "估值与健康状况取决于用哪个口径看资产，账面价值、重置成本、清算价值差异巨大",
      "applicable_scenarios": [
        "核算家庭扣除房贷后的净资产",
        "估算企业清算偿债后股东能收回的金额"
      ],
      "questions": [
        "这里的『值钱』用的是哪个口径？按最保守的清算口径，资产还值多少？"
      ],
      "limitations": [
        "资产和负债应按同一基准日核算，估算清算净值时还需扣除变现折价与处置费用。"
      ],
      "related_models": [
        "accounting.accounting-equation",
        "finance.liquidity"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 194,
        "label": "净资产口径"
      }
    },
    {
      "id": "accounting.accrual-vs-cash",
      "name": "权责发生制 vs 收付实现制",
      "discipline": "会计学",
      "description": "利润按权责发生制确认，现金按收付实现制流动，两者的时差是调节利润的空间",
      "applicable_scenarios": [
        "核查预收年费在各月的收入确认",
        "对照赊销订单的交付时间和实际回款日期"
      ],
      "questions": [
        "收入确认与现金到账隔了多久？应收账款/存货的异常增长是否在美化利润？"
      ],
      "limitations": [
        "收入确认早于回款并不足以认定利润虚增，应核对履约证据、合同账期和后续收款。"
      ],
      "related_models": [
        "accounting.cash-flow",
        "systems.time-delays"
      ],
      "source": {
        "file": "references/02-society-economy-business.md",
        "line": 195,
        "label": "权责发生制 vs 收付实现制"
      }
    },
    {
      "id": "ancient-philosophy.reversal",
      "name": "反者道之动",
      "discipline": "古代哲学",
      "description": "事物发展到极点必然向反面转化，循环往复是道的运动方式",
      "applicable_scenarios": [
        "判断持续降价何时会因服务缩水而流失客户",
        "识别加班开始拖慢交付的信号"
      ],
      "questions": [
        "这个趋势是否已接近极端？反转的条件和信号是什么？"
      ],
      "limitations": [
        "仅凭趋势持续时间无法判断反转时点，先找出促使趋势掉头的机制和可观察信号。"
      ],
      "related_models": [
        "contradiction.conditions-for-reversal",
        "functions.extrema-and-inflection-points"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 15,
        "label": "反者道之动（道家）"
      }
    },
    {
      "id": "ancient-philosophy.wu-wei",
      "name": "无为",
      "discipline": "古代哲学",
      "description": "不是不做事，而是不妄为——顺应事物自身规律，在最省力的节点介入",
      "applicable_scenarios": [
        "精简成熟团队的逐级审批",
        "判断社区成员之间的分歧是否需要管理员介入"
      ],
      "questions": [
        "我是在顺水推舟还是逆流硬干？哪个动作是多余的人为干预？"
      ],
      "limitations": [
        "减少干预前先约定观察指标和介入条件，风险越界时及时行动。"
      ],
      "related_models": [
        "complexity.self-organization",
        "systems.leverage-points"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 17,
        "label": "无为（道家）"
      }
    },
    {
      "id": "ancient-philosophy.strength-in-flexibility",
      "name": "柔弱胜刚强",
      "discipline": "古代哲学",
      "description": "柔弱者具有适应性、存续力和渗透力，刚强者易折",
      "applicable_scenarios": [
        "为订单波动大的工厂设计弹性排班",
        "在交期谈判中用分批交付化解僵局"
      ],
      "questions": [
        "这个系统里谁看起来弱但活得久？刚性方案会在哪个应力点断裂？"
      ],
      "limitations": [
        "先划清安全和质量底线，再决定哪些条款或流程可以随情况调整。"
      ],
      "related_models": [
        "engineering.robustness",
        "contradiction.antagonistic-and-non-antagonistic-contradictions"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 19,
        "label": "柔弱胜刚强（道家）"
      }
    },
    {
      "id": "ancient-philosophy.supreme-good-like-water",
      "name": "上善若水",
      "discipline": "古代哲学",
      "description": "水善利万物而不争，处众人之所恶；最高的策略形态是像水一样利他、居低、随形而势不可挡",
      "applicable_scenarios": [
        "新团队通过维护共用工具赢得协作机会",
        "从同行忽略的售后需求寻找市场切入点"
      ],
      "questions": [
        "我能否用成就他人而非争夺的方式达成目标？最低、最不被争抢的位置藏着什么势能？"
      ],
      "limitations": [
        "长期承担无人愿做的工作前，确认受益方的实际需求和自己能承担的成本。"
      ],
      "related_models": [
        "networks.structural-holes",
        "economics.comparative-advantage"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 21,
        "label": "上善若水（道家，补充）"
      }
    },
    {
      "id": "ancient-philosophy.doctrine-of-the-mean",
      "name": "中庸",
      "discipline": "古代哲学",
      "description": "不偏不倚、无过无不及，在具体情境中把握最恰当的度，而非简单折中",
      "applicable_scenarios": [
        "按故障损失与交付成本设定测试深度",
        "随新员工的熟练程度调整指导频率"
      ],
      "questions": [
        "两个极端各自的代价是什么？当前情境下恰到好处的『度』在哪里？"
      ],
      "limitations": [
        "分别估算做得过多和不足的代价，别直接取两个方案的平均值。"
      ],
      "related_models": [
        "engineering.constraints-and-tradeoffs",
        "economics.marginal-analysis"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 23,
        "label": "中庸（儒家）"
      }
    },
    {
      "id": "ancient-philosophy.self-cultivation",
      "name": "修齐治平",
      "discipline": "古代哲学",
      "description": "修身→齐家→治国→平天下，改变外部世界从改变自己的最近圈层开始，逐圈外推",
      "applicable_scenarios": [
        "主管先改进自己的反馈方式再推广团队规范",
        "从家庭垃圾分类试行经验出发组织社区活动"
      ],
      "questions": [
        "我想影响的圈层与我实际可控的圈层之间，隔了几层？我这一环修好了吗？"
      ],
      "limitations": [
        "把小范围经验推广到更大群体前，重新核对参与者的权限、资源和动机。"
      ],
      "related_models": [
        "ancient-philosophy.dichotomy-of-control",
        "contradiction.particularity"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 25,
        "label": "修齐治平（儒家）"
      }
    },
    {
      "id": "ancient-philosophy.dichotomy-of-control",
      "name": "控制二分法",
      "discipline": "古代哲学",
      "description": "把事情分为「我能控制的」与「我不能控制的」，全部精力投入前者，对后者平静接受",
      "applicable_scenarios": [
        "等待录用结果期间安排后续求职行动",
        "供应商延期时区分可自行调整和需要协商的事项"
      ],
      "questions": [
        "这个烦恼里，哪些变量在我控制之内？我有多少情绪花在了不可控项上？"
      ],
      "limitations": [
        "对无法单方面决定的结果，仍要列出可通过沟通或协作影响的环节。"
      ],
      "related_models": [
        "ancient-philosophy.negative-visualization",
        "systems.leverage-points"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 27,
        "label": "控制二分法（斯多葛）"
      }
    },
    {
      "id": "ancient-philosophy.negative-visualization",
      "name": "消极想象",
      "discipline": "古代哲学",
      "description": "预先在想象中经历最坏结果（premeditatio malorum），以消解恐惧、校准珍惜、预置预案",
      "applicable_scenarios": [
        "辞职前推演求职周期超出预期时的生活安排",
        "重要演示前预演设备失灵时的替代方案"
      ],
      "questions": [
        "最坏情况具体长什么样？我能否承受？哪个预案现在就该准备？"
      ],
      "limitations": [
        "把最坏情形转成应对步骤和启动条件后停止推演，避免反复想象损失加重焦虑。"
      ],
      "related_models": [
        "engineering.failure-mode-analysis",
        "engineering.redundancy"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 29,
        "label": "消极想象（斯多葛，补充）"
      }
    },
    {
      "id": "ancient-philosophy.impermanence",
      "name": "无常",
      "discipline": "古代哲学",
      "description": "一切现象皆处于生灭变化之中，没有任何状态会永恒持续",
      "applicable_scenarios": [
        "旺季扩招前检查需求能否延续",
        "连续求职受挫后重新审视岗位供给的变化"
      ],
      "questions": [
        "我是否把当前的顺境/逆境当成了常态？哪些前提正在悄悄变化？"
      ],
      "limitations": [
        "承认现状会变化并不能推断何时好转，应给等待设定复查日期。"
      ],
      "related_models": [
        "ancient-philosophy.reversal",
        "finance.cycles"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 31,
        "label": "无常（佛家）"
      }
    },
    {
      "id": "ancient-philosophy.dependent-origination",
      "name": "缘起性空",
      "discipline": "古代哲学",
      "description": "万物依因缘而生、没有独立不变的自性；任何存在都是条件网络的产物",
      "applicable_scenarios": [
        "拆解门店业绩对选址、客群与店长经验的依赖",
        "评估平台补贴撤销后商家能否留住客户"
      ],
      "questions": [
        "这个结果依赖哪些条件（因缘）？抽掉哪个条件它就瓦解？"
      ],
      "limitations": [
        "列出同时存在的条件后，还需逐项检验移除它们会怎样，避免把巧合当成必要条件。"
      ],
      "related_models": [
        "systems.elements-connections-purpose",
        "statistics.correlation-and-causation"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 33,
        "label": "缘起性空（佛家）"
      }
    },
    {
      "id": "ancient-philosophy.four-noble-truths",
      "name": "四圣谛",
      "discipline": "古代哲学",
      "description": "苦（承认问题）→集（找到成因）→灭（确认可解）→道（执行路径），是一套古老的结构化问题解决框架",
      "applicable_scenarios": [
        "追查反复返工的原因并制定改进步骤",
        "梳理家庭分工冲突并约定可接受的改变"
      ],
      "questions": [
        "我是否在回避承认『苦』？成因（集）找准了吗？通往『灭』的路径拆出来了吗？"
      ],
      "limitations": [
        "先让受影响的人说明问题缓解后应有的变化，再检验解决路径是否针对真实成因。"
      ],
      "related_models": [
        "contradiction.principal-and-secondary-contradictions",
        "praxis.from-models-to-action"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 35,
        "label": "四圣谛（佛家，补充）"
      }
    },
    {
      "id": "modern-philosophy.existence-precedes-essence",
      "name": "存在先于本质",
      "discipline": "现代哲学",
      "description": "人没有预定好的「本质」，你是你一系列选择的总和；本质由行动塑造",
      "applicable_scenarios": [
        "因自认内向而犹豫是否尝试带团队",
        "转行前通过短期项目检验对自身能力的判断"
      ],
      "questions": [
        "我在用『我就是这样的人』逃避哪个本可以做的选择？下一步行动在把我塑造成什么？"
      ],
      "limitations": [
        "尝试新身份时先明确对现有合作者的承诺和交接责任。"
      ],
      "related_models": [
        "psychology.growth-mindset",
        "modern-philosophy.self-creation"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 61,
        "label": "存在先于本质（存在主义）"
      }
    },
    {
      "id": "modern-philosophy.self-creation",
      "name": "自我塑造",
      "discipline": "现代哲学",
      "description": "通过主动承担选择的全部责任来定义自己，拒绝把定义权交给环境与他人",
      "applicable_scenarios": [
        "在家人期待与个人兴趣之间选择专业",
        "决定是否接受与个人职业志向冲突的晋升"
      ],
      "questions": [
        "这个决定是我自己做的，还是默认了别人的脚本？"
      ],
      "limitations": [
        "先写下自己愿意承担的代价，避免仅为反对他人而做相反的选择。"
      ],
      "related_models": [
        "psychology.self-determination-theory",
        "economics.opportunity-cost"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 63,
        "label": "自我塑造（存在主义）"
      }
    },
    {
      "id": "modern-philosophy.absurdity-and-revolt",
      "name": "荒诞与反抗",
      "discipline": "现代哲学",
      "description": "世界本无先验意义；承认荒诞后不逃避、不自欺，以持续的反抗、自由与激情活在当下",
      "applicable_scenarios": [
        "长期项目被取消后重新选择值得继续的工作",
        "创作长期无人回应时寻找继续创作的个人理由"
      ],
      "questions": [
        "当外部意义崩塌时，支撑我继续行动的是什么？我是在反抗还是在认命？"
      ],
      "limitations": [
        "把愿意坚持的价值和当前做法分开，后者持续造成伤害时应允许改变或退出。"
      ],
      "related_models": [
        "modern-philosophy.self-creation",
        "economics.sunk-cost"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 65,
        "label": "荒诞与反抗（加缪，补充）"
      }
    },
    {
      "id": "modern-philosophy.pragmatic-theory-of-truth",
      "name": "效果即真理",
      "discipline": "现代哲学",
      "description": "一个观念的意义与价值在于它带来的实际后果；有用且经得起实践检验的才是真的",
      "applicable_scenarios": [
        "用独立上岗表现比较两套培训方法",
        "把管理理念之争转成可观察的协作结果差异"
      ],
      "questions": [
        "这个理论/方案落地后会产生什么可观察的差别？如果两种说法效果相同，争论还有意义吗？"
      ],
      "limitations": [
        "评估实际效果时同时检查长期代价和受影响群体，短期见效不能证明做法正当。"
      ],
      "related_models": [
        "practice.practice-as-the-test-of-truth",
        "economics.externalities"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 67,
        "label": "效果即真理（实用主义）"
      }
    },
    {
      "id": "modern-philosophy.back-to-the-things-themselves",
      "name": "回到事情本身",
      "discipline": "现代哲学",
      "description": "悬置先入为主的理论与立场，直接描述现象呈现的样子，从一手经验出发",
      "applicable_scenarios": [
        "观察用户在付款前停下的具体操作",
        "核对客服工单原文与管理层投诉摘要的差异"
      ],
      "questions": [
        "我看到的是事实本身，还是被概念、KPI、叙事过滤后的版本？原始数据和一线现场说了什么？"
      ],
      "limitations": [
        "先分开记录所见现象和个人解释，再用更多样本检验解释能否成立。"
      ],
      "related_models": [
        "anthropology.participant-observation",
        "practice.investigation-before-judgment"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 69,
        "label": "回到事情本身（现象学）"
      }
    },
    {
      "id": "modern-philosophy.falsifiability",
      "name": "可证伪性",
      "discipline": "现代哲学",
      "description": "一个理论科学的标志是它能被经验证伪；无法被任何观察推翻的命题不是科学命题",
      "applicable_scenarios": [
        "试销前约定哪些结果会推翻付费需求假设",
        "检查行业预测是否给出了可核对的期限和失败条件"
      ],
      "questions": [
        "什么证据出现时，我愿意承认自己错了？我的判断是否被设计成了『怎么都对』？"
      ],
      "limitations": [
        "检验概率预测要考察一组可比事件的结果，单次落空通常不足以推翻预测方法。"
      ],
      "related_models": [
        "statistics.bayesian-updating",
        "cognition.confirmation-bias"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 71,
        "label": "可证伪性（证伪主义，波普尔）"
      }
    },
    {
      "id": "modern-philosophy.paradigm-shift",
      "name": "范式与范式转移",
      "discipline": "现代哲学",
      "description": "科学在范式内做常规解题，反常积累到临界点引发范式革命；范式决定人们能提出什么问题",
      "applicable_scenarios": [
        "判断反复出现的实验异常是否要求重审理论前提",
        "新商业模式兴起时检查旧行业指标遗漏的价值来源"
      ],
      "questions": [
        "这个领域的现行范式是什么？哪些『反常』正在积累到必须换范式的程度？"
      ],
      "limitations": [
        "先排除测量错误和局部参数失准，再判断新框架能否同时解释既有事实与反复出现的异常。"
      ],
      "related_models": [
        "modern-philosophy.falsifiability",
        "praxis.map-is-not-the-territory"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 73,
        "label": "范式与范式转移（库恩，补充）"
      }
    },
    {
      "id": "investing.margin-of-safety",
      "name": "安全边际",
      "discipline": "投资大师思维模型",
      "description": "以显著低于内在价值的价格买入，为判断错误、坏运气和未知风险预留缓冲",
      "applicable_scenarios": [
        "下调盈利预期后检验买入价是否仍有折让",
        "收购门店前按保守现金流估算可接受报价"
      ],
      "questions": [
        "如果我错了20%-30%，这个决策还成立吗？我的缓冲垫有多厚？"
      ],
      "limitations": [
        "用保守估计的内在价值衡量折让，不能用相对历史高价的跌幅代替。"
      ],
      "related_models": [
        "finance.time-value-and-discounting",
        "accounting.cash-flow"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 97,
        "label": "安全边际（格雷厄姆）"
      }
    },
    {
      "id": "investing.mr-market",
      "name": "市场先生",
      "discipline": "投资大师思维模型",
      "description": "把市场波动拟人化为情绪无常的报价员——他是仆人不是向导；你利用他的情绪，不被他感染",
      "applicable_scenarios": [
        "股价因消息剧烈波动时重估经营前景",
        "收到差异悬殊的股权报价时确定谈判底价"
      ],
      "questions": [
        "当前的报价/评价反映价值，还是反映『市场先生』的情绪？我在利用波动还是被波动利用？"
      ],
      "limitations": [
        "把报价变化归因于情绪之前，先查是否出现改变现金流或偿债能力的新信息。"
      ],
      "related_models": [
        "investing.margin-of-safety",
        "information.signal-to-noise-ratio"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 99,
        "label": "市场先生（格雷厄姆，补充）"
      }
    },
    {
      "id": "investing.circle-of-competence",
      "name": "能力圈",
      "discipline": "投资大师思维模型",
      "description": "只在自己真正懂的领域下注；圈的大小不重要，清楚圈的边界才重要",
      "applicable_scenarios": [
        "投资常用品牌前检验自己能否解释其盈利来源",
        "跨行创业前划分可独立判断和需要请教的事项"
      ],
      "questions": [
        "这个问题在我的能力圈内还是圈外？我是真懂，还是只是熟悉？"
      ],
      "limitations": [
        "用能否讲清关键变量和失败条件检验理解程度，圈外领域可先小规模学习验证。"
      ],
      "related_models": [
        "communication.feynman-technique",
        "practice.direct-and-indirect-experience"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 101,
        "label": "能力圈（巴菲特）"
      }
    },
    {
      "id": "investing.economic-moat",
      "name": "护城河",
      "discipline": "投资大师思维模型",
      "description": "企业抵御竞争的结构性优势：无形资产、转换成本、网络效应、成本优势",
      "applicable_scenarios": [
        "评估客户更换软件供应商的迁移成本",
        "判断竞争对手复制低成本供应链需要哪些投入"
      ],
      "questions": [
        "这个优势是结构性的还是阶段性的？竞争对手复制它需要多大代价？"
      ],
      "limitations": [
        "仅凭市场份额或先发时间无法确认优势持久性，还要核实对手复制或绕开优势的成本。"
      ],
      "related_models": [
        "complexity.network-effects",
        "history.path-dependence"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 103,
        "label": "护城河（巴菲特）"
      }
    },
    {
      "id": "investing.second-level-thinking",
      "name": "第二层思维",
      "discipline": "投资大师思维模型",
      "description": "第一层思维看直接因果，第二层思维追问「大家都知道了会怎样」——预期已计入价格，超额收益来自与共识不同且正确的判断",
      "applicable_scenarios": [
        "财报公布前比较个人盈利预测与价格隐含预期",
        "进入热门行业前推演同行集中扩产对利润的影响"
      ],
      "questions": [
        "我的结论和共识一样吗？如果一样，机会还剩多少？共识错在哪？"
      ],
      "limitations": [
        "提出不同判断后，还要说明共识遗漏了什么，以及当前价格是否已反映这项差异。"
      ],
      "related_models": [
        "finance.reflexivity",
        "investing.contrarian-investing"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 105,
        "label": "第二层思维（霍华德·马克斯）"
      }
    },
    {
      "id": "investing.contrarian-investing",
      "name": "逆向投资",
      "discipline": "投资大师思维模型",
      "description": "最大机会出现在极度悲观时，最大风险潜伏在极度乐观时；他人恐慌时贪婪，他人贪婪时恐慌",
      "applicable_scenarios": [
        "同行业股票遭集中抛售时区分短期恐慌与永久性损失",
        "市场追捧新技术时检验估值依赖的增长假设"
      ],
      "questions": [
        "当前情绪是极端悲观还是极端乐观？价格里计入了多少恐惧/贪婪？"
      ],
      "limitations": [
        "先独立估算价格偏离价值的幅度，别仅因市场情绪极端就逆向交易。"
      ],
      "related_models": [
        "investing.second-level-thinking",
        "finance.cycles"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 107,
        "label": "逆向投资（邓普顿/马克斯）"
      }
    },
    {
      "id": "investing.long-term-compounding",
      "name": "长期主义与复利",
      "discipline": "投资大师思维模型",
      "description": "时间与再投入让微小优势指数级放大；复利的敌人是中断（重大亏损、频繁换道）",
      "applicable_scenarios": [
        "评估企业留存利润再投资的长期回报",
        "比较持续积累专业技能与频繁换行的长期收益"
      ],
      "questions": [
        "这件事做十年会累积成什么？什么会让我的复利中断？"
      ],
      "limitations": [
        "定期核对新增投入的回报，原有优势消失时应重新评估继续持有的理由。"
      ],
      "related_models": [
        "functions.exponential-growth-and-compounding",
        "economics.sunk-cost"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 109,
        "label": "长期主义与复利"
      }
    },
    {
      "id": "investing.munger-checklist",
      "name": "芒格检查清单",
      "discipline": "投资大师思维模型",
      "description": "决策前系统过一遍常见误判心理与跨学科模型清单，用流程对抗大脑的天然缺陷",
      "applicable_scenarios": [
        "并购表决前检查提案人的奖金安排与利益冲突",
        "追加投资前寻找团队因既有投入而忽略的反证"
      ],
      "questions": [
        "激励、嫉妒、确认偏误、沉没成本……这个决定里哪些心理偏差在起作用？"
      ],
      "limitations": [
        "对可能改变决定的偏差逐项记录证据和应对措施，避免勾完清单就默认风险已解除。"
      ],
      "related_models": [
        "economics.incentives",
        "cognition.confirmation-bias"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 111,
        "label": "芒格检查清单（查理·芒格）"
      }
    },
    {
      "id": "self-management.gtd",
      "name": "GTD",
      "discipline": "自我管理",
      "description": "捕获→厘清→组织→回顾→执行；把大脑从「记事情」中解放出来只做「想事情」",
      "applicable_scenarios": [
        "把分散在邮件和聊天里的承诺汇总成待办",
        "每周梳理并行项目中等待他人回复的事项"
      ],
      "questions": [
        "我脑子里还挂着多少未捕获的事？每件悬而未决之事的『下一步行动』具体是什么？"
      ],
      "limitations": [
        "回顾清单时为每个可推进的项目明确下一步动作，避免反复整理却没有执行。"
      ],
      "related_models": [
        "self-management.two-minute-rule",
        "praxis.from-models-to-action"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 135,
        "label": "GTD（戴维·艾伦）"
      }
    },
    {
      "id": "self-management.habit-loop",
      "name": "习惯回路",
      "discipline": "自我管理",
      "description": "暗示→惯常行为→奖赏；改变习惯不是消灭回路，而是保留暗示与奖赏、替换中间的惯常行为",
      "applicable_scenarios": [
        "寻找工作遇阻时替代刷手机的短暂放松方式",
        "把晚饭后收拾餐桌设为散步的固定提示"
      ],
      "questions": [
        "这个坏习惯的暗示和奖赏是什么？哪个替代行为能给同样的奖赏？"
      ],
      "limitations": [
        "先确认旧习惯带来的实际奖赏，再检验替代行为能否满足同一需求。"
      ],
      "related_models": [
        "neuroscience.dopamine-reward-circuit",
        "self-management.two-minute-rule"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 137,
        "label": "习惯回路（杜希格）"
      }
    },
    {
      "id": "self-management.backward-planning",
      "name": "目标倒推",
      "discipline": "自我管理",
      "description": "从期望的终点状态反向推导各阶段里程碑与当下该做的事",
      "applicable_scenarios": [
        "从申请截止日倒排作品集制作和评审时间",
        "从产品上线验收条件反推本周开发任务"
      ],
      "questions": [
        "三年后要的结局是什么？倒推回来，今年、本季度、本周必须完成什么？"
      ],
      "limitations": [
        "给关键依赖留出缓冲，一旦前置条件变化就重新安排里程碑。"
      ],
      "related_models": [
        "engineering.modularity",
        "systems.time-delays"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 139,
        "label": "目标倒推（以终为始）"
      }
    },
    {
      "id": "self-management.first-things-first",
      "name": "要事第一",
      "discipline": "自我管理",
      "description": "按重要/紧急分四象限，把固定时间块优先投给「重要不紧急」——它在事前消除危机",
      "applicable_scenarios": [
        "在会议密集的工作周为长期研究保留整段时间",
        "在日常故障处理之外安排预防性维护"
      ],
      "questions": [
        "我的日程是被紧急事项驱动，还是被重要事项牵引？本周给第二象限留了几块完整时间？"
      ],
      "limitations": [
        "先核实延迟处理的实际后果，紧急且损失重大的事项仍须优先处理。"
      ],
      "related_models": [
        "economics.opportunity-cost",
        "self-management.backward-planning"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 141,
        "label": "要事第一（柯维，补充）"
      }
    },
    {
      "id": "self-management.energy-management",
      "name": "精力管理",
      "discipline": "自我管理",
      "description": "管理的对象是精力而非时间；体能、情绪、注意力和意义感四个维度决定单位时间产出",
      "applicable_scenarios": [
        "根据注意力高峰调整写作与例会时段",
        "为连续高强度客户沟通安排恢复时间"
      ],
      "questions": [
        "我一天的精力高峰在何时？最难的任务排在了高峰还是低谷？"
      ],
      "limitations": [
        "休息后仍难投入时，检查情绪消耗和任务意义感，避免只靠延长睡眠解决。"
      ],
      "related_models": [
        "physiology.circadian-rhythm",
        "physiology.supercompensation"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 143,
        "label": "精力管理"
      }
    },
    {
      "id": "self-management.two-minute-rule",
      "name": "两分钟法则",
      "discipline": "自我管理",
      "description": "能在两分钟内做完的事立即做；新习惯从两分钟的微缩版开始",
      "applicable_scenarios": [
        "集中处理收件箱时顺手确认会议时间",
        "把每天阅读的起步动作缩减为读一页书"
      ],
      "questions": [
        "哪些事现在顺手就能清掉？这个新习惯能否缩到两分钟版本先跑起来？"
      ],
      "limitations": [
        "专注工作时先记下临时琐事，留到集中清理时再判断能否立即做完。"
      ],
      "related_models": [
        "self-management.gtd",
        "neuroscience.flow"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 145,
        "label": "两分钟法则"
      }
    },
    {
      "id": "self-management.flow",
      "name": "心流",
      "discipline": "自我管理",
      "description": "挑战与技能匹配、目标清晰、反馈即时时进入的最优体验状态，是深度产出的引擎",
      "applicable_scenarios": [
        "为编程练习设置难度递进且能即时测试的小目标",
        "将长篇写作拆成有明确完成标准的专注时段"
      ],
      "questions": [
        "这项任务的挑战度与我的技能匹配吗？目标和即时反馈是否明确？"
      ],
      "limitations": [
        "沉浸感无法证明工作方向正确，结束后仍要按预定标准检查产出。"
      ],
      "related_models": [
        "neuroscience.deliberate-practice",
        "psychology.flow"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 147,
        "label": "心流（契克森米哈赖，补充）"
      }
    },
    {
      "id": "self-management.after-action-review",
      "name": "复盘机制",
      "discipline": "自我管理",
      "description": "回顾目标→评估结果→分析原因→总结规律，把每次行动转化为经验资产",
      "applicable_scenarios": [
        "项目延期后逐项核对原计划与实际耗时",
        "活动结束后找出下次可重复验证的招募做法"
      ],
      "questions": [
        "预期与实际的差距是什么？哪些因素可复用、哪些必须改？下次的验证动作是什么？"
      ],
      "limitations": [
        "先还原当时可获得的信息，再区分决策质量与偶然结果，避免凭成败追责。"
      ],
      "related_models": [
        "practice.knowledge-and-action-cycle",
        "history.whig-history-critique"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 149,
        "label": "复盘机制（AAR）"
      }
    },
    {
      "id": "praxis.single-model-trap",
      "name": "单一模型陷阱",
      "discipline": "回到真实世界",
      "description": "手里只有锤子，看什么都像钉子；单一学科的模型会把复杂现实削足适履",
      "applicable_scenarios": [
        "检查员工离职分析是否只考虑了薪酬",
        "排查把销量下滑一概归因于广告投放的盲点"
      ],
      "questions": [
        "我是不是又在用最熟的那个模型套一切？换一个学科视角，问题会长成什么样？"
      ],
      "limitations": [
        "补充视角时要求它解释原模型遗漏的现象，避免堆砌结论相同的模型。"
      ],
      "related_models": [
        "cognition.confirmation-bias",
        "history.multiple-causation"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 173,
        "label": "单一模型陷阱（锤子综合征，芒格）"
      }
    },
    {
      "id": "praxis.interdisciplinary-cross-validation",
      "name": "跨学科交叉验证",
      "discipline": "回到真实世界",
      "description": "同一问题用两个以上不同学科的模型独立分析，结论相互印证才可信，相互矛盾处正是认知富矿",
      "applicable_scenarios": [
        "从现金流和家庭分工分别评估异地跳槽方案",
        "比较定价分析与用户访谈对续费下降的解释"
      ],
      "questions": [
        "经济学、心理学、系统论分别怎么看这件事？三个结论的交集与冲突点各是什么？"
      ],
      "limitations": [
        "先独立推导各自结论，再核对是否依赖同一假设或数据源，避免把重复引用当成多重证据。"
      ],
      "related_models": [
        "praxis.single-model-trap",
        "modern-philosophy.falsifiability"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 175,
        "label": "跨学科交叉验证"
      }
    },
    {
      "id": "praxis.from-models-to-action",
      "name": "从模型到行动",
      "discipline": "回到真实世界",
      "description": "模型的价值以行动改变为终点；分析必须收敛为「谁在什么时间做什么、如何验证」",
      "applicable_scenarios": [
        "为候选店址的客流实测指定负责人和截止日",
        "转行前试做一项典型任务以检验岗位匹配度"
      ],
      "questions": [
        "这套分析改变了哪个具体决策？下一步最小可验证动作是什么？"
      ],
      "limitations": [
        "执行前写明哪种结果会改变决定，避免用完成任务代替验证假设。"
      ],
      "related_models": [
        "practice.unity-of-knowledge-and-action",
        "engineering.mvp-iteration"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 177,
        "label": "从模型到行动"
      }
    },
    {
      "id": "praxis.lollapalooza-effect",
      "name": "lollapalooza效应",
      "discipline": "回到真实世界",
      "description": "多种心理偏差与模型同向叠加时产生极端非线性后果——好得离谱或坏得离谱",
      "applicable_scenarios": [
        "分析杠杆买入、价格上涨和跟风交易如何相互放大",
        "排查限时优惠、好友推荐和销量排行叠加引发的抢购"
      ],
      "questions": [
        "此刻有几个力量正指向同一方向？叠加放大后的极端情形我准备好了吗？"
      ],
      "limitations": [
        "逐项说明各因素如何相互强化，仅列出多个并存因素无法证明放大效应。"
      ],
      "related_models": [
        "systems.feedback-loops",
        "finance.reflexivity"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 179,
        "label": "lollapalooza效应（芒格，补充）"
      }
    },
    {
      "id": "praxis.map-is-not-the-territory",
      "name": "地图不是疆域",
      "discipline": "回到真实世界",
      "description": "模型是对现实的简化表征，永远不等于现实本身；当地图与疆域冲突，以疆域为准",
      "applicable_scenarios": [
        "客服满意度上升但投诉增多时核对问卷覆盖人群",
        "预测库存充足却频繁缺货时核查各门店的实际分布"
      ],
      "questions": [
        "现实里的哪个细节和我的模型对不上？我该修正现实还是修正模型？"
      ],
      "limitations": [
        "发现现场与模型冲突时先核实观测口径，再修正失效的假设，避免凭单个特例否定整个模型。"
      ],
      "related_models": [
        "modern-philosophy.back-to-the-things-themselves",
        "systems.boundaries"
      ],
      "source": {
        "file": "references/03-philosophy-and-praxis.md",
        "line": 181,
        "label": "地图不是疆域（科日布斯基，补充）"
      }
    }
  ]
}


## `references/01-hard-sciences.md`（28 KB）

# 跨学科思维模型参考 · 01 数理与硬科学

> 使用说明：本文件是 cross-disciplinary-models 技能参考库的「数理与硬科学」组，覆盖熵与热力学、系统论、工程学、函数思维、复杂性科学、概率统计、信息论、脑科学、生理学共 9 个模块。
> 当分析任务涉及系统演化与衰败、增长与衰减、不确定性决策、信息与沟通、个体行为与习惯、训练与可持续性等议题时，加载本文件查阅。
> 每个模型给出「一句话原理 + 可直接套用的提问模板」；分析时先扫描各模块的提问模板，命中即深入，不命中即跳过，避免为用模型而用模型。
> 文末附「跨模块速查」，可按问题类型反查模块。

---

## 模块1：熵与热力学

**一句话定位**：一切封闭系统都自发走向混乱——理解秩序为何昂贵、维持为何耗能，以及"续命"必须靠输入什么。

**核心模型**：

- **熵增定律**：孤立系统的熵（无序度）只增不减，混乱是默认状态，秩序是例外且需持续付出代价 → 分析时的提问：「这个系统是在封闭运行还是与外界交换？如果切断一切外部输入，它多久会退化到无序？」

- **耗散结构**：远离平衡态的开放系统可通过持续耗散能量与物质，自发涌现出更高层级的有序（城市、生命、企业皆然） → 分析时的提问：「这份有序靠哪几条'流'维持（能量流、物质流、信息流、人才流、资金流）？哪条流先断，系统就先垮？」

- **开放系统**：只有与外界交换物质、能量、信息的系统才能对抗熵增；封闭等于缓慢死亡 → 分析时的提问：「它的开放接口是什么（新人、新技术、新市场、新信息）？当前的封闭是主动保护还是惰性？保护的代价是不是慢性死亡？」

- **麦克斯韦妖（信息对抗熵增）**：思想实验中的"妖"靠获取分子速度信息做分拣，不直接做功即可降熵——信息是负熵，但获取和处理信息本身有成本 → 分析时的提问：「这个系统里谁在扮演'分拣者'（筛选机制、规则、把关人）？它靠信息还是靠蛮力维持秩序？获取关键信息的成本是否被低估？」

- **自由能**：能做有用功的是自由能而非总能量；资源总量≠可调动资源 → 分析时的提问：「账面资源里有多少是真正可支配的'自由能'（可动用现金、可投入人力、可分配时间），多少是被锁死的名义存量？」

- **不可逆性（时间之箭）**：打碎容易复原难，大量过程不可逆，修复成本远高于预防成本 → 分析时的提问：「这个动作造成的损伤可逆吗？若不可逆或修复极贵，值得用多高的前置成本去预防？」

**典型适用场景**：

- 诊断组织为何无人管理就自然走向官僚化、僵化、脏乱差。
- 评估一个系统（社区、产品、身体、生态）的长期可持续性与续命成本。
- 判断对一个衰败系统该"持续输血维持"还是"推倒重建"。

**常见误用**：

- 把"熵增"当万能标签解释一切衰败，却说不清具体是哪条流断了、哪种无序在增加。
- 忽略开放系统的存在，误信"混乱必然加剧"而放弃干预，或用蛮力对抗而不引入信息与交换。

---

## 模块2：系统论

**一句话定位**：不看零件看回路——系统的行为由要素间的连接与反馈结构决定，而非由单个要素的优劣决定。

**核心模型**：

- **要素-连接-目标**：系统三件套：看得见的要素、看不见但更要命的连接、决定整体行为的目标；换要素影响最小，换目标影响最大 → 分析时的提问：「要素有哪些？连接关系是什么？系统真正的目标是什么（由实际行为反推，而非听其宣称）？三者中动哪个会根本改变局面？」

- **正/负反馈回路**：正反馈（增强回路）滚雪球、自我强化；负反馈（调节回路）求稳定、拉向目标；系统行为是两者博弈的结果 → 分析时的提问：「主导回路是哪个？正反馈的滚雪球引擎是什么？负反馈的刹车装在哪、会不会踩得太迟？」

- **存量与流量**：存量是浴缸水位（积累量），流量是进出水龙头（变化率）；人盯流量，系统由存量决定 → 分析时的提问：「关键存量是什么（信任、技能、现金、用户、口碑）？流入流出各是多少？要改变存量，拧哪个水龙头杠杆最大？」

- **时间延迟**：行动与结果之间必有延迟；延迟导致过度反应、振荡与误判，在负反馈回路中尤其危险 → 分析时的提问：「这个决策的效果多久才显现？当前数据反映的是多久之前的动作？我们会不会因等不及而过度加码，或因没耐心而提前放弃？」

- **系统杠杆点（Meadows）**：干预点效力由弱到强：参数调节 < 缓冲器与存量结构 < 信息流 < 规则与激励 < 自组织能力 < 系统目标 < 范式（心智模式） → 分析时的提问：「我们拧的是哪一层杠杆？是不是只在调参数（加钱、加人、加KPI），而回避了改规则、改目标、改范式？」

- **系统陷阱**：经典病态结构——公地悲剧（个体理性集体毁灭）、目标侵蚀（标准悄悄滑坡）、富者愈富（正反馈垄断）、转嫁负担（治标成瘾损害治本能力）、政策阻抗（子系统目标互搏） → 分析时的提问：「这个困局对应哪种经典陷阱？大家在薅公共资源吗？标准在滑坡吗？是在用止痛药掩盖病灶吗？」

- **系统边界**：边界划在哪决定你看见什么、漏掉什么；被划到界外的"外部性"常常恰是问题根源 → 分析时的提问：「我画的系统边界把谁排除在外了？被归为'外部环境'的因素里，有没有其实应纳入系统内的关键互动方？」

- **结构决定行为**：同样的人放进不同结构会做出不同行为；归因于人品之前，先归因于结构 → 分析时的提问：「这个'人的问题'换谁来都会发生吗？如果换谁都犯错，那是结构的错——结构错在哪一环？」

**典型适用场景**：

- 分析反复出现、久治不愈的问题（减肥反弹、组织内耗、城市拥堵、越管越乱）。
- 设计干预方案时选择发力层级，避免只调参数。
- 解释"为什么换了几个人、几轮政策，问题依旧"。

**常见误用**：

- 画了一堆回路图却不指认主导回路和杠杆点，沦为装饰品。
- 忽略时间延迟，用当期数据评价远期动作，导致频繁地过度纠正。

---

## 模块3：工程学

**一句话定位**：在约束条件下用确定性方法交付可靠结果——先拆得动，再扛得住，还能复用。

**核心模型**：

- **分解与模块化**：把复杂系统拆成高内聚、低耦合的模块，接口清晰、可独立开发测试替换 → 分析时的提问：「这个大问题能否切成模块？各模块的接口是什么？哪个模块最脆弱、最该可替换？是否存在'改一处动全身'的恶性耦合？」

- **冗余设计**：关键路径必须有备份（双引擎、备胎、数据多副本）；冗余看似浪费，实为可靠性的价格 → 分析时的提问：「单点故障在哪里？它挂了是不是全链条全挂？为关键节点加备份的成本，比起故障损失是否划算？」

- **复用与标准化**：成熟方案不重复造轮子；标准件、标准流程降低成本与出错率，把创造力留给真正的创新点 → 分析时的提问：「这件事里哪些部分已有现成可靠方案可直接复用？真正需要原创的是哪10%？我们是否在重复发明一个更差的轮子？」

- **MVP与快速迭代**：先做最小可行产品验证核心假设，用真实反馈代替闭门推演，小步快跑、快速纠错 → 分析时的提问：「这个计划的核心假设是什么？验证它所需的最小版本是什么、多久能拿到真实反馈？大而全的设计里，哪些是未经验证的幻想？」

- **鲁棒性**：好系统不依赖理想条件，能在输入波动、环境恶化、操作失误下仍然工作 → 分析时的提问：「这个方案对前提假设有多敏感？假设偏了20%还成立吗？压力测试（最坏情况）下它会优雅降级还是直接崩溃？」

- **约束与权衡（没有银弹）**：工程即权衡——成本、质量、速度、范围不可兼得，任何方案先问约束 → 分析时的提问：「硬约束是什么（预算、时间、物理极限、法规）？我们宣称'全都要'的地方，实际正在牺牲哪一项？」

- **故障模式分析（FMEA）**：预先枚举一切可能的故障模式，按概率×严重度×可检测性排优先级，对高危项先行设防 → 分析时的提问：「最可能以哪几种方式失败？每种失败的概率、后果、事前可检测性如何？排第一的故障模式有预案吗？」

**典型适用场景**：

- 评估方案、计划、架构的可行性与可靠性，找单点故障。
- 设计组织流程、产品架构、应急预案。
- 判断项目该"继续打磨"还是"先上线拿反馈再说"。

**常见误用**：

- 过度工程——为想象中的需求加冗余和抽象，成本远超收益（YAGNI 原则：你不会需要它）。
- 把 MVP 当借口交付残次品：MVP 用于验证假设，不是偷工减料的遮羞布。

---

## 模块4：函数思维

**一句话定位**：把问题抽象成"输入→输出"的映射，盯住关键变量与变化率，判断身处曲线的哪一段。

**核心模型**：

- **输入-输出映射**：任何结果都可视为若干输入变量的函数；改变不了输出，就先检查输入与映射关系 → 分析时的提问：「想改变的这个输出是哪些输入的函数？各输入的权重与可控性如何？花在不可控变量上的精力是否过多？」

- **变量分离**：多变量纠缠时固定其余、单变量分析（偏导思维），先找出主变量 → 分析时的提问：「这几个纠缠变量能否分离考察？一次只动一个，哪个的边际影响最大？相关性里是否藏着混淆变量？」

- **指数与复利**：增长率作用于存量本身则呈指数；前期平缓得令人怀疑，后期陡峭得超出直觉；时间与增长率比本金更重要 → 分析时的提问：「这是线性增长还是复利增长？若是复利，'利率'是什么、能否再提高一个点？我们是否在用线性直觉预判指数过程（传播、口碑、技术采纳）？」

- **边际**：决策不看总量看边际——下一单位投入带来多少产出；边际收益递减是普遍规律，理性人在边际收益=边际成本处停手 → 分析时的提问：「再多投一份资源，边际产出多少、是否已低于边际成本？我们是在边际收益最高的环节加码，还是在已递减的领域继续堆量？」

- **极值与拐点**：最优值常在导数为零处；拐点（二阶导变号）是加速变减速、量变转质变的前兆 → 分析时的提问：「这个指标是否并非越大越好、而是存在极值点？当前是否正接近拐点（增速见顶、成本陡升的临界区）？」

- **S曲线**：技术、业务、技能的成长多呈S形：起步慢、爆发快、成熟平；一条曲线见顶前要启动第二条 → 分析时的提问：「我们在这条S曲线的哪一段——酝酿期、爆发期还是平台期？平台期的投入产出比还划算吗？第二曲线何时启动（答案：第一条还在增长时）？」

- **凸性与凹性**：凸函数（损失有底、收益无上限，如期权、低成本试错）从波动中受益；凹函数相反，厌恶波动 → 分析时的提问：「这个策略的收益函数是凸还是凹？下行有底、上行不封顶的事可以大胆多试；上行有限、下行无底的事要极度小心——当前是哪种？」

**典型适用场景**：

- 增长预测与资源分配：线性、指数还是S形，决定策略完全不同。
- 判断投入该加码还是收手（边际视角），何时启动第二曲线。
- 识别业务、技能、市场的生命周期阶段，避免用错阶段的打法。

**常见误用**：

- 手握函数模型却无真实数据，拍脑袋填参数，输出"精确的错误"。
- 把历史曲线简单外推，无视S曲线终将见顶——树长不到天上。

---

## 模块5：复杂性科学

**一句话定位**：大量简单个体的局部互动会涌现出整体无法预测的新性质——放弃控制幻觉，设计演化环境而非设计结果。

**核心模型**：

- **涌现**：整体大于部分之和；宏观性质（意识、市场、蚁群智慧）无法从个体属性直接推导，也无法还原 → 分析时的提问：「这个整体现象是哪个层级涌现的？只盯着个体层面（员工、神经元、单只股票）分析，是否漏掉了互动结构这个真正成因？」

- **自组织**：无需中央指挥，简单规则+局部互动即可自下而上形成秩序（鸟群、市场、开源社区） → 分析时的提问：「这里的秩序是设计出来的还是长出来的？能否不加强控制，而改几条简单规则（激励、信息透明、局部互动机制）让秩序自己涌现？」

- **混沌与蝴蝶效应**：确定性系统对初始条件极端敏感，微小误差被指数放大，长期行为原则上不可预测（天气、股市） → 分析时的提问：「这个系统是混沌型的吗？若是，长期精确预测本就是幻觉——是否该转向'情景预案+快速响应'，而非追求精确点预测？」

- **幂律分布**：复杂系统常产出幂律（长尾）而非正态：少数节点占绝大多数资源与影响，均值无意义，尾部不可忽视 → 分析时的提问：「这个领域的分布是正态还是幂律？若是幂律，'平均值'是否在误导决策？头部效应有多极端——该押注头部还是广撒网赌长尾？」

- **相变与临界点**：连续量变积累到阈值引发不连续质变（水结冰、舆情爆发、生态崩溃）；临界点附近系统极度敏感 → 分析时的提问：「系统存在临界阈值吗？当前距相变多远？有没有先行指标（波动加剧、恢复变慢）显示正在逼近临界点？」

- **网络效应**：节点价值随连接数增长（价值∝n²量级），强者愈强；冷启动是生死关，枢纽节点决定传播 → 分析时的提问：「这个产品的价值随用户增长而增长吗？冷启动的最小网络密度怎么达到？网络中的关键枢纽是谁——拿下或失去它们各意味着什么？」

- **分形与自相似**：复杂系统的局部与整体常自相似，同一模式在不同尺度重复出现 → 分析时的提问：「这个问题在更大或更小尺度上是否重演（个人-团队-公司-行业）？某尺度验证过的解法能否迁移到相邻尺度？」

**典型适用场景**：

- 理解市场、舆论、生态、交通等多主体互动系统，判断"能预测到什么程度"。
- 设计平台、社区、生态型机制：定规则而非控结果。
- 评估平台型业务的护城河与冷启动策略。

**常见误用**：

- 把一切复杂现象说成"涌现/混沌"然后放弃分析——复杂性不是免分析的借口。
- 用线性模型硬套幂律世界，如用平均工资理解收入、用平均回报理解风投。

---

## 模块6：概率统计

**一句话定位**：世界是不确定的——用概率代替确定论，用基础比率和证据更新代替直觉，在分布而非个案上思考。

**核心模型**：

- **贝叶斯更新**：先验概率×证据似然→后验概率；观点应随证据持续修正，更新幅度取决于证据的区分度 → 分析时的提问：「我的先验是多少？这条证据在假设成立/不成立两种情况下出现的概率各是多少（似然比）？更新后的后验是多少——我是否看了证据却纹丝不动，或反应过度？」

- **基础概率（基率）**：个案判断前先查该类事件的基础发生率；罕见事件+不完美的检测=阳性大多是假阳性 → 分析时的提问：「这类事的基础发生率是多少？我是否被鲜活个案带跑、忘了分母多大？罕见病检测阳性时，真患病的概率其实有多低？」

- **大数定律**：样本量越大，观测均值越收敛于真实期望；小样本波动巨大，极端表现多出自小样本 → 分析时的提问：「这个结论基于多大样本？小样本的惊人数字（某小店转化率50%、某新股民翻倍）是否只是噪音？多少样本才够下结论？」

- **均值回归**：极端表现之后倾向回归平均；极高极低的单期结果多含运气，下一次大概率没那么极端 → 分析时的提问：「这次极好/极差的表现里实力占多少、运气占多少？我们是否在奖励/惩罚一个即将自动回归均值的随机波动？」

- **幸存者偏差**：只看到"活下来"的样本，系统性忽略沉默的失败者，归因严重失真（成功学、返航轰炸机的弹孔） → 分析时的提问：「这个数据集里失败者、退出者、沉默者在哪？只采访了赢家吗？正确的问题或许是'失败者有什么不同'？」

- **相关≠因果**：相关可能来自因果、反向因果、共同原因或纯巧合；坐实因果需随机对照、自然实验或机制证据 → 分析时的提问：「有没有可能是反过来的（B导致A）？有没有第三变量同时驱动两者？有什么机制或准实验证据能坐实因果？」

- **期望值**：决策价值=各结果概率×损益之和；长期重复中选期望为正的策略，同时盯住方差与破产风险 → 分析时的提问：「期望值是多少？即使期望为正，极端坏结果会否一次让我出局（仓位管理）？期望为负的事，我们是否因'万一呢'一直在做？」

- **辛普森悖论**：分组数据中成立的趋势，合并后可能反转（混杂变量在各组分布不均所致） → 分析时的提问：「这个总体结论按关键维度分组后还成立吗？合并数据是否掩盖了分组内相反的趋势？」

- **赌徒谬误**：独立随机事件没有记忆，人们却从小样本强行读出规律（"连涨必跌""连败该转运"） → 分析时的提问：「这些事件相互独立吗？若独立，'已经连输这么多该赢了'纯属幻觉；若不独立，真正的依赖机制是什么？」

**典型适用场景**：

- 不确定性下的决策：投资、招聘、医疗、战略选择。
- 评估数据结论与研究报告的可信度，拆穿统计陷阱。
- 复盘"好决策坏结果/坏决策好结果"，把决策质量与结果质量分开。

**常见误用**：

- 结果论：事后用结果倒推决策质量，忽略决策时的信息与概率。
- 把概率当精确科学，对无法量化的不确定性（黑天鹅）强行赋值，制造虚假的安全感。

---

## 模块7：信息论

**一句话定位**：信息是对不确定性的消除——衡量它、提纯它，并在噪音与成本约束下设计它的传递方式。

**核心模型**：

- **香农熵**：信息熵度量不确定性的总量：事件越不可预测，其发生携带的信息量越大；各结果等概时熵最大 → 分析时的提问：「这个信源的不确定性有多高？若结果总是八九不离十，每次'汇报'传递的信息量其实接近零——这个信息流真的需要存在吗？」

- **信噪比**：信号是有用信息，噪音是干扰；提升信噪比两条路：增强信号或削减噪音，后者常被忽视且更便宜 → 分析时的提问：「这个沟通/报告/界面的信噪比是多少？读者要的信息被多少噪音稀释？砍掉哪些内容能不加新信息反而提高传递效率？」

- **冗余度**：冗余是抗噪的保险费——关键信息要重复、多渠道、多形式传递以防丢包；但冗余过多=啰嗦，信息量趋零 → 分析时的提问：「这条关键信息只传了一次、走了一个渠道吗？丢包风险多大，值得加多少冗余（复述、确认、备份）？反过来，冗余是否已高到让读者直接跳过？」

- **编码与压缩**：好编码用最短符号表达最高频信息（霍夫曼编码思想）；压缩=提炼本质模式，有损压缩先丢最不重要的 → 分析时的提问：「这份表达能否压缩——用更少的字传达同样信息？高频概念有没有'短码'（术语、图标、约定俗成的暗号）？压缩时会丢掉哪些关键限定？」

- **信息即意外**：信息量=惊讶程度；完全可预期的话不含信息，意外越大信息越多、但也越难被相信 → 分析时的提问：「这条信息里真正'意外'的部分是什么？若每句对方都能预判，我的信息量就是零——核心意外点提炼出来了吗？它意外到让人不信了吗？」

- **信道容量**：任何信道都有传输上限，超载必然丢包失真；对方的时间与注意力是硬约束 → 分析时的提问：「这条信道（对方的时间、注意力、会议时长、带宽）容量还剩多少？我要传的信息超载了吗——该压缩信息，还是换更宽的信道？」

**典型适用场景**：

- 打磨沟通、写作、演讲、汇报：删噪音、加关键冗余、提炼意外点。
- 设计组织的会议、报告、数据看板，砍掉信息量趋零的例行输入。
- 评估信息源（渠道、订阅、数据流）的真实价值，区分"数据量大"与"信息量大"。

**常见误用**：

- 混淆数据量与信息量——转述全网皆知的事不产生任何信息。
- 过度压缩牺牲准确性：摘要把关键限定条件也压掉，接收方得到的是错误的"精炼"。

---

## 模块8：脑科学

**一句话定位**：大脑是三层叠装的演化产物且终身可塑——顺着硬件特性设计行为，比用意志力对抗硬件有效得多。

**核心模型**：

- **三重大脑**：爬行脑（本能、生存反射）、哺乳脑（情绪、边缘系统）、理性脑（新皮层）依次演化叠装；情绪与本能的优先级高于理性，理智常被"劫持" → 分析时的提问：「当事人此刻被哪层大脑驱动？我在用理性论证回应一个情绪/生存层面的反应吗？要改变行为，是否该先安抚情绪脑再谈道理？」

- **神经可塑性**：大脑终身可塑，"一起放电的神经元连在一起"（赫布定律）；重复的行为与思维会物理性重塑神经通路 → 分析时的提问：「这个习惯/能力对应的回路被重复激活了多少次？想弱化旧回路，是在强行压制，还是在用新回路替代（替代比戒断有效）？」

- **多巴胺奖赏回路**：多巴胺驱动"想要"而非"喜欢"，由预期奖励与不确定性激发（变动比率强化最成瘾）；习惯=触发→行为→奖励的回路 → 分析时的提问：「这个行为背后的奖赏回路是什么（触发点、行为、即时奖励）？产品/机制是否在用间歇性不确定奖励制造沉迷？戒断方案是砍回路还是换奖励？」

- **峰终定律**：人对一段体验的记忆≈峰值时刻与结束时刻的平均，过程时长几乎被忽略 → 分析时的提问：「这段体验（服务、旅行、会议、课程）的情绪峰值和结尾分别是什么？资源该砸在制造一个高峰+一个好结尾，还是均匀铺开？现在的结尾是否草草收场？」

- **刻意练习**：有效练习=明确目标+走出舒适区+即时反馈+高度专注+专攻薄弱环节；单纯重复一万次只是熟练地固化错误 → 分析时的提问：「当前练习是在舒适区重复还是在学习区拉伸？反馈是否即时且具体？训练内容瞄准的是最弱的子技能，还是最顺手的部分？」

- **心流**：挑战略高于技能（约4%法则）+明确目标+即时反馈时，进入全神贯注的最优体验，产出与幸福感双高 → 分析时的提问：「当前任务的挑战-技能匹配落在哪区——太难焦虑、太易无聊、还是恰在心流通道？能否调难度或提技能，把人推回通道内？」

- **大脑是预测机器**：大脑不断预测输入、用预测误差修正模型；惊讶=预测误差=学习的原料，完全在预料之中的输入几乎不被加工 → 分析时的提问：「什么会让人真正记住——重复还是意外？我的教学/沟通/内容制造并利用'预测误差'了吗？还是全在对方的预测之内、左耳进右耳出？」

**典型适用场景**：

- 设计产品、内容、游戏的留存与上瘾机制（或反过来：拆解他人的成瘾设计）。
- 制定个人学习、健身、习惯养成方案，用回路替代而非意志力压制。
- 解释并干预情绪化决策、拖延、沟通失效——先处理情绪层再处理认知层。

**常见误用**：

- 神经神话化：滥用"左脑理性右脑创意""大脑只开发10%"等伪科学说法。
- 把多巴胺简单等同于"快乐物质"，误判动机机制（它管的是渴望与预期，不是享受）。

---

## 模块9：生理学

**一句话定位**：身体是追求动态平衡的适应性机器——压力+恢复=成长，节律与用进废退是底层运行法则。

**核心模型**：

- **内稳态**：机体通过负反馈把核心指标（体温、血糖、pH）维持在狭窄区间；扰动会被系统自动拉回，改变需要持续超阈值的刺激 → 分析时的提问：「这个'体质/状态'是不是一个内稳态设定点？单次干预为何总被弹回（节食反弹）？移动设定点需要多大幅度、多持久的刺激？」

- **应激与超量恢复**：适度压力造成微小损伤，充分恢复后机能超过原有水平（健身、免疫、心理韧性同此理）；只有压力没有恢复=损耗，没有压力=萎缩 → 分析时的提问：「当前的压力-恢复配比健康吗？剂量落在'超量恢复区'还是'崩溃区'或'无效区'？恢复时间给够了吗——增长发生在恢复期，而非压力期？」

- **昼夜节律**：生物钟调控激素、体温、认知与代谢的24小时周期；顺应节律事半功倍，熬夜与倒班的代价是全身系统的长期错位 → 分析时的提问：「关键任务（决策、创造、运动）是否排在个人节律的峰值时段？当前的透支方案是否在借昼夜节律的高利贷——利息何时显现？」

- **用进废退**：器官与能力遵循"用则强化、不用则退化"（肌肉、骨密度、认知、语言）；维持需要持续的最小剂量刺激 → 分析时的提问：「这项能力/资产多久没用了，正以什么速率退化？维持它的最小有效剂量是多少？哪些'暂时搁置'其实是永久退化的开始？」

- **毒物兴奋效应（Hormesis）**：剂量决定毒性——低剂量有害刺激（运动、寒冷、禁食）激活修复机制反而有益，高剂量才致命；"一点都不能碰"的线性外推是错的 → 分析时的提问：「这个'有害因素'的剂量-效应曲线是什么形状？我们是在完全规避它（可能丧失低剂量收益），还是在安全剂量内利用它？规避本身的成本是什么？」

**典型适用场景**：

- 设计健身、学习、抗压训练方案：压力与恢复的节奏比强度本身更关键。
- 评估工作制度的健康可持续性（加班、倒班、连续冲刺），计算隐性生理债务。
- 理解"坚持不下去"的生理学根源（设定点、恢复不足、节律错位），据此设计方案而非归咎于意志力。

**常见误用**：

- 把"超量恢复"当无限加压的许可证，忘了恢复是公式的一半。
- 把生理模型生硬套到组织/社会层面而不检验边界——组织不是有机体，类比只是脚手架。

---

## 附：跨模块速查（何时翻哪块）

- 判断一个系统为什么越管越乱、越放越衰败 → 模块1（熵）、模块2（系统陷阱）
- 设计可落地的方案、架构、流程、预案 → 模块3（工程学）、模块2（杠杆点）
- 预测增长、分配资源、判断加码或收手 → 模块4（函数思维）、模块6（期望值）
- 面对多主体、无法精确预测的环境 → 模块5（复杂性）、模块6（概率）
- 评估证据、拆穿数据结论、复盘决策质量 → 模块6（概率统计）
- 打磨表达、沟通、汇报、信息产品 → 模块7（信息论）
- 设计让人行动、坚持、上瘾的机制，或反向拆解之 → 模块8（脑科学）
- 设计训练节奏、评估个人或组织的可持续性 → 模块9（生理学）、模块8（刻意练习）


## `metadata/02-society-economy-business.json`（27 KB）

[
  {
    "id": "cognition.dual-process-thinking",
    "label": "认知心理学·系统1/系统2",
    "applicable_scenarios": ["面试后用工作样本复核第一印象", "值班时区分能按惯例处理和需复查的告警"],
    "limitations": ["慢思考也可能替直觉找理由，复核时要引入独立证据或事先约定的判据。"],
    "related": ["认知心理学·确认偏误", "投资大师思维模型·芒格检查清单"]
  },
  {
    "id": "cognition.anchoring",
    "label": "认知心理学·锚定效应",
    "applicable_scenarios": ["谈薪前独立估算同类岗位的薪酬区间", "采购议价时检验首轮报价对预算的影响"],
    "limitations": ["首个报价可能包含配置或服务差异，先统一比较口径，再判断锚定造成的偏差。"],
    "related": ["认知心理学·系统1/系统2", "经济学·供需"]
  },
  {
    "id": "cognition.loss-aversion",
    "label": "认知心理学·损失厌恶",
    "applicable_scenarios": ["复盘因不愿认亏而推迟卖出的决定", "评估取消旧会员权益引发的反弹"],
    "limitations": ["先确认当事人以什么为得失基准，不能用固定倍数推算个人对损失的反应。"],
    "related": ["认知心理学·框架效应", "经济学·沉没成本"]
  },
  {
    "id": "cognition.confirmation-bias",
    "label": "认知心理学·确认偏误",
    "applicable_scenarios": ["检查产品访谈是否只采纳支持上线的反馈", "投资前列出能推翻买入理由的证据"],
    "limitations": ["主动找反例时也要核实来源和代表性，不能为了平衡意见给孤例与系统数据相同权重。"],
    "related": ["现代哲学·可证伪性", "概率统计·贝叶斯更新"]
  },
  {
    "id": "cognition.availability-heuristic",
    "label": "认知心理学·可得性启发",
    "applicable_scenarios": ["读到重大事故报道后重新评估出行风险", "用工单记录核对印象最深的投诉是否常见"],
    "limitations": ["若近期事件伴随风险条件变化，应查同等条件下的发生率，不能直接套用历史均值。"],
    "related": ["概率统计·基础概率", "信息论·信噪比"]
  },
  {
    "id": "cognition.framing-effect",
    "label": "认知心理学·框架效应",
    "applicable_scenarios": ["对照成功率与失败率两种项目汇报", "测试强调节省金额或额外支出的定价文案"],
    "limitations": ["先核对分母、时间范围和实际得失是否相同，否则无法把选择变化归因于措辞。"],
    "related": ["认知心理学·损失厌恶", "函数思维·变量分离"]
  },
  {
    "id": "cognition.endowment-effect",
    "label": "认知心理学·禀赋效应",
    "applicable_scenarios": ["比较旧车出售底价与自己愿为同款车支付的价格", "检查团队是否高估自建工具的价值"],
    "limitations": ["先扣除迁移成本和专属用途带来的真实价值，再看持有者与买方的估值差距。"],
    "related": ["认知心理学·损失厌恶", "历史学·路径依赖"]
  },
  {
    "id": "cognition.peak-end-rule",
    "label": "认知心理学·峰终定律",
    "applicable_scenarios": ["追踪售后结案方式对事后评价的影响", "对照旅行日记与返程后最常提起的片段"],
    "limitations": ["事后回忆不能替代全程记录，评估服务时仍要检查累计等待时间和反复出错的环节。"],
    "related": ["脑科学·峰终定律", "语言表达·故事弧线"]
  },
  {
    "id": "networks.structural-holes",
    "label": "社会网络学·结构洞",
    "applicable_scenarios": ["寻找能把一线客户反馈带给研发的人", "为互不往来的行业社群搭建合作渠道"],
    "limitations": ["先核实两边有互补需求且愿意交换信息，缺少直接联系本身不能证明中介有价值。"],
    "related": ["社会网络学·中心度", "经济学·比较优势"]
  },
  {
    "id": "networks.strong-and-weak-ties",
    "label": "社会网络学·强弱连接",
    "applicable_scenarios": ["转行时向圈外熟人打听岗位线索", "创业组队时寻找能长期协作的伙伴"],
    "limitations": ["联系频率无法单独说明信任或信息新鲜度，要分别核实合作记录和消息来源。"],
    "related": ["社会网络学·网络密度与冗余", "实践论·直接经验与间接经验"]
  },
  {
    "id": "networks.centrality",
    "label": "社会网络学·中心度",
    "applicable_scenarios": ["从工单转派记录中定位跨组瓶颈", "为新政策寻找能触达各团队负责人的传达者"],
    "limitations": ["先定义连线代表咨询、审批还是转发，不能用通讯录人数直接推断决策权。"],
    "related": ["社会网络学·结构洞", "系统论·系统边界"]
  },
  {
    "id": "networks.small-world-effect",
    "label": "社会网络学·小世界效应",
    "applicable_scenarios": ["通过共同联系人安排专家引荐", "追踪消息从一个分部传到另一个分部的路径"],
    "limitations": ["最短路径上的人未必愿意转介，要核实每一环的可达性，不能用平均步数承诺触达。"],
    "related": ["社会网络学·强弱连接", "系统论·时间延迟"]
  },
  {
    "id": "networks.tipping-point-rules",
    "label": "社会网络学·传播三法则",
    "applicable_scenarios": ["排查社群活动邀请在哪一环停止转发", "为公益倡议测试发起人、口号和发布时机"],
    "limitations": ["若传播者、文案和时间同时变化，单次传播量无法区分三者贡献，应分开测试。"],
    "related": ["社会网络学·中心度", "营销学·AARRR增长漏斗"]
  },
  {
    "id": "networks.density-and-redundancy",
    "label": "社会网络学·网络密度与冗余",
    "applicable_scenarios": ["检查投资交流群的多条消息是否同源", "判断跨部门项目是否缺少日常协作联系"],
    "limitations": ["高密度团队也可能拥有多元的外部信源，判断信息重复程度要追溯原始出处。"],
    "related": ["社会网络学·结构洞", "信息论·冗余度"]
  },
  {
    "id": "finance.risk-return-tradeoff",
    "label": "金融学·风险收益对称",
    "applicable_scenarios": ["核查高息理财产品由谁承担违约损失", "比较不同担保条件下的债券收益率"],
    "limitations": ["承担更多风险未必能获得补偿，比较预期收益时要计入违约概率和违约后的回收金额。"],
    "related": ["概率统计·期望值", "金融学·流动性"]
  },
  {
    "id": "finance.leverage",
    "label": "金融学·杠杆",
    "applicable_scenarios": ["测算融资买入后触发追加保证金的跌幅", "评估举债扩产后销量下滑对股东权益的冲击"],
    "limitations": ["只看负债倍数会漏掉中途被迫卖出的风险，还要核对利息、还款日和担保条款。"],
    "related": ["会计学·资产=负债+所有者权益", "金融学·期限错配"]
  },
  {
    "id": "finance.liquidity",
    "label": "金融学·流动性",
    "applicable_scenarios": ["核对家庭应急资产能否在付款日前到账", "估算企业急售库存时需要接受的折价"],
    "limitations": ["日常小额成交价不能代表紧急大额变现价格，应按所需数量核实买盘和到账时间。"],
    "related": ["金融学·期限错配", "会计学·现金流为王"]
  },
  {
    "id": "finance.time-value-and-discounting",
    "label": "金融学·时间价值与贴现",
    "applicable_scenarios": ["比较一次性收款与分期收款的现值", "评估回款周期不同的设备投资方案"],
    "limitations": ["现金流和贴现率要统一计息周期与通胀口径，并检查贴现率变化是否会颠倒方案排序。"],
    "related": ["函数思维·指数与复利", "经济学·机会成本"]
  },
  {
    "id": "finance.cycles",
    "label": "金融学·周期",
    "applicable_scenarios": ["结合库存和新订单判断是否扩产", "在信贷收紧时重估下一轮融资难度"],
    "limitations": ["历史周期长度不能用来推算本轮拐点，应核对库存、信贷与需求信号是否一致。"],
    "related": ["系统论·时间延迟", "历史学·历史周期"]
  },
  {
    "id": "finance.reflexivity",
    "label": "金融学·反身性",
    "applicable_scenarios": ["分析股价上涨如何通过增发融资影响经营", "追踪抵押物降价、信贷收缩与被迫抛售的连锁反应"],
    "limitations": ["价格与预期同向变化还不足以确认反馈回路，要查到融资或交易行为改变基本面的证据。"],
    "related": ["系统论·正/负反馈回路", "概率统计·相关≠因果"]
  },
  {
    "id": "finance.maturity-mismatch",
    "label": "金融学·期限错配",
    "applicable_scenarios": ["排查用短期贷款建设长期项目的续贷风险", "核对基金赎回安排与底层资产回款日期"],
    "limitations": ["平均期限会掩盖集中到期的缺口，应按期列出现金收支并测算无法续借时的余额。"],
    "related": ["金融学·流动性", "会计学·现金流为王"]
  },
  {
    "id": "psychology.maslow-hierarchy-of-needs",
    "label": "心理学·马斯洛需求层次",
    "applicable_scenarios": ["访谈新员工对工作稳定性和团队归属的需求", "判断社区服务应先改善安全保障还是增加社交活动"],
    "limitations": ["多种需求可以并存，应询问当事人此刻愿意怎样取舍，避免按固定层级替人排序。"],
    "related": ["心理学·自我决定论", "人类学·主位/客位视角"]
  },
  {
    "id": "psychology.self-determination-theory",
    "label": "心理学·自我决定论",
    "applicable_scenarios": ["改进志愿者的任务选择与反馈方式", "评估取消打卡奖励后学员是否继续练习"],
    "limitations": ["奖励结束后参与减少也可能源于时间成本，要分别询问选择空间、胜任感和同伴支持。"],
    "related": ["经济学·激励机制", "心理学·心流"]
  },
  {
    "id": "psychology.flow",
    "label": "心理学·心流",
    "applicable_scenarios": ["根据学员的焦虑和无聊反馈调节练习难度", "为熟练员工重新设计缺乏挑战的日常任务"],
    "limitations": ["长时间投入也可能源于截止压力，需结合个人体验和任务难度判断是否进入心流。"],
    "related": ["脑科学·刻意练习", "自我管理·心流"]
  },
  {
    "id": "psychology.cognitive-dissonance",
    "label": "心理学·认知失调",
    "applicable_scenarios": ["复盘大额消费后为超支寻找理由的过程", "梳理团队公开承诺质量优先却反复跳过测试的原因"],
    "limitations": ["言行不一也可能来自外部约束，先还原当时的可选方案，再核对事后解释有无改变。"],
    "related": ["认知心理学·确认偏误", "系统论·结构决定行为"]
  },
  {
    "id": "psychology.defense-mechanisms",
    "label": "心理学·防御机制",
    "applicable_scenarios": ["复盘绩效面谈中突然出现的激烈反驳", "处理事故复盘会上相互推责的局面"],
    "limitations": ["不能凭一次反应推断无意识动机，应先核对争议事实并让当事人说明顾虑。"],
    "related": ["心理学·认知失调", "人类学·他者视角"]
  },
  {
    "id": "psychology.growth-mindset",
    "label": "心理学·成长型思维",
    "applicable_scenarios": ["帮助考试失利的学生定位可练习的薄弱环节", "把试用期反馈中的能力标签改成具体改进目标"],
    "limitations": ["不能把停滞都归因于心态，增加练习量前要检查方法、反馈质量和可用资源。"],
    "related": ["脑科学·刻意练习", "自我管理·复盘机制"]
  },
  {
    "id": "communication.pyramid-principle",
    "label": "语言表达·金字塔原理",
    "applicable_scenarios": ["把项目周报改写成供主管决策的摘要", "按核心建议和支撑证据重组预算申请"],
    "limitations": ["证据不足时应把结论标为暂定，并在对应论点下保留反证与待核实条件。"],
    "related": ["信息论·编码与压缩", "认知心理学·确认偏误"]
  },
  {
    "id": "communication.scqa",
    "label": "语言表达·SCQA框架",
    "applicable_scenarios": ["用交付延期引出流程改造提案", "从客户现有做法与新需求的冲突引出演示主题"],
    "limitations": ["听众若对背景事实尚无共识，先核对分歧，避免把预设答案藏进提问。"],
    "related": ["语言表达·金字塔原理", "矛盾论·主要矛盾与次要矛盾"]
  },
  {
    "id": "communication.story-arc",
    "label": "语言表达·故事弧线",
    "applicable_scenarios": ["把客户从受阻到解决问题的过程写成案例", "在新人培训中讲述团队如何从事故中改进流程"],
    "limitations": ["叙事中的转折点未必是结果的成因，讲述真实案例时要保留并行因素和不确定性。"],
    "related": ["认知心理学·峰终定律", "历史学·多重因果"]
  },
  {
    "id": "communication.feynman-technique",
    "label": "语言表达·费曼技巧",
    "applicable_scenarios": ["备考时尝试用日常例子向同学讲解抽象概念", "向非技术同事解释故障原理并回答追问"],
    "limitations": ["类比讲得顺畅仍可能遗漏适用条件，要用一个类比失效的例子检验理解。"],
    "related": ["语言表达·听众适配", "实践论·实践是检验真理的唯一标准"]
  },
  {
    "id": "communication.elevator-pitch",
    "label": "语言表达·电梯演讲",
    "applicable_scenarios": ["在展会初次接触潜在客户时介绍产品", "在路演开场概括目标用户、问题和独特优势"],
    "limitations": ["一句话主张只能帮助听众判断是否继续了解，涉及承诺时还要交代证据和适用条件。"],
    "related": ["营销学·定位", "信息论·信道容量"]
  },
  {
    "id": "communication.audience-adaptation",
    "label": "语言表达·听众适配",
    "applicable_scenarios": ["为管理层和工程师分别撰写故障通报", "按新手与熟练用户的知识起点改写操作指南"],
    "limitations": ["调整术语和详略时应保持事实、风险与关键限制一致，不能按听众偏好筛掉不利信息。"],
    "related": ["人类学·他者视角", "信息论·信道容量"]
  },
  {
    "id": "economics.supply-and-demand",
    "label": "经济学·供需",
    "applicable_scenarios": ["排查旺季原料涨价的原因", "判断门店缺货时要不要扩产"],
    "limitations": ["仅凭涨价无法区分需求增加和供应收缩，还要核对成交量、库存和交货周期。"],
    "related": ["系统论·存量与流量", "经济学·边际分析"]
  },
  {
    "id": "economics.opportunity-cost",
    "label": "经济学·机会成本",
    "applicable_scenarios": ["比较全职读研与继续工作的得失", "在提前还贷和投资之间分配闲钱"],
    "limitations": ["只计入同等资源下可行的最佳替代方案的净收益，别把互斥选项的收益相加。"],
    "related": ["经济学·沉没成本", "经济学·比较优势"]
  },
  {
    "id": "economics.marginal-analysis",
    "label": "经济学·边际分析",
    "applicable_scenarios": ["决定是否追加一轮广告预算", "测算工厂多开一个夜班是否合算"],
    "limitations": ["新增投入一旦触发扩容或增员，就要计入整笔新增成本，不能沿用原来的平均成本。"],
    "related": ["函数思维·边际", "经济学·机会成本"]
  },
  {
    "id": "economics.comparative-advantage",
    "label": "经济学·比较优势",
    "applicable_scenarios": ["安排合伙人分担销售和交付", "决定哪些生产环节适合外包"],
    "limitations": ["先比较各方完成同一任务放弃的其他产出，再扣除交接、运输和协调成本。"],
    "related": ["经济学·机会成本", "工程学·分解与模块化"]
  },
  {
    "id": "economics.incentives",
    "label": "经济学·激励机制",
    "applicable_scenarios": ["设计销售提成与退货扣款规则", "排查客服结单加快却投诉增多的原因"],
    "limitations": ["指标改善可能来自挑选容易达标的任务，需抽查被拒绝或被转交的案例。"],
    "related": ["系统论·结构决定行为", "心理学·自我决定论"]
  },
  {
    "id": "economics.sunk-cost",
    "label": "经济学·沉没成本",
    "applicable_scenarios": ["判断亏损项目是否继续追加投资", "决定是否放弃已付费的培训课程"],
    "limitations": ["只剔除已无法收回的投入，仍可退回的款项和退出时要付的违约金都要参与比较。"],
    "related": ["经济学·机会成本", "认知心理学·损失厌恶"]
  },
  {
    "id": "economics.rational-choice-and-behavioral-economics",
    "label": "经济学·理性人假设与行为经济学修正",
    "applicable_scenarios": ["解释用户为何保留闲置订阅", "排查员工推迟参加储蓄计划的原因"],
    "limitations": ["把偏离预期的行为归因于认知偏误前，先核实当事人的信息、资金约束和切换成本。"],
    "related": ["认知心理学·框架效应", "金融学·时间价值与贴现"]
  },
  {
    "id": "economics.externalities",
    "label": "经济学·外部性",
    "applicable_scenarios": ["评估夜间配送对周边居民的噪声影响", "讨论开源工具维护费用由哪些受益方分担"],
    "limitations": ["先比较有无这笔交易时第三方的处境，再区分实际损害与已获补偿，避免重复计算。"],
    "related": ["系统论·系统边界", "经济学·激励机制"]
  },
  {
    "id": "anthropology.perspective-taking",
    "label": "人类学·他者视角",
    "applicable_scenarios": ["理解异地团队为何避免在会上直接反驳", "了解老年用户坚持到柜台办理业务的理由"],
    "limitations": ["代入对方处境得出的解释仍需向多位当事人核实，尤其要听取做出不同选择的成员的说法。"],
    "related": ["人类学·主位/客位视角", "语言表达·听众适配"]
  },
  {
    "id": "anthropology.participant-observation",
    "label": "人类学·田野调查/参与观察",
    "applicable_scenarios": ["跟班观察护士交接时如何传递信息", "随店员走完退货流程并核对操作手册"],
    "limitations": ["观察者在场可能改变参与者的行为，应在取得同意后分时段观察并与日常记录核对。"],
    "related": ["实践论·没有调查就没有发言权", "人类学·主位/客位视角"]
  },
  {
    "id": "anthropology.rituals-and-symbols",
    "label": "人类学·仪式与符号",
    "applicable_scenarios": ["评估入职仪式能否帮助新人融入团队", "分析社群徽章和行话如何影响新成员参与"],
    "limitations": ["仪式出席率无法单独证明认同感，需分别询问自愿参加者、被要求参加者和缺席者。"],
    "related": ["社会网络学·强弱连接", "心理学·自我决定论"]
  },
  {
    "id": "anthropology.emic-and-etic",
    "label": "人类学·主位/客位视角",
    "applicable_scenarios": ["核对平台的活跃用户定义与成员自述", "对照员工离职叙述与人事部门的原因分类"],
    "limitations": ["整理访谈时要分列当事人原话与研究者分类，保留无法归类和彼此冲突的解释。"],
    "related": ["人类学·田野调查/参与观察", "回到真实世界·地图不是疆域"]
  },
  {
    "id": "anthropology.cultural-relativism",
    "label": "人类学·文化相对主义",
    "applicable_scenarios": ["评估跨国团队的节庆休假安排", "讨论当地送礼习俗与企业合规规则的冲突"],
    "limitations": ["理解习俗的当地含义后，仍须单独核查参与是否自愿、谁承担损害以及适用的法律约束。"],
    "related": ["人类学·他者视角", "矛盾论·矛盾的特殊性"]
  },
  {
    "id": "marketing.positioning",
    "label": "营销学·定位",
    "applicable_scenarios": ["为新品牌选择顾客容易记住的卖点", "检验品牌改名后顾客能否在同类产品中先想到它"],
    "limitations": ["提示品牌名后得到的认可度会高估主动联想，应先让目标顾客在没有选项时自行说出品牌。"],
    "related": ["营销学·STP", "认知心理学·可得性启发"]
  },
  {
    "id": "marketing.stp",
    "label": "营销学·STP",
    "applicable_scenarios": ["为新产品选择首批付费客户", "决定是否给家庭和企业用户分别设计套餐"],
    "limitations": ["按人口特征分组后还要验证需求、支付意愿和触达渠道是否确有差异。"],
    "related": ["营销学·定位", "人类学·田野调查/参与观察"]
  },
  {
    "id": "marketing.marketing-mix",
    "label": "营销学·4P/4C",
    "applicable_scenarios": ["比较直营与经销渠道的购置和售后成本", "排查降价促销后顾客仍放弃下单的原因"],
    "limitations": ["产品、价格、渠道和推广同时调整后，很难归因于某一项，应分批试验并记录顾客反馈。"],
    "related": ["营销学·STP", "函数思维·变量分离"]
  },
  {
    "id": "marketing.aarrr-funnel",
    "label": "营销学·AARRR增长漏斗",
    "applicable_scenarios": ["定位新用户从注册到首次付费的流失环节", "比较拉新和老用户留存的预算回报"],
    "limitations": ["跨渠道比较转化率前，应按注册时间分组并统一观察期，避免把尚未到续费日的用户算作流失。"],
    "related": ["概率统计·辛普森悖论", "经济学·边际分析"]
  },
  {
    "id": "marketing.pain-aspiration-and-gratification",
    "label": "营销学·痛点-痒点-爽点",
    "applicable_scenarios": ["区分健身课程用户的健康担忧与形象期待", "测试学习工具的即时反馈能否促成复购"],
    "limitations": ["同一用户可能同时有多种动机，需用取舍测试和真实付费行为核实哪一种影响购买。"],
    "related": ["脑科学·多巴胺奖赏回路", "心理学·马斯洛需求层次"]
  },
  {
    "id": "marketing.category-creation",
    "label": "营销学·品类创新",
    "applicable_scenarios": ["决定跨品类产品应沿用旧名称还是另起新名", "验证顾客是否会用新品类词搜索和比较产品"],
    "limitations": ["命名新颖不代表需求独立，须验证顾客会在什么场景替换原有方案并为此付费。"],
    "related": ["营销学·定位", "工程学·MVP与快速迭代"]
  },
  {
    "id": "history.longue-duree",
    "label": "历史学·长时段视角",
    "applicable_scenarios": ["区分楼市短期波动与人口迁移趋势", "评估交通设施变化对城市商业中心的长期影响"],
    "limitations": ["跨年代比较趋势前需核对行政边界、统计定义和资料覆盖范围是否发生变化。"],
    "related": ["系统论·时间延迟", "历史学·多重因果"]
  },
  {
    "id": "history.historical-cycles",
    "label": "历史学·历史周期",
    "applicable_scenarios": ["比较两轮技术投资热潮的融资条件", "复盘不同年代行业扩张与产能出清的过程"],
    "limitations": ["用历史类比前要核对制度、技术和资金约束，不能按上轮持续年数推算本轮拐点。"],
    "related": ["金融学·周期", "认知心理学·确认偏误"]
  },
  {
    "id": "history.path-dependence",
    "label": "历史学·路径依赖",
    "applicable_scenarios": ["评估旧软件系统的迁移阻力", "追溯行业标准为何在替代方案出现后仍被沿用"],
    "limitations": ["要找出兼容性、技能积累等持续强化旧方案的机制，单凭沿用时间长无法证明锁定。"],
    "related": ["系统论·正/负反馈回路", "经济学·沉没成本"]
  },
  {
    "id": "history.whig-history-critique",
    "label": "历史学·辉格史观批判",
    "applicable_scenarios": ["复盘创业团队早期放弃的技术路线", "评估改革初期决策者当时可选的政策方案"],
    "limitations": ["还原当时的选择时应优先查阅同期材料，把事后才知道的结果和当时可得的信息分开。"],
    "related": ["概率统计·幸存者偏差", "历史学·路径依赖"]
  },
  {
    "id": "history.structure-and-agency",
    "label": "历史学·结构与个人",
    "applicable_scenarios": ["评估换帅对企业扭亏的贡献", "分析关键人物如何影响改革的推进时机"],
    "limitations": ["领导更替与业绩改善同时发生时，需对照同期同行表现并追踪具体决策的影响。"],
    "related": ["系统论·结构决定行为", "历史学·多重因果"]
  },
  {
    "id": "history.multiple-causation",
    "label": "历史学·多重因果",
    "applicable_scenarios": ["追溯供应链中断的长期隐患与直接诱因", "梳理一家老牌企业从失去市场到破产的过程"],
    "limitations": ["按时间排列事件后还要逐项核查作用机制，避免把先后发生的所有事件都列为原因。"],
    "related": ["概率统计·相关≠因果", "历史学·长时段视角"]
  },
  {
    "id": "accounting.accounting-equation",
    "label": "会计学·资产=负债+所有者权益",
    "applicable_scenarios": ["拆解企业扩产的资金来源", "比较借款购置设备与股东增资对财务结构的影响"],
    "limitations": ["恒等式成立无法证明资产可按账面价值变现，还要核查资产质量和负债到期日。"],
    "related": ["金融学·杠杆", "会计学·三张表联动"]
  },
  {
    "id": "accounting.financial-statement-linkages",
    "label": "会计学·三张表联动",
    "applicable_scenarios": ["核查利润增长但经营现金流下降的原因", "追踪新建厂房的资金来源和后续折旧"],
    "limitations": ["核对三张表前要统一报告期和合并范围，并单独标记未发生现金收付的交易。"],
    "related": ["系统论·存量与流量", "会计学·权责发生制 vs 收付实现制"]
  },
  {
    "id": "accounting.double-entry-bookkeeping",
    "label": "会计学·复式记账",
    "applicable_scenarios": ["核对应收账款回款时的银行入账记录", "排查收到客户预付款时是否误记为收入"],
    "limitations": ["借贷平衡仍可能漏记整笔交易或用错科目，需与合同、原始凭证和银行流水核对。"],
    "related": ["会计学·资产=负债+所有者权益", "会计学·权责发生制 vs 收付实现制"]
  },
  {
    "id": "accounting.cash-flow",
    "label": "会计学·现金流为王",
    "applicable_scenarios": ["估算创业公司现有现金能维持几个月", "判断旺季备货后能否按时发薪还贷"],
    "limitations": ["用月均净支出推算资金余量容易漏掉集中还款和季节性缺口，应按预计收付款日期排表。"],
    "related": ["金融学·期限错配", "会计学·三张表联动"]
  },
  {
    "id": "accounting.net-worth",
    "label": "会计学·净资产口径",
    "applicable_scenarios": ["核算家庭扣除房贷后的净资产", "估算企业清算偿债后股东能收回的金额"],
    "limitations": ["资产和负债应按同一基准日核算，估算清算净值时还需扣除变现折价与处置费用。"],
    "related": ["会计学·资产=负债+所有者权益", "金融学·流动性"]
  },
  {
    "id": "accounting.accrual-vs-cash",
    "label": "会计学·权责发生制 vs 收付实现制",
    "applicable_scenarios": ["核查预收年费在各月的收入确认", "对照赊销订单的交付时间和实际回款日期"],
    "limitations": ["收入确认早于回款并不足以认定利润虚增，应核对履约证据、合同账期和后续收款。"],
    "related": ["会计学·现金流为王", "系统论·时间延迟"]
  }
]


## `metadata/01-hard-sciences.json`（26 KB）

[
  {
    "id": "thermodynamics.entropy-increase",
    "label": "熵与热力学·熵增定律",
    "applicable_scenarios": ["追查共享文档为何越积越乱", "估算设备停保后积压的检修任务"],
    "limitations": ["用于组织管理时只作类比，先记录重复文档或漏检次数，再判断哪些维护工作中断了。"],
    "related": ["熵与热力学·开放系统", "系统论·存量与流量"]
  },
  {
    "id": "thermodynamics.dissipative-structures",
    "label": "熵与热力学·耗散结构",
    "applicable_scenarios": ["盘点开源项目保持更新所需的贡献", "评估志愿者流失后社区食堂能否持续供餐"],
    "limitations": ["持续投入也可能被浪费，需要追踪每项投入怎样维持分工或服务，并核对中断后的变化。"],
    "related": ["系统论·存量与流量", "复杂性科学·自组织"]
  },
  {
    "id": "thermodynamics.open-systems",
    "label": "熵与热力学·开放系统",
    "applicable_scenarios": ["决定研发团队何时引入外部评审", "为长期服务老客户的产品收集新用户反馈"],
    "limitations": ["开放前先划定保密范围和筛选标准，再比较外部信息带来的纠错收益与处理成本。"],
    "related": ["系统论·系统边界", "信息论·信噪比"]
  },
  {
    "id": "thermodynamics.maxwells-demon",
    "label": "熵与热力学·麦克斯韦妖",
    "applicable_scenarios": ["比较人工分派和自动分派客服工单的成本", "决定投稿初审需要收集哪些信息"],
    "limitations": ["核算筛选收益时要扣除信息采集、规则维护和误筛后重新处理的成本。"],
    "related": ["信息论·信道容量", "函数思维·边际"]
  },
  {
    "id": "thermodynamics.free-energy",
    "label": "熵与热力学·自由能",
    "applicable_scenarios": ["核算本周能抽调多少人手支援交付", "盘点紧急付款前能动用的现金"],
    "limitations": ["按任务截止日扣除已承诺、受限和来不及调拨的资源，避免把账面余额全算进去。"],
    "related": ["金融学·流动性", "工程学·约束与权衡"]
  },
  {
    "id": "thermodynamics.irreversibility",
    "label": "熵与热力学·不可逆性",
    "applicable_scenarios": ["决定迁移后何时删除旧数据库", "评估拆除旧产线前是否保留试产能力"],
    "limitations": ["先演练恢复步骤并估算耗时和损失，再区分无法恢复与恢复代价过高。"],
    "related": ["工程学·冗余设计", "工程学·故障模式分析"]
  },
  {
    "id": "systems.elements-connections-purpose",
    "label": "系统论·要素-连接-目标",
    "applicable_scenarios": ["排查客服增员后投诉仍然积压的原因", "分析销售承诺与交付能力为何脱节"],
    "limitations": ["从实际考核和资源分配核对团队追求的目标，避免只看组织图和口号。"],
    "related": ["系统论·结构决定行为", "经济学·激励机制"]
  },
  {
    "id": "systems.feedback-loops",
    "label": "系统论·正/负反馈回路",
    "applicable_scenarios": ["分析用户推荐如何带来更多推荐者", "排查反复补货却时常缺货的原因"],
    "limitations": ["先追踪结果怎样反过来改变起因，只有单向影响时不能认定存在反馈回路。"],
    "related": ["系统论·时间延迟", "复杂性科学·网络效应"]
  },
  {
    "id": "systems.stocks-and-flows",
    "label": "系统论·存量与流量",
    "applicable_scenarios": ["按新增和解决工单数估计积压量", "核对每月收付款与账户余额变化"],
    "limitations": ["流入和流出须按同一时段、同一单位计算，并用期初和期末存量核对差额。"],
    "related": ["会计学·三张表联动", "函数思维·指数与复利"]
  },
  {
    "id": "systems.time-delays",
    "label": "系统论·时间延迟",
    "applicable_scenarios": ["决定广告投放多久后评估成交效果", "安排新员工培训后的独立上岗评估"],
    "limitations": ["按行动批次追踪结果并预设复查日期，超期仍无改善时应重查因果假设。"],
    "related": ["系统论·正/负反馈回路", "概率统计·相关≠因果"]
  },
  {
    "id": "systems.leverage-points",
    "label": "系统论·系统杠杆点",
    "applicable_scenarios": ["在增加审批人和下放审批权之间取舍", "比较增设质检岗与调整计件奖励的效果"],
    "limitations": ["改变规则前先小范围试行，同时观察目标指标和转移给其他环节的负担。"],
    "related": ["矛盾论·主要矛盾与次要矛盾", "经济学·激励机制"]
  },
  {
    "id": "systems.system-traps",
    "label": "系统论·系统陷阱",
    "applicable_scenarios": ["追查团队为何反复靠加班赶工", "分析多个部门抢占共享设备的原因"],
    "limitations": ["先还原各方短期获益和长期代价如何相互强化，单次失误不足以判定系统陷阱。"],
    "related": ["经济学·外部性", "系统论·正/负反馈回路"]
  },
  {
    "id": "systems.boundaries",
    "label": "系统论·系统边界",
    "applicable_scenarios": ["测算外包后内部协调与返工的成本", "评估自助结账给顾客增加的操作时间"],
    "limitations": ["逐项列出被排除的参与者和成本，优先纳入足以改变决策的影响。"],
    "related": ["经济学·外部性", "资本论·价值创造—传递—获取三段分析"]
  },
  {
    "id": "systems.structure-drives-behavior",
    "label": "系统论·结构决定行为",
    "applicable_scenarios": ["调查换人后仍发生的交接遗漏", "排查销售员普遍偏向短期订单的原因"],
    "limitations": ["比较不同人在同一岗位和同一人在不同规则下的表现，再区分制度影响与个人差异。"],
    "related": ["经济学·激励机制", "历史学·结构与个人"]
  },
  {
    "id": "engineering.modularity",
    "label": "工程学·分解与模块化",
    "applicable_scenarios": ["拆分经常一起出错的导入和校验流程", "为更换支付服务商设计独立接口"],
    "limitations": ["用一次真实变更检查需要同步改动的模块数量，若依赖反而增多就重新划分边界。"],
    "related": ["系统论·系统边界", "工程学·复用与标准化"]
  },
  {
    "id": "engineering.redundancy",
    "label": "工程学·冗余设计",
    "applicable_scenarios": ["为订单服务安排备用数据库", "给只有一人掌握的关键岗位安排替补"],
    "limitations": ["检查主备是否依赖同一故障点，并在主方案不可用时实际演练切换。"],
    "related": ["工程学·故障模式分析", "熵与热力学·不可逆性"]
  },
  {
    "id": "engineering.reuse-and-standardization",
    "label": "工程学·复用与标准化",
    "applicable_scenarios": ["为多个项目提取共用的日期处理组件", "统一门店交接时的库存核对清单"],
    "limitations": ["把各场景的例外逐项列出，若适配例外比单独维护更费力就缩小共用范围。"],
    "related": ["工程学·分解与模块化", "矛盾论·矛盾的特殊性"]
  },
  {
    "id": "engineering.mvp-iteration",
    "label": "工程学·MVP与快速迭代",
    "applicable_scenarios": ["用人工接单验证预约服务需求", "用小样本原型验证重写工具能否提速"],
    "limitations": ["试验前写清哪些结果会推翻核心假设，并保留安全和数据完整性所需的检查。"],
    "related": ["现代哲学·可证伪性", "实践论·实践-认识-再实践-再认识"]
  },
  {
    "id": "engineering.robustness",
    "label": "工程学·鲁棒性",
    "applicable_scenarios": ["测试网络间歇中断时表单能否保存", "核对原料延迟到货时生产计划能否兑现"],
    "limitations": ["明确可承受的扰动范围和最低服务要求，单次正常运行无法证明方案能抵抗波动。"],
    "related": ["工程学·故障模式分析", "投资大师思维模型·安全边际"]
  },
  {
    "id": "engineering.constraints-and-tradeoffs",
    "label": "工程学·约束与权衡",
    "applicable_scenarios": ["在固定交付日下决定删减哪些功能", "在有限电池容量下平衡采样频率与续航"],
    "limitations": ["先区分不可突破的底线和可协商的偏好，排除越过底线的方案后再比较得失。"],
    "related": ["经济学·机会成本", "矛盾论·两点论与重点论"]
  },
  {
    "id": "engineering.failure-mode-analysis",
    "label": "工程学·故障模式分析",
    "applicable_scenarios": ["给上线前的支付异常测试排优先级", "检查冷链运输中容易漏报的温控故障"],
    "limitations": ["对后果严重且难以及时发现的故障单独审查，避免粗略的概率评分掩盖风险。"],
    "related": ["概率统计·基础概率", "工程学·冗余设计"]
  },
  {
    "id": "functions.input-output-mapping",
    "label": "函数思维·输入-输出映射",
    "applicable_scenarios": ["拆解工厂日产量受哪些工序影响", "梳理报名人数与曝光量和报名完成率的关系"],
    "limitations": ["区分可控输入和外部条件，未用实际数据验证前只列候选变量，不给出精确权重。"],
    "related": ["函数思维·变量分离", "系统论·要素-连接-目标"]
  },
  {
    "id": "functions.variable-isolation",
    "label": "函数思维·变量分离",
    "applicable_scenarios": ["固定流量来源测试不同页面标题", "用同一份数据比较两种排序算法的耗时"],
    "limitations": ["若某项改动的效果随另一项条件变化，应补做组合对照，再判断哪个因素更重要。"],
    "related": ["概率统计·相关≠因果", "概率统计·辛普森悖论"]
  },
  {
    "id": "functions.exponential-growth-and-compounding",
    "label": "函数思维·指数与复利",
    "applicable_scenarios": ["比较收益再投入与定期提取的长期差异", "估算老用户持续邀请新用户时的增长"],
    "limitations": ["先确认新增量能参与下一轮增长，再检验增长率下降或中途退出时结果如何变化。"],
    "related": ["系统论·正/负反馈回路", "函数思维·S曲线"]
  },
  {
    "id": "functions.marginal-analysis",
    "label": "函数思维·边际",
    "applicable_scenarios": ["判断是否值得再增加一班配送", "比较多一小时复习投给不同科目的收益"],
    "limitations": ["比较下一单位投入的新增收益与新增成本，若跨过扩容门槛还要计入整笔扩容费用。"],
    "related": ["经济学·机会成本", "工程学·约束与权衡"]
  },
  {
    "id": "functions.extrema-and-inflection-points",
    "label": "函数思维·极值与拐点",
    "applicable_scenarios": ["寻找使订单总利润最高的折扣幅度", "判断新增用户的增长速度何时开始放缓"],
    "limitations": ["分别核对指标和增速的变化方向，增速回落时指标本身仍可能上升。"],
    "related": ["函数思维·边际", "系统论·存量与流量"]
  },
  {
    "id": "functions.s-curve",
    "label": "函数思维·S曲线",
    "applicable_scenarios": ["判断现有产品的用户覆盖是否接近饱和", "决定技能进步放缓后何时尝试新练法"],
    "limitations": ["先排查短期波动、渠道中断和测量口径变化，再把持续放缓视为接近平台期的信号。"],
    "related": ["函数思维·极值与拐点", "脑科学·刻意练习"]
  },
  {
    "id": "functions.convexity-and-concavity",
    "label": "函数思维·凸性与凹性",
    "applicable_scenarios": ["比较小额多次试销与一次大批进货的损益", "评估固定报酬且承担延期赔偿的合同风险"],
    "limitations": ["比较同等幅度的有利和不利波动后，还要核对多次试错的累计损失是否超过承受上限。"],
    "related": ["概率统计·期望值", "金融学·风险收益对称"]
  },
  {
    "id": "complexity.emergence",
    "label": "复杂性科学·涌现",
    "applicable_scenarios": ["排查没有事故却反复出现的堵车", "分析各部门按时交付但项目整体延期的原因"],
    "limitations": ["先追踪个体间的互动，若单个故障已能解释全局现象，就不必诉诸涌现。"],
    "related": ["复杂性科学·自组织", "系统论·结构决定行为"]
  },
  {
    "id": "complexity.self-organization",
    "label": "复杂性科学·自组织",
    "applicable_scenarios": ["设计开源社区的任务认领规则", "让志愿者根据值班缺口自行换班"],
    "limitations": ["试行自主分工时记录无人认领的任务，并为关键空缺指定兜底人。"],
    "related": ["经济学·激励机制", "系统论·系统杠杆点"]
  },
  {
    "id": "complexity.chaos-and-butterfly-effect",
    "label": "复杂性科学·混沌与蝴蝶效应",
    "applicable_scenarios": ["评估天气预报能支撑多远的活动安排", "比较交通仿真中初始车距微调后的拥堵走势"],
    "limitations": ["先固定外部条件并微调初值做对照，单次预测失准不足以证明系统混沌。"],
    "related": ["函数思维·变量分离", "工程学·鲁棒性"]
  },
  {
    "id": "complexity.power-law",
    "label": "复杂性科学·幂律分布",
    "applicable_scenarios": ["评估店铺营收对少数爆款的依赖", "核查少数热门页面对站点流量均值的影响"],
    "limitations": ["头部集中只能提示分布偏斜，外推极端值前还需比较其他长尾分布的拟合。"],
    "related": ["概率统计·期望值", "社会网络学·中心度"]
  },
  {
    "id": "complexity.phase-transition",
    "label": "复杂性科学·相变与临界点",
    "applicable_scenarios": ["压测请求量增加到何处会引发排队激增", "观察社区争论何时从局部扩散到全站"],
    "limitations": ["一次突增可能源于外部冲击，先比较多轮相近负载下的响应和恢复过程。"],
    "related": ["系统论·正/负反馈回路", "矛盾论·矛盾双方的转化条件"]
  },
  {
    "id": "complexity.network-effects",
    "label": "复杂性科学·网络效应",
    "applicable_scenarios": ["决定二手交易平台先在哪个城区聚集买卖双方", "检验协作工具新增同事后老用户是否更常使用"],
    "limitations": ["排除补贴和推广影响后，再看新增用户是否改善老用户的匹配或协作体验。"],
    "related": ["社会网络学·网络密度与冗余", "经济学·外部性"]
  },
  {
    "id": "complexity.fractals-and-self-similarity",
    "label": "复杂性科学·分形与自相似",
    "applicable_scenarios": ["比较小组和部门之间反复出现的审批瓶颈", "核对不同时间尺度下客流高峰的形态"],
    "limitations": ["跨尺度迁移做法前要核实产生模式的机制，外观相似不足以证明机制相同。"],
    "related": ["系统论·系统边界", "矛盾论·矛盾的特殊性"]
  },
  {
    "id": "statistics.bayesian-updating",
    "label": "概率统计·贝叶斯更新",
    "applicable_scenarios": ["根据试销订单修正新品需求判断", "用新增日志调整各个故障原因的排查顺序"],
    "limitations": ["核实证据是否同源，避免把同一条消息的多次转述当作独立证据反复更新。"],
    "related": ["概率统计·基础概率", "认知心理学·确认偏误"]
  },
  {
    "id": "statistics.base-rate",
    "label": "概率统计·基础概率",
    "applicable_scenarios": ["结合历史故障率判断告警有多可信", "参考同类岗位的录取比例安排投递量"],
    "limitations": ["先核对统计对象、时间范围和分母，旧流程下的发生率未必适用于新流程。"],
    "related": ["概率统计·贝叶斯更新", "认知心理学·可得性启发"]
  },
  {
    "id": "statistics.law-of-large-numbers",
    "label": "概率统计·大数定律",
    "applicable_scenarios": ["判断新店首批访客的转化率能否代表常态", "比较不同样本量下配送平均耗时的波动"],
    "limitations": ["先检查抽样范围和重复观测，若只调查回头客，问卷再多也无法代表全部顾客。"],
    "related": ["概率统计·幸存者偏差", "实践论·感性认识到理性认识的飞跃"]
  },
  {
    "id": "statistics.regression-to-the-mean",
    "label": "概率统计·均值回归",
    "applicable_scenarios": ["评估只给低分学员补课后的成绩回升", "判断销售冠军下月业绩回落是否值得干预"],
    "limitations": ["选取起点同样极端的对照组，再把超出自然回落或反弹的差异纳入效果评估。"],
    "related": ["概率统计·相关≠因果", "函数思维·变量分离"]
  },
  {
    "id": "statistics.survivorship-bias",
    "label": "概率统计·幸存者偏差",
    "applicable_scenarios": ["复盘创业经验时追查已经停业的同行", "评估课程效果时纳入中途退课的学员"],
    "limitations": ["从最初参与者名单追踪去向，将无法联系者单列，避免擅自判定其成败。"],
    "related": ["概率统计·基础概率", "历史学·辉格史观批判"]
  },
  {
    "id": "statistics.correlation-and-causation",
    "label": "概率统计·相关≠因果",
    "applicable_scenarios": ["检验使用新功能是否让用户留得更久", "判断培训参与度与工作表现为何同时提升"],
    "limitations": ["先核对时间顺序和共同影响因素，缺乏可信对照时只报告关联。"],
    "related": ["函数思维·变量分离", "历史学·多重因果"]
  },
  {
    "id": "statistics.expected-value",
    "label": "概率统计·期望值",
    "applicable_scenarios": ["比较不同投标项目的中标机会与准备成本", "权衡设备预防性维护开销与停机损失"],
    "limitations": ["算完平均收益还要检查最坏损失，单次失败就无法继续时不能只按期望值排序。"],
    "related": ["金融学·风险收益对称", "投资大师思维模型·安全边际"]
  },
  {
    "id": "statistics.simpsons-paradox",
    "label": "概率统计·辛普森悖论",
    "applicable_scenarios": ["追查各渠道转化率上升但全站下滑的原因", "按工单难度复核客服团队的处理速度排名"],
    "limitations": ["先按业务机制选分组变量并比较各组权重，避免反复切分直到找到想要的趋势。"],
    "related": ["概率统计·相关≠因果", "函数思维·变量分离"]
  },
  {
    "id": "statistics.gamblers-fallacy",
    "label": "概率统计·赌徒谬误",
    "applicable_scenarios": ["判断连续抛出正面后反面的概率", "辨别抽奖连败后加注的理由是否成立"],
    "limitations": ["先查是否有保底、无放回抽取等规则，只有独立且概率固定时才能忽略前次结果。"],
    "related": ["概率统计·大数定律", "认知心理学·损失厌恶"]
  },
  {
    "id": "information.shannon-entropy",
    "label": "信息论·香农熵",
    "applicable_scenarios": ["比较不同问卷选项能否区分受访者", "评估每日状态报告中哪些字段几乎不变"],
    "limitations": ["删除低熵字段前先检查罕见取值的后果，低频异常也可能需要立即处置。"],
    "related": ["信息论·信息即意外", "工程学·故障模式分析"]
  },
  {
    "id": "information.signal-to-noise-ratio",
    "label": "信息论·信噪比",
    "applicable_scenarios": ["合并重复告警以突出待处理故障", "精简周报让负责人快速找出待决事项"],
    "limitations": ["按接收者要做的决定区分信号和噪音，删减后用历史案例检查是否漏掉关键信息。"],
    "related": ["语言表达·听众适配", "信息论·信道容量"]
  },
  {
    "id": "information.redundancy",
    "label": "信息论·冗余度",
    "applicable_scenarios": ["安排停机通知的备用渠道和回执", "交接班时让接班人复述尚未处理的风险"],
    "limitations": ["检查备用渠道是否依赖同一系统，并用实际确认率判断重复通知是否有用。"],
    "related": ["工程学·冗余设计", "信息论·信噪比"]
  },
  {
    "id": "information.coding-and-compression",
    "label": "信息论·编码与压缩",
    "applicable_scenarios": ["把长篇研究报告压缩成一页决策摘要", "为手机界面上的常见操作设计短标签"],
    "limitations": ["请目标读者复述摘要中的适用条件和例外，若理解偏离原意就补回限定语。"],
    "related": ["语言表达·金字塔原理", "语言表达·费曼技巧"]
  },
  {
    "id": "information.surprisal",
    "label": "信息论·信息即意外",
    "applicable_scenarios": ["在复盘会上突出实测与预期差距最大的结果", "用反直觉案例引出课堂讨论"],
    "limitations": ["先记录受众原来的预期，再核验意外结果的来源，避免把惊讶程度当作可信度。"],
    "related": ["脑科学·大脑是预测机器", "概率统计·贝叶斯更新"]
  },
  {
    "id": "information.channel-capacity",
    "label": "信息论·信道容量",
    "applicable_scenarios": ["安排短会中必须当场决定的议题", "拆分新员工首日需要掌握的操作步骤"],
    "limitations": ["用复述或实际操作检查接收效果，不能从讲完的页数推断对方理解了多少。"],
    "related": ["信息论·编码与压缩", "语言表达·电梯演讲"]
  },
  {
    "id": "neuroscience.triune-brain",
    "label": "脑科学·三重大脑",
    "applicable_scenarios": ["在争执升级时判断是否暂缓讨论方案", "安排投诉沟通中倾听与解释的先后顺序"],
    "limitations": ["仅作区分情绪与推理需求的比喻，勿据此推断脑区活动或给当事人贴标签。"],
    "related": ["认知心理学·系统1/系统2", "回到真实世界·地图不是疆域"]
  },
  {
    "id": "neuroscience.neuroplasticity",
    "label": "脑科学·神经可塑性",
    "applicable_scenarios": ["用分段练习纠正长期形成的打字指法", "为外语发音训练安排重复练习和回听"],
    "limitations": ["用隔一段时间后的独立表现检验学习效果，练习次数本身不能证明神经通路改变。"],
    "related": ["脑科学·刻意练习", "生理学·用进废退"]
  },
  {
    "id": "neuroscience.dopamine-reward-circuit",
    "label": "脑科学·多巴胺奖赏回路",
    "applicable_scenarios": ["追踪睡前反复刷新消息的触发点", "评估关闭随机推送后查看手机的次数"],
    "limitations": ["分别记录想点开的冲动和使用后的满足感，不能仅凭点击次数推断多巴胺水平。"],
    "related": ["自我管理·习惯回路", "心理学·自我决定论"]
  },
  {
    "id": "neuroscience.peak-end-rule",
    "label": "脑科学·峰终定律",
    "applicable_scenarios": ["复盘一次售后服务中最难忘的环节", "设计课程收尾并回访学员记住的内容"],
    "limitations": ["将事后回忆与过程记录对照，结尾的好评不能抵消长时间等待造成的损失。"],
    "related": ["认知心理学·可得性启发", "语言表达·故事弧线"]
  },
  {
    "id": "neuroscience.deliberate-practice",
    "label": "脑科学·刻意练习",
    "applicable_scenarios": ["针对演讲中反复卡顿的转场做录像复练", "从编程错题中挑出边界条件单独训练"],
    "limitations": ["先确定可观察的错误和反馈标准，再用陌生任务检验进步，避免只练熟原题。"],
    "related": ["工程学·分解与模块化", "自我管理·复盘机制"]
  },
  {
    "id": "neuroscience.flow",
    "label": "脑科学·心流",
    "applicable_scenarios": ["为练琴者挑选难度合适的曲段", "给长时间写作设置阶段目标和反馈点"],
    "limitations": ["根据分心、挫败和完成情况逐步调难度，避免用固定百分比推算个人最佳挑战。"],
    "related": ["心理学·自我决定论", "自我管理·精力管理"]
  },
  {
    "id": "neuroscience.predictive-processing",
    "label": "脑科学·大脑是预测机器",
    "applicable_scenarios": ["让学生先预测实验结果再解释偏差", "用用户点击前的预期排查界面误操作"],
    "limitations": ["提前记录预测并在揭示结果后追问原因，只制造意外无法证明对方修正了理解。"],
    "related": ["信息论·信息即意外", "概率统计·贝叶斯更新"]
  },
  {
    "id": "physiology.homeostasis",
    "label": "生理学·内稳态",
    "applicable_scenarios": ["观察日常活动结束后心率如何回落", "比较不同环境温度下出汗与体温变化"],
    "limitations": ["记录扰动前后的变化过程，单次测量不足以推断个人调节范围或诊断异常。"],
    "related": ["系统论·正/负反馈回路", "系统论·时间延迟"]
  },
  {
    "id": "physiology.supercompensation",
    "label": "生理学·应激与超量恢复",
    "applicable_scenarios": ["安排跑步训练中高强度日和休息日", "复盘连续训练后成绩下降与疲劳的关系"],
    "limitations": ["若疲劳持续且表现下降，先暂停加量并评估恢复，勿把每次疲劳都视作进步前兆。"],
    "related": ["系统论·时间延迟", "自我管理·精力管理"]
  },
  {
    "id": "physiology.circadian-rhythm",
    "label": "生理学·昼夜节律",
    "applicable_scenarios": ["比较早晚写作时的专注程度", "评估轮班调整前后的清醒程度与差错记录"],
    "limitations": ["比较不同时段时同步记录睡眠时长和任务难度，避免把缺觉影响归为个人节律。"],
    "related": ["函数思维·变量分离", "自我管理·精力管理"]
  },
  {
    "id": "physiology.use-and-disuse",
    "label": "生理学·用进废退",
    "applicable_scenarios": ["评估停练后原有运动技能的保留程度", "为不常使用的外语口语安排维持练习"],
    "limitations": ["用相同任务复测保持程度，再调整练习间隔，避免把一次生疏当成永久退化。"],
    "related": ["脑科学·神经可塑性", "函数思维·边际"]
  },
  {
    "id": "physiology.hormesis",
    "label": "生理学·毒物兴奋效应",
    "applicable_scenarios": ["比较不同日常运动负荷下的恢复记录", "审查宣称低剂量刺激有益的健康报道"],
    "limitations": ["先核对具体刺激、剂量和适用人群的证据，切勿据此自行尝试有害物质或极端暴露。"],
    "related": ["函数思维·极值与拐点", "生理学·应激与超量恢复"]
  }
]


## `references/02-society-economy-business.md`（21 KB）

# 跨学科思维模型参考 · 02 社会经济与商业

> 使用说明：本文件是 cross-disciplinary-models 技能参考库的「社会·经济·商业」组，覆盖认知心理学、社会网络学、金融学、心理学、语言表达、经济学、人类学、营销学、历史学、会计学共 10 个模块。
> 当分析任务涉及人的决策与动机、市场与商业运作、组织与网络传播、表达与说服、历史演化、财务判断等议题时加载查阅。
> 每个模型给出「一句话原理 + 可直接套用的提问模板」，分析时先扫描各模块的提问，命中即深入，不命中即跳过，避免为用模型而用模型。

---

## 模块1：认知心理学

**一句话定位**：揭示人类大脑在进化中形成的快捷判断机制，解释人为什么会系统性地「想错」。

**核心模型**：

- **系统1/系统2**：人脑有直觉快思考（系统1）与理性慢思考（系统2）两套机制，多数决策由系统1自动完成 → 分析时的提问：「这个判断是直觉自动给出的，还是经过慢思考验证的？哪个环节容易被直觉劫持？」
- **锚定效应**：先接触的数字或信息会成为后续判断的基准点，即使它无关或荒谬 → 分析时的提问：「对方给出的第一个数字/参照物是什么？它在多大程度上扭曲了后续估值？」
- **损失厌恶**：失去某物的痛苦约为得到同等之物快感的 2 倍，人对损失比对收益敏感 → 分析时的提问：「这个方案被感知为『获得』还是『失去』？能否把成本框架改写成避免损失？」
- **确认偏误**：人倾向寻找、记忆支持既有观点的证据，忽视反证 → 分析时的提问：「我们是在寻找真相，还是在为已有结论收集证据？什么证据会推翻当前假设？」
- **可得性启发**：越容易想起的案例被认为越常见，记忆鲜明度替代了真实概率 → 分析时的提问：「这个风险判断是基于统计数据，还是基于最近/最轰动的案例？」
- **框架效应**：同一事实用不同方式表述（收益/损失、存活率/死亡率）会导致不同选择 → 分析时的提问：「换一种表述方式，受众的决策会反转吗？当前框架是谁设定的、利于谁？」
- **禀赋效应**：人一旦拥有某物就会高估其价值，『我的』比『同样的』更值钱 → 分析时的提问：「用户不愿放弃现状，是因为现状真的好，还是仅仅因为『已经拥有』？」
- **峰终定律**（补充）：人对一段体验的记忆取决于峰值时刻与结束时刻，而非全程平均 → 分析时的提问：「这段体验的峰值和结尾设计在哪里？用户记住的会是哪一刻？」

**典型适用场景**：分析用户/消费者决策中的非理性行为；设计谈判、定价、说服策略；复盘自己或团队的判断失误。

**常见误用**：把行为偏差当作嘲讽他人「不理性」的标签，而忽视自己也同样中招；罗列偏差清单却不落到具体决策环节的干预设计。

---

## 模块2：社会网络学

**一句话定位**：把人际关系看成节点与连接构成的网络，用结构位置而非个体属性解释影响力与机会。

**核心模型**：

- **结构洞**：两个不互通群体之间的空隙即结构洞，占据桥接位置者掌握信息差与控制权 → 分析时的提问：「这个网络里哪些群体彼此隔绝？谁/什么位置能桥接它们并从中获益？」
- **强弱连接**：强连接提供信任与情感支持，弱连接带来异质信息与新机会（找工作多靠弱连接）→ 分析时的提问：「要解决的问题缺的是信任还是新信息？该激活强连接还是拓展弱连接？」
- **中心度**：度中心度（连接多）、中介中心度（卡位要冲）、特征向量中心度（连接重要的人）衡量不同类型的权力 → 分析时的提问：「网络中真正的关键节点是谁？他的权力来自连接数量、卡位还是连接对象的质量？」
- **小世界效应**：任何两个人之间平均只需约 6 步即可连接，短路径让信息与病毒传播极快 → 分析时的提问：「从这个起点出发，几步能触达目标人群？最短传播路径经过哪些超级节点？」
- **传播三法则**：个别人物法则（关键人）、附着力法则（信息粘性）、环境威力法则（情境触发）共同决定能否引爆 → 分析时的提问：「这次传播失败，是缺关键人物、信息不够粘，还是环境时机没到？」
- **网络密度与冗余**（补充）：高密度网络信任强但信息同质化，低密度网络信息新但协作难 → 分析时的提问：「这个团队的网络是过度封闭形成回音室，还是过度松散导致信任不足？」

**典型适用场景**：分析信息/病毒/口碑如何扩散；评估个人或组织在网络中的位置价值；设计社群运营与裂变增长策略。

**常见误用**：把「认识人多」等同于网络价值，忽视结构位置与连接质量；用静态快照分析网络，忽视连接的动态建立与衰减。

---

## 模块3：金融学

**一句话定位**：研究资金如何在时间与风险两个维度上定价与配置，核心是「不确定性下的资源跨期交换」。

**核心模型**：

- **风险收益对称**：预期收益是对承担风险的补偿，不存在免费的午餐，高收益必然对应高风险 → 分析时的提问：「这个『低风险高回报』的机会，隐藏的风险被转移到谁身上了？」
- **杠杆**：用少量本金撬动大额资本，同时放大收益与亏损，是加速器而非发动机 → 分析时的提问：「当前杠杆倍数下，多大的反向波动会导致爆仓/断裂？最坏情形能否承受？」
- **流动性**：资产能多快以合理价格变现；流动性溢价平时被忽视，危机时流动性瞬间消失 → 分析时的提问：「这笔资产在急需变现时打几折能卖出？现金流能否撑过流动性枯竭期？」
- **时间价值与贴现**：未来的钱不如今天的钱值钱，用贴现率把未来现金流折算为现值 → 分析时的提问：「把未来承诺的收益按合理贴现率折回今天还值多少？贴现率假设是否激进？」
- **周期**：信贷、库存、资本开支等力量使经济呈周期波动，繁荣孕育萧条，反之亦然 → 分析时的提问：「当前处于周期的哪个位置？哪些信号表明趋势即将反转而非延续？」
- **反身性**：参与者的认知会改变市场基本面，基本面又反过来强化认知，形成自我实现/自我毁灭循环 → 分析时的提问：「当前的上涨/下跌是否正在改变基本面本身？反馈回路在自我加强还是趋于衰竭？」
- **期限错配**（补充）：用短期负债支持长期资产是金融脆弱性的经典来源 → 分析时的提问：「这个主体的资金来源与用途在期限上匹配吗？短钱长用的断裂点在哪？」

**典型适用场景**：评估投资/创业项目的风险收益结构；判断企业与个人的资金链健康度；理解泡沫形成与破裂的机制。

**常见误用**：用过去收益率线性外推未来，忽视周期与反转；只看收益指标，不看杠杆、流动性与最坏情形。

---

## 模块4：心理学

**一句话定位**：理解个体行为背后的动机结构与心理防御逻辑，回答「人真正想要什么、为什么在自我矛盾中行动」。

**核心模型**：

- **马斯洛需求层次**：需求从生理、安全、归属、尊重到自我实现逐级上升，低层未满足时高层动机难以激活 → 分析时的提问：「这个人群当前最紧迫的需求在哪一层？产品在解决低层焦虑还是高层追求？」
- **自我决定论**：内在动机由自主感、胜任感、归属感三要素支撑，外在奖励可能挤出内在动机 → 分析时的提问：「这个激励机制在滋养还是破坏自主/胜任/归属？奖励停掉后行为还会持续吗？」
- **心流**：挑战与能力匹配时人进入全神投入的最优体验，挑战过高则焦虑、过低则无聊 → 分析时的提问：「任务难度与参与者能力的比值是否落在心流通道内？如何动态调节难度？」
- **认知失调**：行为与信念冲突时人会感到不适，往往通过改变认知而非改变行为来缓解 → 分析时的提问：「对方在用什么说辞合理化与信念矛盾的行为？让他承认事实需要多大代价？」
- **防御机制**：压抑、投射、合理化、否认等无意识策略保护自我免受焦虑，但扭曲现实感知 → 分析时的提问：「这种激烈反应背后防御的是什么？他是在回应事实，还是在防御某种威胁感？」
- **成长型思维**（补充）：相信能力可成长的人拥抱挑战，相信能力固定的人回避失败 → 分析时的提问：「这个组织/个人把失败解读为能力判决，还是学习反馈？」

**典型适用场景**：分析个人与团队的真实动机与内耗来源；设计产品/游戏/学习中的投入机制；理解他人（及自己）的非理性坚持与抗拒。

**常见误用**：把马斯洛层次当作严格阶梯，忽视需求可以并行与倒退；用心理学术语给他人贴标签，替代对具体情境的分析。

---

## 模块5：语言表达

**一句话定位**：把思想组织成受众能高效接收的结构，让表达的效果等于思考的深度。

**核心模型**：

- **金字塔原理**：结论先行、以上统下、归类分组、逻辑递进，先说答案再给支撑 → 分析时的提问：「核心结论能否一句话说清并放在最前？下面的论据是否相互独立、完全穷尽（MECE）？」
- **SCQA框架**：用情境(S)-冲突(C)-疑问(Q)-回答(A)的叙事结构引出观点，制造认知张力 → 分析时的提问：「听众已接受的背景是什么？打破平静的冲突是什么？他们心里自然浮现的问题是什么？」
- **故事弧线**：平凡世界→遭遇挑战→低谷挣扎→转折顿悟→蜕变归来，大脑对故事结构的记忆远强于对观点的记忆 → 分析时的提问：「要传递的观点能否装进一个『主角遇冲突并改变』的故事？情感低谷和高潮放在哪？」
- **费曼技巧**：能用简单语言向外行讲明白才算真正理解；讲不清的地方就是理解的缺口 → 分析时的提问：「能否不用任何术语向一个 12 岁孩子解释这个概念？卡壳之处在哪里？」
- **电梯演讲**：30 秒内说清「为谁、解决什么、凭什么不同」，用一句话价值主张抓住注意力 → 分析时的提问：「如果只有 30 秒，砍掉所有铺垫后剩下的那一句话是什么？」
- **听众适配**（补充）：同一内容须按听众的知识背景与利益关切重构表达 → 分析时的提问：「对方最关心什么、已知什么？我的表达起点应设在他认知地图的哪一点？」

**典型适用场景**：撰写报告、方案与演讲前的结构自检；向不同背景听众解释复杂问题；诊断「内容好但没人听进去」的表达失败。

**常见误用**：套用结构模板却内容空洞，形式完整掩盖思考不足；结论先行变成只给结论不给推理，丧失说服力。

---

## 模块6：经济学

**一句话定位**：研究稀缺资源下的选择逻辑：任何东西都有代价，人在激励下做出反应。

**核心模型**：

- **供需**：价格由供给与需求的交点决定，短缺与过剩都会推动价格回归均衡 → 分析时的提问：「当前价格异动背后，是需求侧变了、供给侧变了，还是两者间的传导被卡住了？」
- **机会成本**：任何选择的真实成本是被放弃的最佳替代选项，而非账面支出 → 分析时的提问：「把同样的时间/资金/精力投到次优选项上能得到什么？这个选择真的比它更好吗？」
- **边际分析**：决策应比较「再多一单位」的成本与收益，最优解在边际收益等于边际成本处 → 分析时的提问：「下一份投入带来的增量回报是多少？从哪一刻起继续投入开始不划算？」
- **比较优势**：即使全面落后，专注于相对劣势最小的领域并交换，双方都能获益 → 分析时的提问：「各方的相对（而非绝对）优势在哪里？当前分工是否违反了比较优势？」
- **激励机制**：人会对激励做出反应，且常以设计者意想不到的方式钻空子 → 分析时的提问：「这个制度实际奖励的行为是什么？会不会出现『指标达成、目标落空』的扭曲？」
- **沉没成本**：已投入且无法收回的成本不应影响未来决策，但人常被它绑架 → 分析时的提问：「如果今天从零开始还会做这个选择吗？继续投入的理由是新价值还是不甘心？」
- **理性人假设与行为经济学修正**：经典模型假设人完全理性自利，行为经济学用有限理性、双曲贴现、损失厌恶修正它 → 分析时的提问：「按理性人假设人们应该怎么做？实际偏差在哪里、由哪种系统性偏误造成？」
- **外部性**（补充）：交易双方之外的第三方承担了成本或获得了收益，市场价格对此失灵 → 分析时的提问：「这笔交易中谁没上桌却在买单/受益？外部性该如何内部化？」

**典型适用场景**：评估商业决策与政策设计的成本收益；解释价格现象与资源配置扭曲；预判制度/规则设计引发的实际行为。

**常见误用**：假设人是完全理性的计算机器，忽视心理与制度约束；只算显性账，漏掉机会成本、外部性与长期边际变化。

---

## 模块7：人类学

**一句话定位**：悬置自己的文化预设，深入他者的世界理解「他们为什么觉得理所当然」，看见文化的隐形规则。

**核心模型**：

- **他者视角**：把陌生群体当作有自己完整逻辑的世界来理解，而非用「落后/怪异」来评判 → 分析时的提问：「如果完全不带我的文化预设，这个行为在对方的意义系统里如何讲得通？」
- **田野调查/参与观察**：长期浸入现场、与被研究者共同生活，获得问卷与访谈触达不到的真实 → 分析时的提问：「我掌握的是对方『说的』还是『做的』？如果浸入现场一周，会推翻哪些假设？」
- **仪式与符号**：群体通过重复性仪式和共享符号确认身份、凝聚认同，功能远大于表面形式 → 分析时的提问：「这个群体的仪式和符号在确认什么身份边界？谁在维护、谁被排除在外？」
- **主位/客位视角**：主位（emic）是局内人自己的解释，客位（etic）是研究者的分析框架，两者需对照使用 → 分析时的提问：「局内人自己怎么解释这件事？我的外部框架会漏掉哪些他们才知道的意义？」
- **文化相对主义**（补充）：理解先于评判，文化实践需放在其自身语境中评估，但理解不等于放弃价值立场 → 分析时的提问：「我是在理解差异，还是已经在用我的标准打分？理解的边界和评判的起点各在哪里？」

**典型适用场景**：进入陌生市场/用户群体前的认知校准；分析组织亚文化、圈层文化与身份政治；检验调研结论是否被研究者预设污染。

**常见误用**：把「尊重差异」推向极端相对主义，丧失基本判断；短期浮光掠影的观察就声称「洞察了本质」，实为刻板印象换皮。

---

## 模块8：营销学

**一句话定位**：在目标顾客心智中建立并变现一个独特位置，连接「创造价值」与「让顾客感知到价值」。

**核心模型**：

- **定位（心智占位）**：竞争的战场不在产品而在顾客心智，成为某个品类的第一联想即获胜 → 分析时的提问：「消费者想到这个品类时第一个蹦出的名字是谁？我们能在哪个细分词上做到第一联想？」
- **STP**：市场细分(Segmentation)→目标选择(Targeting)→定位(Positioning)，先选战场再定打法 → 分析时的提问：「按什么维度切分市场最有区分度？我们明确放弃了哪些人群、主攻哪群人？」
- **4P/4C**：4P 从企业出发（产品/价格/渠道/推广），4C 从顾客出发（需求/成本/便利/沟通），互为镜像 → 分析时的提问：「我们的产品/定价/渠道/推广，翻译成顾客的收益/代价/便利/对话后分别是什么？」
- **AARRR增长漏斗**：获客(Acquisition)→激活(Activation)→留存(Retention)→收益(Revenue)→推荐(Referral)，逐层诊断漏点 → 分析时的提问：「漏斗哪一层转化率最低？把资源从获客移到留存/推荐，总账是否更划算？」
- **痛点-痒点-爽点**：痛点是恐惧（必须解决）、痒点是渴望（理想自我）、爽点是即时满足（立刻爽）→ 分析时的提问：「产品打中的是痛点的恐惧、痒点的向往，还是爽点的即时反馈？与竞品是否打在同一点上？」
- **品类创新**（补充）：与其在旧品类争份额，不如开创新品类并定义它，新品类的开创者天然是头部 → 分析时的提问：「能否重新定义一个品类词并占据它，而不是在旧品类里做『更好』的第 N 名？」

**典型适用场景**：新产品上市前的市场策略设计；增长停滞时逐层诊断漏斗；评估品牌传播的着力点与差异化空间。

**常见误用**：定位停留在广告语层面，没有产品与运营支撑；只看漏斗转化率数字，不追问每层用户的真实动机与流失原因。

---

## 模块9：历史学

**一句话定位**：用时间纵深对抗「当下主义」，在长周期与多因果中识别变化的节奏、惯性与转折点。

**核心模型**：

- **长时段视角**：区分事件（短时段）、局势（中时段）、结构（长时段），慢变量决定快变量的舞台 → 分析时的提问：「眼前的热点是事件层的噪音，还是结构层的位移？哪些慢变量正在悄悄改写规则？」
- **历史周期**：治乱兴衰、帝国起落、技术革命呈现可辨识的节奏，历史不重复但押韵 → 分析时的提问：「当前局面与历史上哪个阶段押韵？相似处的驱动力与不同处的约束各是什么？」
- **路径依赖**：早期偶然选择通过自我强化锁定后续演化方向，切换成本随时间递增 → 分析时的提问：「今天的格局是当下最优解，还是被历史偶然锁定的结果？解锁需要多大代价？」
- **辉格史观批判**：以今天的价值观剪裁历史、把历史写成通向今天的必然进步，是危险的倒放电影 → 分析时的提问：「我是不是在拿结果倒推必然性？当事人当时面对的真实选项和不确定性是什么？」
- **结构与个人**：大势（结构）约束个人选择，关键个人在转折点上也能撬动结构 → 分析时的提问：「这个结果是结构趋势的必然，还是关键人物的偶然？换个时点的同一个人还能成事吗？」
- **多重因果**（补充）：历史结果由长因、短因、导火索叠加而成，单一归因必然失真 → 分析时的提问：「把成因按『深层结构-中期趋势-直接导火索』分层后，各是什么？」

**典型适用场景**：判断行业/技术的长期趋势与转折点；复盘组织重大决策中的必然与偶然；警惕「这次不一样」与「历史必然如此」两种傲慢。

**常见误用**：机械套用历史类比，忽视约束条件的变化；用结果倒推原因，把幸存者的故事当作规律。

---

## 模块10：会计学

**一句话定位**：用结构化数字语言记录企业的经济活动，把「生意好不好」翻译成可核验的账目事实。

**核心模型**：

- **资产=负债+所有者权益**：会计恒等式，资产的每一块钱都有来源，不是欠别人的就是自己的 → 分析时的提问：「这家公司的资产里多大比例是借来的？扩张靠内生积累还是外部输血？」
- **三张表联动**：资产负债表是时点快照、利润表是期间成绩、现金流量表是血液流动，三者勾稽互证 → 分析时的提问：「利润表好看时现金流是否同步？资产扩张的资金来源在三张表里能否对得上？」
- **复式记账**：每笔交易至少在两个账户等额记录，有借必有贷，借贷必相等 → 分析时的提问：「这笔『收入』对应的另一笔记在哪里？钱进了哪个口袋、又从哪里出去？」
- **现金流为王**：利润是观点，现金流是事实；企业死于现金流断裂而非账面亏损 → 分析时的提问：「经营性现金流是否为正且与利润匹配？按当前烧钱速度还能撑几个月？」
- **净资产口径**：估值与健康状况取决于用哪个口径看资产，账面价值、重置成本、清算价值差异巨大 → 分析时的提问：「这里的『值钱』用的是哪个口径？按最保守的清算口径，资产还值多少？」
- **权责发生制 vs 收付实现制**（补充）：利润按权责发生制确认，现金按收付实现制流动，两者的时差是调节利润的空间 → 分析时的提问：「收入确认与现金到账隔了多久？应收账款/存货的异常增长是否在美化利润？」

**典型适用场景**：快速判断一家公司的财务健康与商业模式成色；识别利润造假与资金链风险；为投资/合作/竞争分析提供硬数据底座。

**常见误用**：只看利润表一个数字下结论，忽视现金流与资产负债结构；把账面数字当作经济真实，忽视会计政策选择与口径操纵空间。


## `README_EN.md`（19 KB）

# Cross-Disciplinary Models · 跨学科方法通论

[中文](./README.md) | **English**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Models](https://img.shields.io/badge/mental%20models-189-blue)](references/)
[![Disciplines](https://img.shields.io/badge/disciplines-25%2B-green)](references/)

> An agent skill for examining a decision from several disciplines. Each report spells out what to do, when to review it, and what evidence would change the recommendation.

The framework spans 25+ disciplines — natural sciences (entropy & thermodynamics, systems theory, engineering, function thinking, complexity science, probability & statistics, information theory, brain science, physiology), social sciences & business (cognitive psychology, social network science, finance, psychology, language & expression, economics, anthropology, marketing, history, accounting), and philosophy & practice (ancient philosophy, modern philosophy, investment masters, self-management, back to the real world) — organized as one workflow: **locate the principal contradiction → cross-examine with multiple disciplines → dissect the interest structure → close the loop through practice**.

---

## Using v2.0

[Try a question](#start-with-a-question) · [Offline map](#explore-the-interactive-map) · [MCP setup](#connect-an-mcp-client) · [SDK guide in Chinese](SDK.md) · [Benchmark and pilot](benchmarks/README.md)

Install with `npm install github:MrJiaTu/cross-disciplinary-models` for Node.js 14 or later. The CommonJS API includes [TypeScript declarations](index.d.ts). It works offline without runtime dependencies.

```js
const { createLibrary } = require('cross-disciplinary-models');
const pack = require('cross-disciplinary-models/extensions/product-research.json');
const library = createLibrary({ extensions: [pack] });
console.log(library.route('怎样判断简化注册流程能否提高新用户激活率？').models[0]);
```

The default library contains 189 read-only entries. The optional [product research pack](extensions/README.md) adds three to this instance. The SDK supports `get`, `search`, `related`, `route` and `checkReport`. For CLI or MCP use, put `--extension /absolute/path/pack.json` before the command.

## See It in 30 Seconds

Same question: *"I'm 24, two years into my job, 100k in savings, no debt. I want to marry and own a home debt-free before 30, while keeping cash flow. How do I plan this first 100k to compound?"*

**Without the skill** — and to be clear up front: today's frontier models already reason well without it. They produce numbers, thresholds and action lists, and they even catch mutually exclusive goals; [Example 01](examples/01-quit-job-for-side-business.md) and [Example 02](examples/02-first-100k-compound-plan.md) ship real screenshots of Gemini and ChatGPT answering those questions. What they still consistently omit is four things: **they never declare their own assumptions** (on the same background, the two models computed a monthly shortfall of 3,000 and 7,200 respectively — a 2.4x gap — and neither said how it read the input), **they contradict themselves across sections** (ChatGPT's "100k + 480k = 580k" drops the very compounding it argues for; the same inputs compound to 776k), **thresholds without review dates or exit criteria**, and **no "here is where I could be wrong" section**.

**With the skill** — the four passages below are translated from a **real host run, unedited** ([full output](examples/skill-output-qoder-02.md): Qoder + Qwen3.8-Flash, fresh session, no prompt engineering; the Chinese original is the authoritative text):

> Wherever concrete numbers are involved — house prices, down-payment ratio, loan rates, your income, your city — I will not invent them. They are all flagged as *to be verified* and turned into action items, because that is exactly where the answer is decided.
>
> **Verdict**: your question is framed as "how do I invest this 100k", but its real name is "how does my earning power grow over the next six years".
>
> **Conflict B · the impossible triangle**: buy a home × stay debt-free × keep cash flow — usually only two of the three survive. The arbitration depends on the unknown "total price in my target city". **Do not force a choice before you have checked the price**; if checking shows you must drop one, that is the real fork in the road (and the assumption most likely to break).
>
> **Where this analysis could be wrong**: **"a home is a hard precondition for marriage"** — if your partner or their family does not require one, the rigidity of "owning a home" collapses and the centre of gravity shifts to living and skills… **(this is the premise that most affects everything else)**

Three of the four gaps listed above are closed here: assumptions stated up front, missing data turned into verification tasks, five unverified premises admitted at the end. **The fourth one failed** — its review checkpoints were written as "the month I turn 30", "after two full years" rather than calendar dates. The [output template](SKILL.md) now requires calendar dates. The original report is unchanged. Run the check below to see which lines are missing dates.

Full derivations: [Example 02 · compounding your first 100k](examples/02-first-100k-compound-plan.md)｜[Example 01 · should I quit for a cross-border side business](examples/01-quit-job-for-side-business.md) (Chinese).

A fifth omission: **they never audit the user's own goals.** A hard deadline like "must marry before 30" is accepted as given; the skill first asks whether it is an external script, and prepares a criterion for *when to abandon the goal itself*.

All of the above has been reproduced on an independent host (Qoder + Qwen3.8-Flash, xhigh reasoning, fresh session, no prompt engineering, output unedited): [real output 01](examples/skill-output-qoder-01.md)｜[real output 02](examples/skill-output-qoder-02.md). Both runs invented essentially no model names, but both used relative dates for review checkpoints — a defect now hardened into a rule in `SKILL.md`.

---

## Start with a question

From a checkout with Node.js 14 or later, run the following command.

```bash
node bin/cdm.js --recommend "Should I quit my job to launch a startup?"
```

The offline matcher uses Chinese and English keywords across 12 topics to suggest 3–6 models from distinct modules. It combines relevant topics and falls back to general questions when no topic matches. Each suggestion includes the original Chinese question and its source file and line. Use those questions to examine your evidence before making a decision. Pass `-` to read from standard input and keep sensitive questions out of shell history.

## Search, recommendations and related models

```bash
node bin/cdm.js --search "心流" 3
node bin/cdm.js --route "如何给订单服务安排备用数据库？"
node bin/cdm.js --related engineering.redundancy 2
```

These commands return JSON. Search uses names, IDs, scenarios, principles, questions and limitations. It defaults to 10 results and accepts up to 50. Routing explains each choice using topic rules and text overlap. Rephrasing can change the matches. Both commands accept `-` for standard input. Related models follow directed editorial links for one to three hops (default one), returning one shortest ID path per target.

## Connect an MCP client

Clone the repository and merge this example into a client that supports local stdio servers. Replace the script path with its absolute path and use the absolute Node.js executable path if required.

```json
{
  "mcpServers": {
    "cdm": {
      "command": "node",
      "args": ["/absolute/path/cross-disciplinary-models/bin/cdm.js", "mcp"]
    }
  }
}
```

Reload the client and ask it to look up `economics.opportunity-cost` and follow its links. The four read-only tools are `cdm_get_model(id)`, `cdm_search(query, limit?)`, `cdm_related(id, depth?)` and `cdm_recommend(question)`. Results are JSON text. The server supports protocol versions 2025-06-18, 2025-03-26 and 2024-11-05. It runs locally and leaves review history private. Your client controls where it sends questions and results.

## Structured model library

[189 entries in JSON](data/models.json) · [JSON Schema](data/models.schema.json) · [Field guide and Python example (Chinese)](data/README.md)

```bash
node bin/cdm.js --model economics.opportunity-cost
node bin/cdm.js --models
```

The first command returns a single record. The second prints the full library as JSON. Recommendations include the same stable IDs. Each entry preserves the original principle, question, discipline and source location. Editors added two application scenarios, a limitation and two related model IDs per entry. A name may have several distinct IDs across disciplines. For example, flow appears in neuroscience, psychology and self-management.

When evaluating an answer about leaving work for graduate school, check whether it uses the best feasible alternative for opportunity cost. Adding up salaries from mutually exclusive jobs would overstate the loss. This gives reviewers a concrete error to look for across different AI systems.

## Compare answers on the same tasks

The [decision benchmark](benchmarks/README.md) includes 12 Chinese questions on career, business and engineering decisions. Run `node bin/cdm.js benchmark export baseline` to export the questions without the answer key. Compare direct answers, a short checklist and the lite prompt. Scoring checks choices, and each case includes a rubric for human review of the explanation.

## Explore the interactive map

```bash
node bin/cdm.js --map models.html
```

Open the generated file in a browser. Select a discipline to explore questions, limitations and sources. Follow the arrows in a card to visit related models. Search for “心流” to compare entries across disciplines, or switch to “按问题推荐” and enter a question to highlight relevant disciplines. A dropdown is available on small screens.

The standalone Chinese HTML file runs offline, includes the model entries and recommendation rules, and leaves your review history private. To refresh it after a library update, choose a new filename. The command preserves existing files.

## Check a report

Save a Chinese Markdown response and run these commands from the repository root. The checker runs locally without a network connection or API key.

```bash
node bin/cdm.js --check-output examples/review-demo.md          # worked example, expected to pass
node bin/cdm.js --check-output examples/skill-output-qoder-02.md # historical run, expected to fail
node bin/cdm.js --check-output report.md                       # your own report
```

Follow the [Chinese template example](examples/review-demo.md). The checker verifies level-two headings and their order, the baseline date, numeric confidence, and 3–6 model labels from at least three modules. Use one model per `【模块名·条目名】` label. Under `验证与对账`, include at least two list items, one per line. The first date on each line must be a valid review date (`YYYY-MM-DD`) on or after the baseline date.

Pass `-` to read standard input. The command exits with 0 on success and 1 for format or read errors. Evidence, independence of perspectives, the need for a financial analysis section and the usefulness of exit criteria still require [human review](examples/README.md).

## Review a decision on its due date

`review add` checks the report before importing each review item. For a trial, set `CDM_HOME` to a private test directory outside the repository to keep examples out of your own history.

```bash
node bin/cdm.js review add examples/review-demo.md
node bin/cdm.js review list
node bin/cdm.js review due 2026-12-21
# Use the actual item ID and your own observed result
node bin/cdm.js review record 1 hit "Remaining time was 2 seconds. Proceed with the prototype."
node bin/cdm.js review stats
```

Run `due` manually to see open items through the given date or today in local time. Record your assessment with a note. The hit rate is hits divided by hits plus misses. Pending items and `void` (unverifiable) results are excluded. The same title, baseline date, verdict and review text are imported only once. Recorded outcomes cannot be overwritten through the CLI.

The title, baseline, verdict, checkpoints and outcomes are stored in plain text in `~/.cdm/reviews.json`. Set `CDM_HOME` to change its directory. Keep the file and any backups private. Both `add` and `record` accept `-` in place of the file or note for standard input.

## Why This Skill Exists

AI analysis fails in four predictable ways. This skill is built to fix them.

### Failure #1: Correct-Sounding Nonsense

> "Everything has two sides. You should look at it dialectically."

**The problem**: You ask "should I quit my job for a side business?" and get a both-sides essay that says nothing.

**The fix**: The skill enforces **verdict-first, plain-spoken output**. The first section of the output template is "Direct Conclusion (with confidence)" — no throat-clearing allowed.

### Failure #2: One Lens for Everything

> To a man with a hammer, everything looks like a nail.

**The problem**: Agents default to one or two disciplinary lenses. Ask about relationships, get communication tips. Ask about business, get "work hard." Shallow by construction.

**The fix**: A routing table over **25+ disciplines and 189 model entries**. Each analysis picks 3–6 disciplines; every model must contribute an independent increment — redundant ones get cut.

### Failure #3: No Sense of Priority

**The problem**: Ten recommendations dumped in parallel. Which one is the linchpin and which is noise? Your guess.

**The fix**: Structured prioritization via *On Contradiction* — list all contradictions → lock the principal one → identify its dominant aspect → predict the conditions under which priorities flip. Once the principal contradiction is named, everything else falls into place.

### Failure #4: Unfalsifiable Predictions

> "Your finances look promising next year."

**The problem**: Unverifiable. If right, not reproducible; if wrong, no accountability.

**The fix**: *On Practice* closes the loop — every judgment is rewritten as a **conditional prediction** ("if X happens within T, then Y holds — execute Z"), with a review date and an exit criterion. Wins and losses both get reconciled.

---

## The Five-Step Workflow

```
① Frame the real question → ② Locate the principal  → ③ Pick models   → ④ Cross-validate  → ⑤ Close the loop
   symptom vs root cause    contradiction              3-6 disciplines   consensus vs        actions + conditional
   scan fatal risks         dominant aspect            money? run        conflict → weight   predictions + review
                                                      Kapital lens      the verdict         dates
```

## Model Index

| Reference file | Disciplines | Models |
|---|---|---|
| [00 · Three Methodologies](references/00-three-methodologies.md) | Das Kapital · On Contradiction · On Practice (plus a combined quick-reference) | 24 |
| [01 · Math & Hard Sciences](references/01-hard-sciences.md) | Entropy & Thermodynamics · Systems Theory · Engineering · Function Thinking · Complexity Science · Probability & Statistics · Information Theory · Brain Science · Physiology | 62 |
| [02 · Society, Economy & Business](references/02-society-economy-business.md) | Cognitive Psychology · Social Network Science · Finance · Psychology · Language & Expression · Economics · Anthropology · Marketing · History · Accounting | 64 |
| [03 · Philosophy & Self-Management](references/03-philosophy-and-praxis.md) | Ancient Philosophy · Modern Philosophy · Investment Masters · Self-Management · Back to the Real World | 39 |

**189 model entries** in total (a few entries, e.g. peak-end rule and flow, appear under more than one discipline; 186 unique models after deduplication).

Every model follows one format: **one-line principle → a ready-to-use analytical question**, plus "when to use" and "common misuses". The three methodology modules (`00`) additionally carry step-by-step operating procedures, and are the only mandatory load per analysis — about 6.8k characters.

*Note: the reference library is written in Chinese; the workflow in `SKILL.md` works in any language.*

## Installation

One line (needs Node >= 14; pulled straight from GitHub, no npm publish required):

```bash
npx github:MrJiaTu/cross-disciplinary-models --tool <host>

# hosts: claude | codex | cursor | windsurf | cline | gemini | qoder | copilot | generic
# --dir      select the project root for installation and project-relative rule paths
# --all      detect existing host config in the current directory and install for each
# --global   install into your home directory (windsurf / cline / copilot are project-level only)
# --dry-run  print the paths it would write
# --list     show all supported hosts
```

<details>
<summary><strong>Agents that can read files (Claude Code / Codex / Cursor / Windsurf / Cline / Gemini CLI / Qoder / Copilot)</strong></summary>

The installer places `SKILL.md`, `AGENTS.md`, `references/`, `prompts/` and both `data/*.json` files into that host's skill or rules directory, plus a thin adapter whose only job is to trigger the skill and point at the files. The model library loads through progressive disclosure, so it never lands in context all at once. The only mandatory read per analysis is `references/00-three-methodologies.md` (about 6.8k characters).

Claude Code can also be installed by hand:

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/MrJiaTu/cross-disciplinary-models.git ~/.claude/skills/cross-disciplinary-models
```

</details>

<details>
<summary><strong>Hosts that only accept a pasted prompt (ChatGPT custom instructions / GPTs, Doubao, DeepSeek, Kimi web, Gemini web, Coze)</strong></summary>

Copy everything below the divider in [`prompts/cdm-lite.md`](prompts/cdm-lite.md) (about 2.5k characters) into your system instructions. It is self-contained: the five-step workflow, the operating procedures of the three methodologies, and an index of model names — no external files, because these hosts cannot read `references/`.

```bash
node bin/cdm.js --print          # dumps the lite prompt to stdout
```

</details>

<details>
<summary><strong>Verify counts and run tests</strong></summary>

```bash
node bin/cdm.js --stats          # modules, entries and deduplicated model count per file
npm run build:models             # rebuild JSON after editing references/ or metadata/
npm run check                    # verify data, model ownership, README counts and links
npm test                         # also test output validation and installation paths
```

Both READMEs must stay in sync with this output. Re-run it after touching `references/`.

</details>

## Trigger Examples

```
"Deep-dive: should I quit and go all-in on a cross-border side business?"
"Analyze this project from multiple angles — is it worth investing in?"
"Break down my current situation with mental models."
"Exam prep, side hustle, savings — how should I prioritize the next six months?"
```

## Design Principles

- **Verdict first, plain speech** — no fence-sitting
- **Falsifiable** — predictions as conditional statements with review dates; both hits and misses get reconciled
- **Hammer-syndrome defense** — every model must add an independent increment; redundancy is cut
- **Jargon translated** — every methodology term gets a one-line plain-language gloss on first use
- **Pragmatic cut** — models inspire; the output must land as actions startable from current conditions

## Contributing

PRs welcome: new discipline modules, sharper question templates, real-world failure reports. Keep the unified model format (one-line principle → analytical question) and fill in "when to use" and "common misuses" for each module.

## License

[MIT License](LICENSE)

## Disclaimer

This repository is a general-audience compilation of mental models drawn from public disciplinary knowledge and classic methodology texts. It is not investment, career, or life advice. Analytical outputs are for reference only; decisions remain the user's own responsibility.


## `README.md`（19 KB）

# 跨学科方法通论 · Cross-Disciplinary Models

**[English](./README_EN.md)** | 中文

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Models](https://img.shields.io/badge/思维模型-189条-blue)](references/)
[![Disciplines](https://img.shields.io/badge/学科-25+-green)](references/)

> 这个 Agent 技能用多个学科分析一个决策，把建议写成能回头验证的判断。做什么、哪天检查、看到什么结果就该改主意，都写进同一份报告。

知识框架覆盖 25+ 学科领域——自然科学（熵与热力学、系统论、工程学、函数思维、复杂性科学、概率统计、信息论、脑科学、生理学）、社会科学与商业（认知心理学、社会网络学、金融学、心理学、语言表达、经济学、人类学、营销学、历史学、会计学）、哲学与实践（古代哲学、现代哲学、投资大师思维、自我管理、回到真实世界），组织方式是：**矛盾论定主次 → 多学科交叉透视 → 资本论析结构 → 实践论闭环验证**。

---

## v2.0 使用入口

| 你想做什么 | 从这里开始 |
| --- | --- |
| 围绕一个决定找出值得追问的地方 | [试一个问题](#拿一个问题试试) · [离线图谱](#浏览交互式模型图谱) |
| 在现有 AI 客户端里调用模型库 | [配置本地 MCP 服务](#在-ai-客户端中接入-mcp) |
| 把模型接入自己的应用 | [Node.js SDK 与 TypeScript 类型](SDK.md) · [产品研究扩展包](extensions/README.md) |
| 核对 AI 的输出和实际结果 | [报告检查](#检查一份分析报告) · [基准题与首轮试跑](benchmarks/README.md) |

内置库有 189 条模型。按需加载产品研究包后，这个实例可以再使用用户任务分析、可用性测试和 A/B 测试。下面的命令可在仓库根目录直接运行。

```bash
node bin/cdm.js --extension extensions/product-research.json --recommend "怎样判断简化注册流程能否提高新用户激活率？"
```

## 30 秒看效果

同一个问题：*"24 岁，工作 2 年存了 10 万，无负债，想 30 岁前结婚 + 一套不负债的自住房 + 手上有现金流，第一个 10 万怎么规划才能复利？"*

**不加技能**（先说清楚：2026 年的旗舰模型实跑已经很强，会给数字、会给触发线、会给行动清单，甚至会把互斥目标算成不可行——[样例 01](examples/01-quit-job-for-side-business.md)与[样例 02](examples/02-first-100k-compound-plan.md)都附了 Gemini 与 ChatGPT 的真实截图）。但它仍稳定漏掉四件事：**不声明口径假设**（同一份背景，两个模型把月缺口分别算成 3000 和 7200，差 2.4 倍，谁都没说自己怎么理解的）、**同一份回答内口径不一致**（ChatGPT 的"10 万 + 48 万 = 58 万"漏了它自己主张的复利，同口径应为 77.6 万）、**有触发线但没有对账日期与退出判据**、**不写“我可能错在哪”**。

**加技能**（以下四段**逐字取自[宿主实测输出](examples/skill-output-qoder-02.md)**——Qoder + Qwen3.8-Flash，新会话，未加任何提示词，原文未编辑）：

> 涉及具体数字（房价、首付比例、贷款利率、你的月收入、所在城市）时，我不会编造，一律标为**需查证**并转成行动项——这些恰恰是决定答案的地方。
>
> **结论直断**：你的问题被包装成了"10 万怎么投资"，但它真正的名字是"未来 6 年赚钱能力怎么增长"。
>
> **冲突 B｜三目标不可能三角**：买房 × 不负债 × 留现金流，三者往往只能取二。→ 裁决靠"目标城市总价"这个未知数。**别在没查房价前硬选**；如果查完发现必须三选二，那才是要认真决策的岔路口（这也是最可能翻车的假设点）。
>
> **本分析可能错在哪**：**"买房是结婚的硬前提"** —— 若你的伴侣/家庭并不要求婚房，"有房"的刚性骤降，整个资金规划重心会移向"生活与技能"……**（这是最影响全局的假设）**

这一版把上面那四件事里的**三件**做对了：口径写在前面、缺的数字变成查证动作、末尾自陈 5 处未验证前提。**第四件它挂了**——对账点写的是"30 岁生日当月"、"满 2 年时"这类相对日期，而不是日历日期。我们把日历日期写进了[输出规则](SKILL.md)，也保留了这份原文。用下面的命令可以自己找到缺日期的那几行。

完整推导：[样例 02 · 第一个 10 万的复利规划](examples/02-first-100k-compound-plan.md)｜[样例 01 · 要不要辞职做跨境副业](examples/01-quit-job-for-side-business.md)。

还有第五件：**不审用户自己的目标**——"30 岁前必须结婚"这类刚性 deadline 基线会照单全收，技能会先问一句是不是外部脚本，并为它准备一条"何时应放弃该目标"的判据。

上述差异已在独立宿主里实测复现（Qoder + Qwen3.8-Flash，xhigh 思考，新会话，未加提示词，原文未编辑）：[实测输出 01](examples/skill-output-qoder-01.md)｜[实测输出 02](examples/skill-output-qoder-02.md)。两份实测里模型名基本零编造，但都挂在相对日期上——该缺陷已写回 `SKILL.md` 成为硬规则。

---

## 拿一个问题试试

在仓库根目录运行下面的命令，只需 Node.js 14 或更高版本。

```bash
node bin/cdm.js --recommend "该辞职做跨境电商副业，还是留在原公司？"
```

你会看到适合这个问题的模型、每个模型在原文里的提问，以及对应的文件和行号。试着回答其中的【经济学·机会成本】和【营销学·定位】，看看放弃的收入与新业务的客户需求各有什么证据。

命令在本机按中英文关键词匹配 12 类场景，从不同模块选出 3–6 个模型。遇到跨领域问题会合并视角，匹配不到时给出通用提问。输出来自中文参考库，最终判断由你或所用的 AI 完成。可以用 `node bin/cdm.js --recommend -` 从标准输入读取问题，避免把敏感内容写入命令历史。

## 搜索、推荐与关联路径

```bash
node bin/cdm.js --search "心流" 3
node bin/cdm.js --route "如何给订单服务安排备用数据库？"
node bin/cdm.js --related engineering.redundancy 2
```

这三条命令输出 JSON。搜索支持名称、ID、原理、场景、提问和使用边界，默认返回前 10 条，最多 50 条。推荐会解释为何选中某个模型。例如上面的问题匹配到「冗余设计」的应用场景，接下来可以检查单点故障和备份成本。两者都可用 `-` 从标准输入读取文本。匹配依靠关键词及文本重合，换一种说法可能改变结果。

关联查询沿编辑标注的方向查找，默认一层，最多三层。每个目标只返回一次，并保留一条最短 ID 路径。两条模型之间的链接表示适合一起参考，不代表因果关系。

## 在 AI 客户端中接入 MCP

支持本地 stdio 的客户端可以按需调用模型库。克隆仓库后，把下面的路径换成本机绝对路径，按客户端约定合并到现有配置。若客户端找不到 Node.js，也把 `node` 改成可执行文件的绝对路径。

```json
{
  "mcpServers": {
    "cdm": {
      "command": "node",
      "args": ["/absolute/path/cross-disciplinary-models/bin/cdm.js", "mcp"]
    }
  }
}
```

重新加载后，试着让 AI「用 cdm 查机会成本，列出两层内相关的模型，并指出一个容易误用的地方」。可用工具如下。

| 工具 | 参数 | 返回 |
| --- | --- | --- |
| `cdm_get_model` | `id` | 含原理、提问、边界和来源的完整记录 |
| `cdm_search` | `query`、可选 `limit` | 匹配记录列表 |
| `cdm_related` | `id`、可选 `depth` | 有向路径及对应模型 |
| `cdm_recommend` | `question` | 主题、模型和推荐理由 |

`node bin/cdm.js mcp` 启动后会等待客户端输入。服务仅通过标准输入输出收发协议消息，支持 2025-06-18、2025-03-26 和 2024-11-05，结果为 JSON 文本。工具在本地只读运行，不访问复盘记录。客户端如何处理对话和工具结果取决于其隐私设置。

## 结构化模型库

[189 条模型数据](data/models.json) · [JSON Schema](data/models.schema.json) · [字段说明和 Python 示例](data/README.md)

```bash
node bin/cdm.js --model economics.opportunity-cost
node bin/cdm.js --models
```

第一条命令返回单个模型，第二条输出整库 JSON。推荐结果也附有模型 ID。每条记录保留原理、原始提问、学科与出处，并补充两个应用场景、使用边界和两个关联模型。跨学科同名条目有各自的 ID，例如「心流」在脑科学、心理学和自我管理中各有一条。

以「是否辞职读研」为例，查 `economics.opportunity-cost` 时，值得保留的是它能帮你识别哪一步算错了。读研和留职只能二选一，比较时要看放弃的最佳可行选项，不能把几份互斥工作的工资全算成损失。拿同一道题比较不同模型的回答，就能检查这个错误有没有减少。

## 用同一组题检验效果

[决策基准](benchmarks/README.md)包含 12 道题。用 `node bin/cdm.js benchmark export baseline` 生成无答案题面。还可以对比简短清单和精简版提示词，检查哪些题改对了、哪些题反而答错了。选项由程序评分，理由按每题的复核要点人工判断。

## 浏览交互式模型图谱

```bash
node bin/cdm.js --map models.html
```

用浏览器打开生成的 `models.html`。点击任一学科即可查看模型原理、提问、使用边界和原文位置，再点击卡片内的箭头跳转到关联模型。搜索「心流」可以对比不同模块的解释。切换到「按问题推荐」，输入「要不要辞职做副业」，图中会标出匹配的学科。手机上也可以用下拉菜单选择学科。

文件内含完整的模型条目和推荐规则，可离线使用。图谱不包含个人复盘记录，不会上传输入的问题。更新模型库后，请换一个新文件名重新生成，已有文件会保留。

## 检查一份分析报告

把中文回答保存成 Markdown，在仓库根目录运行。检查在本机完成，无需联网或 API 密钥。

```bash
node bin/cdm.js --check-output examples/review-demo.md          # 教学示例，预期通过
node bin/cdm.js --check-output examples/skill-output-qoder-02.md # 历史实测，预期报错
node bin/cdm.js --check-output report.md                       # 换成自己的报告
```

检查器按[中文示例](examples/review-demo.md)读取二级标题及顺序、基准日、数值置信度和模型标签。每个标签只写一个 `【模块名·条目名】`，共 3–6 个，至少覆盖 3 个模块。「验证与对账」至少写两条列表项，每条独占一行，首个日期是对账日（`YYYY-MM-DD`），不能早于基准日。

例如，报告只写「三个月后」时，检查器会标出行号。可以改成「2027-03-19，若试用组能独立完成导入，就开放给全员。否则保留旧流程，先修复失败步骤」。

用 `-` 可从标准输入读取。通过时退出码为 0，未通过或读取失败时为 1。事实依据、判断是否独立、退出条件是否可执行，以及涉钱问题是否写清利益分配，仍需[人工复核](examples/README.md)。

## 把分析留到约定日期复盘

`review add` 先检查报告，再把「验证与对账」每个列表项记为一条待复盘记录。以下命令在仓库根目录运行。试用时可先把 `CDM_HOME` 设为仓库外的测试目录，避免示例混入个人记录。

```bash
node bin/cdm.js review add examples/review-demo.md
node bin/cdm.js review list
node bin/cdm.js review due 2026-12-21
# 假设上一条列出的编号为 1，实际观察到剩余耗时为 2 秒
node bin/cdm.js review record 1 hit "剩余耗时中位数为 2 秒，继续试做原型"
node bin/cdm.js review stats
```

- `due` 省略日期时使用本机当天，列出截至该日仍待复盘的项目。需手动运行，不会发送提醒。
- 按实际证据记录 `hit`（命中）、`miss`（未命中）或 `void`（无法验证），必须写备注。命中率只计算已判定的条目，等于命中数除以命中和未命中之和。判断由你做出。
- 标题、基准日、结论和对账项相同的记录只导入一次。已复盘的结果不会被重复导入或再次记录覆盖。导入文件名和复盘备注均可换成 `-` 从标准输入读取。
- 标题、基准日、结论、对账项和复盘结果以明文保存在 `~/.cdm/reviews.json`。可用 `CDM_HOME` 指定存放目录。请放在私有目录，备份时一并保护该文件。

## 为什么做这个技能

AI 做分析有四个典型的翻车模式，这个技能就是为修它们而生的。

### 翻车 #1：正确的废话

> "凡事都有两面性，要辩证看待。"

**问题**：你问"要不要辞职做副业"，AI 给你一段两头堵的废话——既说了风险也说了机会，等于什么都没说。

**修复**：技能强制**结论先行、直断风格**，输出模板第一节就是「结论直断（含置信度）」，禁止车轱辘话。

### 翻车 #2：单一视角打天下

> 拿着锤子，看什么都是钉子。

**问题**：AI 默认只用一两个学科视角，问感情谈沟通技巧，问副业谈努力坚持——视角单一，深度自然没有。

**修复**：内置 **25+ 学科、189 条思维模型条目**的路由表，按问题类型选 3–6 个学科交叉透视，每个模型必须产出独立增量，同义即砍。

### 翻车 #3：分不清主次

**问题**：十条建议并列扔给你，哪条是命门、哪条是噪音，自己猜。

**修复**：用《矛盾论》做结构化排序——列全部矛盾 → 锁主要矛盾 → 判矛盾主要方面 → 预判转化信号。主要矛盾一抓，其他建议自动归位。

### 翻车 #4：无法验证的预言

> "你明年财运不错。"

**问题**：说了等于没说，对了没法复现，错了没法追责。

**修复**：用《实践论》收束——每个判断改写成**条件句预言**（"若 X 在 T 时间内发生，则 Y 成立，执行 Z"），带对账时间和退出判据，正负结果都能对账。

---

## 五步分析工作流

```
① 界定真问题 ──→ ② 矛盾论定主次 ──→ ③ 选模型 ──→ ④ 多模型交叉 ──→ ⑤ 实践论闭环
   症状vs病根       抓主要矛盾         3-6个学科      共识与冲突        行动+条件句预言
   扫致命风险       判主要方面         涉钱必过        权重裁决          对账时间点
```

## 模型清单

| 参考文件 | 学科 | 模型数 |
|---|---|---|
| [00-three-methodologies](references/00-three-methodologies.md) | 资本论 · 矛盾论 · 实践论（含三论联动速查） | 24 |
| [01-hard-sciences](references/01-hard-sciences.md) | 熵与热力学 · 系统论 · 工程学 · 函数思维 · 复杂性科学 · 概率统计 · 信息论 · 脑科学 · 生理学 | 62 |
| [02-society-economy-business](references/02-society-economy-business.md) | 认知心理学 · 社会网络学 · 金融学 · 心理学 · 语言表达 · 经济学 · 人类学 · 营销学 · 历史学 · 会计学 | 64 |
| [03-philosophy-and-praxis](references/03-philosophy-and-praxis.md) | 古代哲学 · 现代哲学 · 投资大师思维 · 自我管理 · 回到真实世界 | 39 |

合计 **189 条模型条目**（其中 `峰终定律`、`心流` 等少量条目在多个学科下重复出现，去重后唯一模型 186 个）。

每个模型统一格式：**一句话原理 → 可直接套用的分析提问模板**，另附「典型适用场景」与「常见误用」。《资本论》《矛盾论》《实践论》三篇（`00` 文件）额外带分步操作流程，且是每次分析唯一必载项，约 6.8k 字符。

## 安装使用

一行安装（需 Node ≥ 14，直接从 GitHub 拉取，不依赖 npm 发布）：

```bash
npx github:MrJiaTu/cross-disciplinary-models --tool <宿主>

# 宿主：claude | codex | cursor | windsurf | cline | gemini | qoder | copilot | generic
# --dir      指定目标项目目录，规则中的项目路径以该目录为基准
# --all      自动识别当前目录已有的宿主配置并逐个安装
# --global   装到用户目录（windsurf / cline / copilot 仅支持项目级）
# --dry-run  先打印会往哪些路径写
# --list     查看全部支持项与限制
```

<details>
<summary><strong>能读文件的 agent（Claude Code / Codex / Cursor / Windsurf / Cline / Gemini CLI / Qoder / Copilot）</strong></summary>

安装器把 `SKILL.md`、`AGENTS.md`、`references/`、`prompts/` 和两个模型数据文件（`data/*.json`）放进该宿主的技能或规则目录，另写一个只负责「触发 + 指向」的薄适配层；模型库靠渐进式披露按需加载，不会一次塞进上下文。每次分析唯一必载项是 `references/00-three-methodologies.md`（约 6.8k 字符）。

Claude Code 也可以直接手动装：

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/MrJiaTu/cross-disciplinary-models.git ~/.claude/skills/cross-disciplinary-models
```

</details>

<details>
<summary><strong>只能粘贴提示词的宿主（ChatGPT 自定义指令 / GPTs、豆包、DeepSeek、Kimi 网页、Gemini 网页、Coze）</strong></summary>

取 [`prompts/cdm-lite.md`](prompts/cdm-lite.md) 分隔线以下全部内容（约 2.5k 字符），粘贴进系统指令即可。它自包含：只带五步流程骨架、三论操作要点与模型名索引，不依赖任何外部文件——这类宿主读不到 `references/`，所以不要指望它能引用完整模型库。

```bash
node bin/cdm.js --print          # 直接输出到终端；PowerShell 下用 --print | Out-File -Encoding utf8 lite.txt
```

</details>

<details>
<summary><strong>校验数字与运行测试</strong></summary>

```bash
node bin/cdm.js --stats           # 各参考文件的模块数 / 条目数 / 去重后唯一模型数
npm run build:models             # 更改 references/ 或 metadata/ 后重建 JSON
npm run check                    # 核对模型数据、精简版归属、README 计数与相对链接
npm test                         # 覆盖命令行、SDK、MCP、扩展、报告、复盘和宿主安装
```

本 README 与 `README_EN.md` 的数字必须与该输出一致。改过 `references/` 请重跑并同步中英两份 README。

</details>

## 触发示例

```
"帮我深度分析要不要辞职做跨境副业"
"多角度分析一下这个项目值不值得投"
"用思维模型拆解我现在的处境"
"接下来半年，考试、副业、攒钱该怎么排主次"
```

## 设计原则

- **结论先行，直断风格** —— 拒绝两头堵的模糊断语
- **可证伪** —— 预言写成条件句并给对账时间，正负结果都能对账
- **锤子综合征防御** —— 每个模型必须产出独立增量，同义即砍
- **术语白话化** —— 方法论概念首次出现必须给人话翻译
- **务实切割** —— 模型用于启发，最终落地为以现有条件为起点的行动

## 贡献

欢迎 PR：补充新学科模块、打磨提问模板、报告实际使用中的失效模式。请保持统一的模型条目格式（一句话原理 → 分析提问），并在对应模块补充「典型适用场景」与「常见误用」。

## 许可证

[MIT License](LICENSE)

## 免责声明

本仓库为通识性思维模型整理，模型表述均为公开的学科常识与经典著作方法论，不构成任何投资、职业或人生决策建议。分析输出仅供参考，决策责任在使用者本人。


## `references/00-three-methodologies.md`（18 KB）

# 00 三大方法论（流程骨架）

> 使用说明：本文件是整套技能的流程骨架，**每次分析必加载**。它回答的是「怎么推进」，不是「用哪个模型」。
> 分工：《资本论》析结构与利益分配，《矛盾论》定主次，《实践论》收行动闭环。
> 三篇均附「操作流程」，可直接照做；具体学科模型见 `01-hard-sciences.md`、`02-society-economy-business.md`、`03-philosophy-and-praxis.md`，按学科路由加载。

---

## 模块1：资本论（结构层：利益与分配）

**一句话定位**：透视一切经济组织与商业模式的底层结构——价值从哪来、被谁拿走、矛盾往哪积累；在分析框架中负责「利益与分配」这一结构层。

**核心模型**：
- **商品二重性（使用价值/交换价值）**：任何商品（含服务、内容、流量）同时是具有使用价值的物和承载交换价值的价值体；二者的背离是理解定价、泡沫与品牌溢价的钥匙
  → 分析时的提问：「这个东西的使用价值（真实效用）和交换价值（市场价格）各是多少？二者的裂口是机会还是泡沫？」
- **价值形式与资本总公式（G-W-G′，补充）**：货币不是目的而是价值形式；资本的运动是货币—商品—更多货币，增殖（G′>G）是资本存在的理由，不增殖的钱只是货币不是资本
  → 分析时的提问：「这笔钱的循环一周能增殖多少、多快？增殖来自真实价值创造还是纯粹的价差搬运？」
- **劳动力成为商品**：劳动者出卖的不是劳动而是劳动力；劳动力的价值（维持再生产所需）与其使用价值（能创造更多价值）之间的差额，是一切利润的来源
  → 分析时的提问：「这笔交易里谁在出售『能生产更多价值的能力』？买方赚取的差额来自哪里？」
- **剩余价值（绝对/相对）**：绝对剩余价值靠延长劳动时间、提高强度取得；相对剩余价值靠技术进步压缩必要劳动时间取得——这是企业压榨利润的两条基本路径
  → 分析时的提问：「这家公司的利润增长，是靠『多干』（加班、扩张）还是靠『少花』（技术、效率）？哪条路快到头了？」
- **资本积累与集中**：剩余价值再投入形成积累，竞争与信用推动资本向头部集中（积聚+集中），规模壁垒由此而来
  → 分析时的提问：「这个行业的利润正在被谁再投资、向谁集中？分散格局还能维持多久？」
- **异化劳动**：劳动者同劳动产品、劳动过程、类本质、他人相异化——当工作只剩谋生手段、人与成果彻底分离，效率与忠诚都会系统性流失
  → 分析时的提问：「这个岗位上的人能感受到自己劳动的意义和成果吗？异化程度是否在透支组织？」
- **生产力与生产关系**：生产力（技术、工具、劳动者）发展会冲击既有生产关系（产权、分配、组织形式）；不相适应时变革必然发生
  → 分析时的提问：「新技术（生产力）正在被哪种旧的生产关系（股权、雇佣、分配制度）束缚？谁先松绑谁先赢？」
- **危机的周期性**：生产无限扩张与有支付能力的需求相对不足的矛盾，使危机呈周期性爆发；过热—出清—复苏是资本运动的内在节律
  → 分析时的提问：「当前处于周期的哪个阶段？过剩产能（库存、泡沫、冗余组织）会以什么形式出清？」
- **价值创造—传递—获取三段分析（补充）**：把一家公司的业务拆到「价值创造—价值传递—价值获取」三段，检查每一段由谁承担、由谁获益
  → 分析时的提问：「创造价值的人、传递价值的渠道、获取价值的股东，三者是否错位？错位处在积累什么怨气？」

**典型适用场景**：
- 商业模式解剖：钱从哪来、凭什么持续（商品二重性、资本总公式、剩余价值）
- 劳资关系、薪酬设计与组织激励分析（劳动力商品、异化劳动）
- 行业格局演变与集中度预判、平台垄断与监管议题（积累与集中）
- 技术变革期的制度与组织变革判断（生产力与生产关系）
- 周期判断与扩张/收缩决策（危机的周期性）
- ESG与「人的因素」评估：士气、意义感、流失率的结构性根源（异化劳动）

**常见误用**：
- 把《资本论》当道德谴责书来用，而非结构分析工具（它首先是一套解释机器如何运转的理论）。
- 机械套用劳动价值论，否定风险承担、管理与稀缺要素的贡献（分析时区分「价值来源」与「分配谈判力」两个问题）。
- 忽视时代变量：数字时代的生产资料形态变化（数据、算法、注意力），需做概念迁移而非原文硬套。
- 只看分配不公，看不到积累与集中的效率功能（集中既制造矛盾也创造规模，二者要同时看见）。
- 把「异化」泛化为一切工作不开心（异化特指人与产品、过程、本质、他人的系统性分离，是结构诊断而非情绪词）。
- 用周期理论做精确择时（周期给的是位置感与方向感，不是日历；拐点只能逼近，无法掐点）。

**操作流程**：
1. **画价值链**：把分析对象（公司/行业/交易）拆成「投入—生产—流通—分配」四段，标注每一段谁出钱、谁出力、谁承担风险。
2. **定位价值来源**：用商品二重性问「真实效用 vs 市场价格」，用劳动力商品问「差额利润从谁的什么能力中来」，找出利润的真实泉眼。
3. **判定榨取路径**：增长靠绝对剩余价值（加时间加强度）还是相对剩余价值（技术与效率）？据此判断增长的可持续性与合规/舆论风险。
4. **看积累与集中**：追踪利润再投资去向，判断行业集中度走向与护城河性质（结构性壁垒还是阶段性领先）。
5. **检生产关系适配度**：对照生产力新变化（新技术、新要素），找出束缚它的旧制度/旧分配/旧组织——束缚点即变革点与机会点。
6. **校周期位置**：用库存、产能利用率、信用扩张、价格信号判断周期阶段，预判出清方式（渐进消化 or 危机式出清）。
7. **落到分配结论**：输出「谁在受益、谁在受损、矛盾在哪个环节积累、什么事件会引爆调整」四句话，作为结构层结论交给矛盾论去定主次。

---

## 模块2：矛盾论（定主次）

**一句话定位**：面对复杂局面时确定主攻方向的方法论——「研究任何过程，如果是存在着两个以上矛盾的复杂过程的话，就要用全力找出它的主要矛盾。捉住了这个主要矛盾，一切问题就迎刃而解了。」在分析框架中负责「定主次」。

**核心模型**：
- **矛盾的普遍性**：矛盾存在于一切事物的发展过程中，贯穿每一过程的始终；没有矛盾就没有世界——分析时先默认「矛盾一定存在，没找到是我的问题」
  → 分析时的提问：「这个局面里相互对立又相互依存的力量各是什么？我真的把矛盾找全了吗？」
- **矛盾的特殊性**：不同事物的矛盾各有特点，同一事物在不同发展阶段的矛盾也各有特点；具体问题具体分析是马克思主义活的灵魂
  → 分析时的提问：「这个矛盾和别人家的、和上一阶段的有什么不同？照搬的方案哪里会水土不服？」
- **主要矛盾与次要矛盾**：在复杂过程中，必有一种矛盾居于支配地位、对发展起决定作用；全力找出并捉住主要矛盾，次要矛盾随之易解
  → 分析时的提问：「所有问题里，哪一个一解决、其他问题就好办？我现在的资源是否正砸在主要矛盾上？」
- **矛盾的主要方面**：矛盾双方中处于支配地位、决定事物性质的一方叫主要方面；事物的性质由主要方面规定
  → 分析时的提问：「这对矛盾里目前是哪一方占上风、决定着事情的性质？我评价它时用对了主导面吗？」
- **对立统一**：矛盾双方既相互排斥斗争，又相互依存、互为存在条件；只见对立不见统一，或只讲调和不见斗争，都是片面性
  → 分析时的提问：「这对立的两方各自以对方为存在条件的地方在哪？我是否把可以共存的力量当成了你死我活？」
- **两点论与重点论**：既要看到矛盾双方、看到主要与次要（两点论），又要分清主次、抓住重点（重点论）；反对一点论，也反对均衡论
  → 分析时的提问：「我的分析是不是只讲了一面？或者面面俱到却没有重点？哪20%的矛盾决定80%的走向？」
- **矛盾双方的转化条件**：主要与次要矛盾、矛盾的主要与次要方面，在一定条件下相互转化；条件变化，主次易位，策略必须跟着变
  → 分析时的提问：「什么条件出现时，现在的次要矛盾会升级为主要矛盾？哪个先行信号提示转化正在发生？」
- **对抗性矛盾与非对抗性矛盾（补充）**：矛盾的性质分对抗（利益根本冲突）与非对抗（同一目标下的方式分歧）两类；不同性质的矛盾只能用不同的方法解决，混淆性质会把内部讨论变成敌我斗争
  → 分析时的提问：「这个分歧是对抗性还是非对抗性的？我用的解决方法匹配矛盾的性质吗？」

**典型适用场景**：
- 复杂问题多线纠缠、不知从何下手（列矛盾→锁主要）
- 资源有限需要聚焦、战略优先级排序（重点论）
- 组织诊断：找准当前阶段的核心瓶颈（主要矛盾+特殊性）
- 局势研判与拐点预判：盯转化条件与先行信号（转化条件）
- 冲突管理：先定性再选方法，避免用斗争方法处理内部分歧（对抗性/非对抗性）

**常见误用**：
- 把「主要矛盾」当成「最急的事」或「声音最大的事」（紧急≠主要，主要矛盾是对全局起决定作用的矛盾，可能并不吵闹）。
- 一次锁定、终身不改：阶段变了主要矛盾也变了，锁定后必须持续检验。
- 用两点论当面面俱到的借口，回避排序（两点论必须落到重点论，否则是均衡论）。
- 只看对立斗争、忽视依存统一，把谈判与合作的可能性分析丢了。
- 混淆「矛盾的主要方面」与「主要矛盾」：前者定一对矛盾内部的性质，后者定多对矛盾之间的主次。
- 定性错误：把非对抗性矛盾当对抗性矛盾处理，把可以团结的力量推向对立面。

**操作流程**：
1. **列全部矛盾**：不加筛选地罗列局内所有相互对立、相互制约的力量与问题对（供需、快慢、质量与成本、增长与合规、个人与组织……），宁多勿漏。
2. **两两比较地位**：逐对追问「这个矛盾解决了，其他矛盾会跟着松动吗？」「这个矛盾不解决，其他努力会白费吗？」，用决定作用排序。
3. **锁定主要矛盾**：找出居于支配地位、起决定作用的那一个，用一句话写出「当前阶段的主要矛盾是___与___的矛盾」，并让全部资源向其倾斜。
4. **判定矛盾主要方面**：在主要矛盾内部，判断当前哪一方占支配地位、规定着事物性质；据此决定姿态（顺势、攻坚、防守还是等待）。
5. **坚持两点论补盲**：回看次要矛盾清单，标注其中两个最值得留意的（可能在酝酿升级），为它们设置观察哨而非投入主力。
6. **预判转化条件与信号**：写出「若___条件出现，___将取代___成为主要矛盾」，并为每个转化配一个可观察的先行信号（数据、事件、情绪）。
7. **交付行动**：把主要矛盾翻译成主攻方向，交给实践论的行动闭环；定期（阶段转换时）回到第1步重排。

---

## 模块3：实践论（行动闭环）

**一句话定位**：连接知与行的发动机——「实践、认识、再实践、再认识，这种形式，循环往复以至无穷，而实践和认识之每一循环的内容，都比较地进到了高一级的程度。」在分析框架中负责把矛盾论定的主次、资本论析的结构，变成行动与真知。

**核心模型**：
- **实践-认识-再实践-再认识**：认识从实践开始，经实践得到理论，再回到实践去检验和发展；认识运动是无限上升的螺旋，没有一次到位的终极方案
  → 分析时的提问：「我现在的认知处在第几循环？下一轮实践要检验什么假设？」
- **感性认识到理性认识的飞跃**：实践产生感觉、印象等感性认识；积累足够材料后经过去粗取精、去伪存真、由此及彼、由表及里的改造制作，飞跃为概念与规律性的理性认识
  → 分析时的提问：「我手上的原始材料够多够真吗？我对它做过『十六字』加工，还是停留在印象层面就下了结论？」
- **实践是检验真理的唯一标准**：理论是否正确，不依主观感觉而定，而依社会实践的结果而定；判定认识之是否真理，只能靠实践
  → 分析时的提问：「我这个判断打算用什么可观察的实践结果来验收？验收标准和时间点写清楚了吗？」
- **直接经验与间接经验**：一切真知最终发源于直接经验；但人不能事事直接经验，多数知识是间接经验——而间接经验在源头处仍是前人与他人的直接经验，故须以我之实践加以消化验证
  → 分析时的提问：「这个结论是我亲验的，还是转手的？转手了几道？我该用哪个小实验亲自验证关键一环？」
- **知行合一**：认识的能动作用须表现为从理性认识到实践的第二次飞跃——拿规律性的认识去能动地改造世界；知而不行，只是未知
  → 分析时的提问：「这个『知道』改变了我的哪个动作？如果行为没变，我是真的知道了吗？」
- **没有调查就没有发言权（毛泽东，补充）**：你对某个问题没有调查，就停止你对某个问题的发言权；一切结论产生于调查情况的末尾，而不是在它的先头
  → 分析时的提问：「我这个观点背后是调查还是想象？发言权我挣到了吗？」
- **反对教条主义与经验主义（补充）**：教条主义抱住本本拒绝对具体实践做具体分析，经验主义拘守局部经验误把一时一地当普遍真理——两者都以主观与客观相分裂为特征
  → 分析时的提问：「我现在是拿书本/惯例压事实（教条），还是拿个案当规律（经验主义）？」

**典型适用场景**：
- 把分析结论落成行动计划与验证方案（行动闭环全流程）
- 新产品/新业务的最小验证（MVP本质即实践论循环）
- 复盘与认知升级、团队学习机制建设（十六字加工+循环）
- 辨别「假懂」：说得头头是道、从未验证（实践检验标准）
- 对抗纸上谈兵（教条主义）与经验固化（经验主义）
- 进入陌生领域前的调研设计（没有调查就没有发言权）

**常见误用**：
- 只实践不认识：蛮干，用战术勤奋掩盖战略懒惰（缺少从感性到理性的加工环节，实践再多也不长进）。
- 只认识不实践：分析瘫痪，追求「想清楚再动手」而永远没有动手（很多认知只能在实践中获得）。
- 把一次实践结果当终局判决：单次结果受偶然因素影响，需多次循环修正，一次失败不等于方向错。
- 忽视「十六字加工」：收集了一堆一线反馈却不做去粗取精的整理，等于没有飞跃。
- 循环不升级：每次复盘都得出相同结论、做相同动作——螺旋没有上升，只是在原地打转。
- 把「实践检验」窄化为只看短期数据（有些认识的检验周期很长，要用阶段性信号代替终局判决，但不可因此取消检验）。

**操作流程**：
1. **从实践出发定课题**：明确当前要解决的具体问题（来自矛盾论锁定的主要矛盾），列出已知与未知，定义「什么叫搞清楚了」。
2. **深入实践采集感性材料**：到一线去、动手去做，获取直接的、足量的感觉与印象材料（数据、访谈、亲验），记录原始状态不加粉饰。
3. **十六字加工实现第一次飞跃**：对材料「去粗取精、去伪存真、由此及彼、由表及里」，形成概念、判断与规律性认识——写出假设：「我认为___，因为___，若对则___。」
4. **设计再实践检验**：为假设设计最小成本的验证动作（实验、试点、MVP、谈判试探），事先写明验收标准、观察指标与时间期限。
5. **执行并检验真理**：落地验证动作，只以实践结果判定假设真伪；对则固化为方法，错则定位错在哪一环（材料？加工？条件变了？）。
6. **修正认识进入下一循环**：把检验结论写回认知，更新假设与打法，明确「下一循环要比这一循环高级在哪」（更深一层规律 or 更大范围适用）。
7. **沉淀与迁移**：将经多循环验证的认识写成可复用的原则/SOP，标注适用边界（防经验主义），并把需他人验证的间接经验列成待亲验清单。

---

## 三论联动速查（模块1/2/3组合用法）

1. **结构层（资本论）**：价值从哪来、被谁拿走、矛盾在哪个环节积累 → 产出「利益与分配地图」。
2. **定主次（矛盾论）**：在结构暴露出的全部矛盾中锁定主要矛盾、判定主要方面、预判转化 → 产出「主攻方向」。
3. **行动闭环（实践论）**：把主攻方向变成假设→最小验证→验收→修正的循环 → 产出「行动与升级中的真知」。
4. **循环往复**：行动结果改变结构，结构催生新矛盾，新矛盾要求重新定主次——三论不是三步走，而是持续转动的飞轮。

**总纲一句话**：没有结构分析的主次是盲目的（缺资本论），没有主次的行动是分散的（缺矛盾论），没有行动闭环的分析是空转的（缺实践论）。


## `metadata/03-philosophy-and-praxis.json`（17 KB）

[
  {
    "id": "ancient-philosophy.reversal",
    "label": "古代哲学·反者道之动",
    "applicable_scenarios": ["判断持续降价何时会因服务缩水而流失客户", "识别加班开始拖慢交付的信号"],
    "limitations": ["仅凭趋势持续时间无法判断反转时点，先找出促使趋势掉头的机制和可观察信号。"],
    "related": ["矛盾论·矛盾双方的转化条件", "函数思维·极值与拐点"]
  },
  {
    "id": "ancient-philosophy.wu-wei",
    "label": "古代哲学·无为",
    "applicable_scenarios": ["精简成熟团队的逐级审批", "判断社区成员之间的分歧是否需要管理员介入"],
    "limitations": ["减少干预前先约定观察指标和介入条件，风险越界时及时行动。"],
    "related": ["复杂性科学·自组织", "系统论·系统杠杆点"]
  },
  {
    "id": "ancient-philosophy.strength-in-flexibility",
    "label": "古代哲学·柔弱胜刚强",
    "applicable_scenarios": ["为订单波动大的工厂设计弹性排班", "在交期谈判中用分批交付化解僵局"],
    "limitations": ["先划清安全和质量底线，再决定哪些条款或流程可以随情况调整。"],
    "related": ["工程学·鲁棒性", "矛盾论·对抗性矛盾与非对抗性矛盾"]
  },
  {
    "id": "ancient-philosophy.supreme-good-like-water",
    "label": "古代哲学·上善若水",
    "applicable_scenarios": ["新团队通过维护共用工具赢得协作机会", "从同行忽略的售后需求寻找市场切入点"],
    "limitations": ["长期承担无人愿做的工作前，确认受益方的实际需求和自己能承担的成本。"],
    "related": ["社会网络学·结构洞", "经济学·比较优势"]
  },
  {
    "id": "ancient-philosophy.doctrine-of-the-mean",
    "label": "古代哲学·中庸",
    "applicable_scenarios": ["按故障损失与交付成本设定测试深度", "随新员工的熟练程度调整指导频率"],
    "limitations": ["分别估算做得过多和不足的代价，别直接取两个方案的平均值。"],
    "related": ["工程学·约束与权衡", "经济学·边际分析"]
  },
  {
    "id": "ancient-philosophy.self-cultivation",
    "label": "古代哲学·修齐治平",
    "applicable_scenarios": ["主管先改进自己的反馈方式再推广团队规范", "从家庭垃圾分类试行经验出发组织社区活动"],
    "limitations": ["把小范围经验推广到更大群体前，重新核对参与者的权限、资源和动机。"],
    "related": ["古代哲学·控制二分法", "矛盾论·矛盾的特殊性"]
  },
  {
    "id": "ancient-philosophy.dichotomy-of-control",
    "label": "古代哲学·控制二分法",
    "applicable_scenarios": ["等待录用结果期间安排后续求职行动", "供应商延期时区分可自行调整和需要协商的事项"],
    "limitations": ["对无法单方面决定的结果，仍要列出可通过沟通或协作影响的环节。"],
    "related": ["古代哲学·消极想象", "系统论·系统杠杆点"]
  },
  {
    "id": "ancient-philosophy.negative-visualization",
    "label": "古代哲学·消极想象",
    "applicable_scenarios": ["辞职前推演求职周期超出预期时的生活安排", "重要演示前预演设备失灵时的替代方案"],
    "limitations": ["把最坏情形转成应对步骤和启动条件后停止推演，避免反复想象损失加重焦虑。"],
    "related": ["工程学·故障模式分析", "工程学·冗余设计"]
  },
  {
    "id": "ancient-philosophy.impermanence",
    "label": "古代哲学·无常",
    "applicable_scenarios": ["旺季扩招前检查需求能否延续", "连续求职受挫后重新审视岗位供给的变化"],
    "limitations": ["承认现状会变化并不能推断何时好转，应给等待设定复查日期。"],
    "related": ["古代哲学·反者道之动", "金融学·周期"]
  },
  {
    "id": "ancient-philosophy.dependent-origination",
    "label": "古代哲学·缘起性空",
    "applicable_scenarios": ["拆解门店业绩对选址、客群与店长经验的依赖", "评估平台补贴撤销后商家能否留住客户"],
    "limitations": ["列出同时存在的条件后，还需逐项检验移除它们会怎样，避免把巧合当成必要条件。"],
    "related": ["系统论·要素-连接-目标", "概率统计·相关≠因果"]
  },
  {
    "id": "ancient-philosophy.four-noble-truths",
    "label": "古代哲学·四圣谛",
    "applicable_scenarios": ["追查反复返工的原因并制定改进步骤", "梳理家庭分工冲突并约定可接受的改变"],
    "limitations": ["先让受影响的人说明问题缓解后应有的变化，再检验解决路径是否针对真实成因。"],
    "related": ["矛盾论·主要矛盾与次要矛盾", "回到真实世界·从模型到行动"]
  },
  {
    "id": "modern-philosophy.existence-precedes-essence",
    "label": "现代哲学·存在先于本质",
    "applicable_scenarios": ["因自认内向而犹豫是否尝试带团队", "转行前通过短期项目检验对自身能力的判断"],
    "limitations": ["尝试新身份时先明确对现有合作者的承诺和交接责任。"],
    "related": ["心理学·成长型思维", "现代哲学·自我塑造"]
  },
  {
    "id": "modern-philosophy.self-creation",
    "label": "现代哲学·自我塑造",
    "applicable_scenarios": ["在家人期待与个人兴趣之间选择专业", "决定是否接受与个人职业志向冲突的晋升"],
    "limitations": ["先写下自己愿意承担的代价，避免仅为反对他人而做相反的选择。"],
    "related": ["心理学·自我决定论", "经济学·机会成本"]
  },
  {
    "id": "modern-philosophy.absurdity-and-revolt",
    "label": "现代哲学·荒诞与反抗",
    "applicable_scenarios": ["长期项目被取消后重新选择值得继续的工作", "创作长期无人回应时寻找继续创作的个人理由"],
    "limitations": ["把愿意坚持的价值和当前做法分开，后者持续造成伤害时应允许改变或退出。"],
    "related": ["现代哲学·自我塑造", "经济学·沉没成本"]
  },
  {
    "id": "modern-philosophy.pragmatic-theory-of-truth",
    "label": "现代哲学·效果即真理",
    "applicable_scenarios": ["用独立上岗表现比较两套培训方法", "把管理理念之争转成可观察的协作结果差异"],
    "limitations": ["评估实际效果时同时检查长期代价和受影响群体，短期见效不能证明做法正当。"],
    "related": ["实践论·实践是检验真理的唯一标准", "经济学·外部性"]
  },
  {
    "id": "modern-philosophy.back-to-the-things-themselves",
    "label": "现代哲学·回到事情本身",
    "applicable_scenarios": ["观察用户在付款前停下的具体操作", "核对客服工单原文与管理层投诉摘要的差异"],
    "limitations": ["先分开记录所见现象和个人解释，再用更多样本检验解释能否成立。"],
    "related": ["人类学·田野调查/参与观察", "实践论·没有调查就没有发言权"]
  },
  {
    "id": "modern-philosophy.falsifiability",
    "label": "现代哲学·可证伪性",
    "applicable_scenarios": ["试销前约定哪些结果会推翻付费需求假设", "检查行业预测是否给出了可核对的期限和失败条件"],
    "limitations": ["检验概率预测要考察一组可比事件的结果，单次落空通常不足以推翻预测方法。"],
    "related": ["概率统计·贝叶斯更新", "认知心理学·确认偏误"]
  },
  {
    "id": "modern-philosophy.paradigm-shift",
    "label": "现代哲学·范式与范式转移",
    "applicable_scenarios": ["判断反复出现的实验异常是否要求重审理论前提", "新商业模式兴起时检查旧行业指标遗漏的价值来源"],
    "limitations": ["先排除测量错误和局部参数失准，再判断新框架能否同时解释既有事实与反复出现的异常。"],
    "related": ["现代哲学·可证伪性", "回到真实世界·地图不是疆域"]
  },
  {
    "id": "investing.margin-of-safety",
    "label": "投资大师思维模型·安全边际",
    "applicable_scenarios": ["下调盈利预期后检验买入价是否仍有折让", "收购门店前按保守现金流估算可接受报价"],
    "limitations": ["用保守估计的内在价值衡量折让，不能用相对历史高价的跌幅代替。"],
    "related": ["金融学·时间价值与贴现", "会计学·现金流为王"]
  },
  {
    "id": "investing.mr-market",
    "label": "投资大师思维模型·市场先生",
    "applicable_scenarios": ["股价因消息剧烈波动时重估经营前景", "收到差异悬殊的股权报价时确定谈判底价"],
    "limitations": ["把报价变化归因于情绪之前，先查是否出现改变现金流或偿债能力的新信息。"],
    "related": ["投资大师思维模型·安全边际", "信息论·信噪比"]
  },
  {
    "id": "investing.circle-of-competence",
    "label": "投资大师思维模型·能力圈",
    "applicable_scenarios": ["投资常用品牌前检验自己能否解释其盈利来源", "跨行创业前划分可独立判断和需要请教的事项"],
    "limitations": ["用能否讲清关键变量和失败条件检验理解程度，圈外领域可先小规模学习验证。"],
    "related": ["语言表达·费曼技巧", "实践论·直接经验与间接经验"]
  },
  {
    "id": "investing.economic-moat",
    "label": "投资大师思维模型·护城河",
    "applicable_scenarios": ["评估客户更换软件供应商的迁移成本", "判断竞争对手复制低成本供应链需要哪些投入"],
    "limitations": ["仅凭市场份额或先发时间无法确认优势持久性，还要核实对手复制或绕开优势的成本。"],
    "related": ["复杂性科学·网络效应", "历史学·路径依赖"]
  },
  {
    "id": "investing.second-level-thinking",
    "label": "投资大师思维模型·第二层思维",
    "applicable_scenarios": ["财报公布前比较个人盈利预测与价格隐含预期", "进入热门行业前推演同行集中扩产对利润的影响"],
    "limitations": ["提出不同判断后，还要说明共识遗漏了什么，以及当前价格是否已反映这项差异。"],
    "related": ["金融学·反身性", "投资大师思维模型·逆向投资"]
  },
  {
    "id": "investing.contrarian-investing",
    "label": "投资大师思维模型·逆向投资",
    "applicable_scenarios": ["同行业股票遭集中抛售时区分短期恐慌与永久性损失", "市场追捧新技术时检验估值依赖的增长假设"],
    "limitations": ["先独立估算价格偏离价值的幅度，别仅因市场情绪极端就逆向交易。"],
    "related": ["投资大师思维模型·第二层思维", "金融学·周期"]
  },
  {
    "id": "investing.long-term-compounding",
    "label": "投资大师思维模型·长期主义与复利",
    "applicable_scenarios": ["评估企业留存利润再投资的长期回报", "比较持续积累专业技能与频繁换行的长期收益"],
    "limitations": ["定期核对新增投入的回报，原有优势消失时应重新评估继续持有的理由。"],
    "related": ["函数思维·指数与复利", "经济学·沉没成本"]
  },
  {
    "id": "investing.munger-checklist",
    "label": "投资大师思维模型·芒格检查清单",
    "applicable_scenarios": ["并购表决前检查提案人的奖金安排与利益冲突", "追加投资前寻找团队因既有投入而忽略的反证"],
    "limitations": ["对可能改变决定的偏差逐项记录证据和应对措施，避免勾完清单就默认风险已解除。"],
    "related": ["经济学·激励机制", "认知心理学·确认偏误"]
  },
  {
    "id": "self-management.gtd",
    "label": "自我管理·GTD",
    "applicable_scenarios": ["把分散在邮件和聊天里的承诺汇总成待办", "每周梳理并行项目中等待他人回复的事项"],
    "limitations": ["回顾清单时为每个可推进的项目明确下一步动作，避免反复整理却没有执行。"],
    "related": ["自我管理·两分钟法则", "回到真实世界·从模型到行动"]
  },
  {
    "id": "self-management.habit-loop",
    "label": "自我管理·习惯回路",
    "applicable_scenarios": ["寻找工作遇阻时替代刷手机的短暂放松方式", "把晚饭后收拾餐桌设为散步的固定提示"],
    "limitations": ["先确认旧习惯带来的实际奖赏，再检验替代行为能否满足同一需求。"],
    "related": ["脑科学·多巴胺奖赏回路", "自我管理·两分钟法则"]
  },
  {
    "id": "self-management.backward-planning",
    "label": "自我管理·目标倒推",
    "applicable_scenarios": ["从申请截止日倒排作品集制作和评审时间", "从产品上线验收条件反推本周开发任务"],
    "limitations": ["给关键依赖留出缓冲，一旦前置条件变化就重新安排里程碑。"],
    "related": ["工程学·分解与模块化", "系统论·时间延迟"]
  },
  {
    "id": "self-management.first-things-first",
    "label": "自我管理·要事第一",
    "applicable_scenarios": ["在会议密集的工作周为长期研究保留整段时间", "在日常故障处理之外安排预防性维护"],
    "limitations": ["先核实延迟处理的实际后果，紧急且损失重大的事项仍须优先处理。"],
    "related": ["经济学·机会成本", "自我管理·目标倒推"]
  },
  {
    "id": "self-management.energy-management",
    "label": "自我管理·精力管理",
    "applicable_scenarios": ["根据注意力高峰调整写作与例会时段", "为连续高强度客户沟通安排恢复时间"],
    "limitations": ["休息后仍难投入时，检查情绪消耗和任务意义感，避免只靠延长睡眠解决。"],
    "related": ["生理学·昼夜节律", "生理学·应激与超量恢复"]
  },
  {
    "id": "self-management.two-minute-rule",
    "label": "自我管理·两分钟法则",
    "applicable_scenarios": ["集中处理收件箱时顺手确认会议时间", "把每天阅读的起步动作缩减为读一页书"],
    "limitations": ["专注工作时先记下临时琐事，留到集中清理时再判断能否立即做完。"],
    "related": ["自我管理·GTD", "脑科学·心流"]
  },
  {
    "id": "self-management.flow",
    "label": "自我管理·心流",
    "applicable_scenarios": ["为编程练习设置难度递进且能即时测试的小目标", "将长篇写作拆成有明确完成标准的专注时段"],
    "limitations": ["沉浸感无法证明工作方向正确，结束后仍要按预定标准检查产出。"],
    "related": ["脑科学·刻意练习", "心理学·心流"]
  },
  {
    "id": "self-management.after-action-review",
    "label": "自我管理·复盘机制",
    "applicable_scenarios": ["项目延期后逐项核对原计划与实际耗时", "活动结束后找出下次可重复验证的招募做法"],
    "limitations": ["先还原当时可获得的信息，再区分决策质量与偶然结果，避免凭成败追责。"],
    "related": ["实践论·实践-认识-再实践-再认识", "历史学·辉格史观批判"]
  },
  {
    "id": "praxis.single-model-trap",
    "label": "回到真实世界·单一模型陷阱",
    "applicable_scenarios": ["检查员工离职分析是否只考虑了薪酬", "排查把销量下滑一概归因于广告投放的盲点"],
    "limitations": ["补充视角时要求它解释原模型遗漏的现象，避免堆砌结论相同的模型。"],
    "related": ["认知心理学·确认偏误", "历史学·多重因果"]
  },
  {
    "id": "praxis.interdisciplinary-cross-validation",
    "label": "回到真实世界·跨学科交叉验证",
    "applicable_scenarios": ["从现金流和家庭分工分别评估异地跳槽方案", "比较定价分析与用户访谈对续费下降的解释"],
    "limitations": ["先独立推导各自结论，再核对是否依赖同一假设或数据源，避免把重复引用当成多重证据。"],
    "related": ["回到真实世界·单一模型陷阱", "现代哲学·可证伪性"]
  },
  {
    "id": "praxis.from-models-to-action",
    "label": "回到真实世界·从模型到行动",
    "applicable_scenarios": ["为候选店址的客流实测指定负责人和截止日", "转行前试做一项典型任务以检验岗位匹配度"],
    "limitations": ["执行前写明哪种结果会改变决定，避免用完成任务代替验证假设。"],
    "related": ["实践论·知行合一", "工程学·MVP与快速迭代"]
  },
  {
    "id": "praxis.lollapalooza-effect",
    "label": "回到真实世界·lollapalooza效应",
    "applicable_scenarios": ["分析杠杆买入、价格上涨和跟风交易如何相互放大", "排查限时优惠、好友推荐和销量排行叠加引发的抢购"],
    "limitations": ["逐项说明各因素如何相互强化，仅列出多个并存因素无法证明放大效应。"],
    "related": ["系统论·正/负反馈回路", "金融学·反身性"]
  },
  {
    "id": "praxis.map-is-not-the-territory",
    "label": "回到真实世界·地图不是疆域",
    "applicable_scenarios": ["客服满意度上升但投诉增多时核对问卷覆盖人群", "预测库存充足却频繁缺货时核查各门店的实际分布"],
    "limitations": ["发现现场与模型冲突时先核实观测口径，再修正失效的假设，避免凭单个特例否定整个模型。"],
    "related": ["现代哲学·回到事情本身", "系统论·系统边界"]
  }
]


## `examples/02-first-100k-compound-plan.md`（17 KB）

# 样例 02 · 人生第一个 10 万怎么规划才叫复利

问题类型：投资/资产配置 + 涉钱（实际调用：金融学、会计学、函数思维、投资大师思维、资本论、古代哲学 + 矛盾论、实践论收束）

---

## 问题背景（原样提问）

> 24 岁，毕业没多久，工作 2 年，积蓄 10 万，无负债。计划 30 岁之前结婚，并且有一套自己的住房，尽量不负债，手上还需要留有现金流。人生第一个 10 万该怎么规划，才能实现轻松人生？

---

## 裸 AI 输出（未加载技能，真实抓取）

同一份背景，分别用 **ChatGPT（思考模式）** 与 **Gemini（Flash 扩展思考）** 实跑的完整回答，截图未修饰。

### 图 1 · ChatGPT（思考模式）

![ChatGPT 思考模式对例 02 问题的完整回答](assets/baseline-chatgpt-thinking-ex02.webp)

### 图 2 · Gemini（Flash 扩展思考）

![Gemini 扩展思考对例 02 问题的完整回答](assets/baseline-gemini-flash-ex02.webp)

### 文字摘要

**ChatGPT**：先给结论——"重点不是追求收益，而是把它变成未来 5 年的选择权"，并指出最大财富来源不是投资收益而是收入增长能力（10 万年化 5% 一年才 5000 元；工资每月 +3000 元一年就 3.6 万）。再把 10 万拆成四个账户：安全现金 30%（3 万，约 6 个月）、买房基金 50%（5 万）、自我投资 15%（1.5 万，英语/编程/AI 工具/行业认证）、投资尝试 5%（5000 元，目的是建立习惯不是赚钱）。然后三节分别说"30 岁买房关键不是存款是收入"、"不要为买房牺牲现金流（房贷 ≤ 月收入 30%、留 6 个月现金、不影响结婚生育）"、给出 24–25 / 26–28 / 29–30 三段资产路线。最后把"轻松人生"重写成公式：**高收入 + 低负债 + 持续储蓄 + 健康身体 + 稳定关系**，并列出 30 岁的五项指标（现金资产 30–50 万、房可买但不透支、月收入至少达当前的 1.5–2 倍、投资账户开始形成、无高息负债）。

**Gemini**：先做现实测算与战略定位——全款购房需 6 年内年均净储蓄 12–25 万，与"轻松人生"相背离；更优解是**公积金低息负债 + 充裕手头现金**（首付 30–40%，月供控制在月收入 20–25%，保留 10–15 万流动资产）。再把 6 年目标拆成四个量级（首付及税费 35–45 万、装修家电 10–12 万、结婚启动金 5–8 万、持续安全现金流 8–10 万）。配置上分三池：流动防御池 20%（2 万，货基/活期）、确定目标池 65%（6.5 万，中短债/同业存单指数/低波固收+，年化 2.5–3.8%）、增值体验池 15%（1.5 万，宽基指数定投）。附一张 6 年积累曲线与可调参数表（本金 10 万、月追加 5000、年化 4%、余额 6 年 → 30 岁预期 **¥533,187**）。最后五条带时间编号的行动清单（本周完成 / 本月完成 / 下月发薪日 / 24–28 岁延后买房 / 执行期月供 ≤ 25%），并问要不要按真实流水精确测算。

**读数（这一段是重点，别跳）**：这两份回答已经把我原本想声称的优势几乎全部吃掉了——结论直断、收入端 > 投资收益、期限分账、甚至"不负债买房不可行、应该让掉这一条"（Gemini 直接算了年均需存 12–25 万而判不可行，比本例的结论更量化）。Gemini 的复利测算也自洽：按同参数复算得 ¥532,645，与它的 ¥533,187 差 0.1%。

真正剩下的差异只有四条，而且每条都能指认：

1. **有执行时间，没有判据日期。** Gemini 的"本周/本月/下月发薪日"是动作排期；两份都没写"若 X 在 T 前未达成 → 判定 Y 失效 → 执行 Z"。技能的 P1–P5 带对账日期、归因分支与退出判据。
2. **成功后如何归因，两份都没处理。** 若 30 岁真到 50 万，是收入增长能力还是撞上牛市/家庭支援？技能用变量分离把增益拆成「月净存增量」与「年化贡献」两项分别对账。
3. **没有自我否定，而且代价可指认。** ChatGPT 算"每年存 8 万、6 年 → 10 万 + 48 万 = 58 万"是纯加法，漏掉了它自己主张的复利；按同口径复利算应为 **77.6 万**。这不是笔误，是同一份回答里两处口径不一致，而没有任何地方提醒读者去查。
4. **隐含假设未集中声明。** ChatGPT 假设"每月支出 4000 左右""每年存 8 万"；Gemini 假设"二线及以上 80–150 万""公积金 2.85%""中短债 2.5–3.8%"。数字都合理，但都没标出处、没标"需查证"，也没写"若你所在城市房价翻倍，本方案哪一条先失效"。

---

## 技能输出（加载 cross-disciplinary-models）

### 结论直断

**你的问题里没有"如何让 10 万复利"这一项，它是个伪选项。** 10 万本金在 6 年里的复利效应，量级远小于同期"储蓄率"的变化——本例中提高储蓄率的终值贡献约是提升收益率的 **2.8 倍**（见下文测算）。所以真正的答案是：把这 10 万当作**安全垫，不当作资本**，把复利的主战场放到收入端与储蓄率上。（置信度 0.8）

**"30 岁前买房 + 不负债 + 留有现金流"三条不可能同时成立**，必须显式让掉一条。建议让掉"不负债"：无负债买房意味着掏空全部流动性，这会直接摧毁"手上要有现金流"这条更硬的目标。（置信度 0.75）

**"轻松人生"作为目标会被它自己摧毁**：以轻松为取向 → 回避前期必要摩擦 → 能力存量不增长 → 三十岁后更不轻松。它是本问题里唯一属于哲学层的错误前提。

### 矛盾定位

- **全部矛盾**：同一笔钱要同时充当首付与现金流（安全垫 vs 增值资本）／六年内刚性大额支出（婚礼、首付、装修）vs 长期复利所需的时间／提高储蓄率 vs 恋爱婚姻与健康投入／房产作为安全感来源 vs 作为不产生现金流的资产／人力资本增值 vs 金融资本增值争夺注意力／当下想轻松 vs 前期必要摩擦。
- **主要矛盾**：**六年内的刚性大额支出与"让本金进入长期复利"之间的矛盾**——本质是同一笔 10 万被要求同时扮演两个角色。
- **矛盾的主要方面**：**目前是"刚性支出"这一方占支配地位**。它规定了这 10 万的性质是**过渡性储备金**，不是投资本金。因此姿态是防守 + 把进攻移到收入端，而不是"配置出高收益"。
- **转化信号**：① 首付蓄水池达到目标城市门槛（≥40% 总价）→ 主要矛盾转为"选筹与负债结构"；② 主业收入年增速连续 2 年 > 8% → 人力资本路径被验证，可上调金融资产的风险敞口；③ 目标城市租金收益率回升到 > 2.5%，或房价收入比降到 6 以下 → "必须买房"的前提松动，矛盾性质改变。

### 多模型透视

**【会计学·净资产口径与现金流为王】** 先把"轻松人生"翻译成可核验口径：不是收入高，而是**净资产（资产 − 负债）与可动用现金的月数**。倒推你的历史行为：24 个月存下 10 万 → 月均净存约 **4.2k**（这个数字比你的收入更真实，也是全盘测算的起点）。→ 判断：你的财务健康度目前完全由储蓄能力决定，而非资产决定——资产端只有 10 万，几乎不产生可感知的现金流。

**【函数思维·指数与复利、凸性与凹性】** 复利公式里权重最大的是**时间与投入额**，不是收益率。按 6 年（72 个月）测算：

| 情形 | 月净存 | 年化 | 30 岁时金融净资产（含现有 10 万） |
|---|---|---|---|
| A 基准 | 4.2k | 4% | 约 **46.8 万** |
| B 只改储蓄率 | 8.4k | 4% | 约 **80.9 万**（+34 万） |
| C 只改收益率 | 4.2k | 10% | 约 **58.9 万**（+12.2 万，且 10% 长期可持续已是乐观假设） |

→ 判断：**B − A（+34.1 万）≈ 2.8 × (C − A)（+12.2 万）**。在第一个 10 万的量级上，"投什么"的权重远低于"存多少"。另外看凸性：24 岁最大的资产是**未来 40 年收入现金流的贴现值**（按现值粗算百万量级），金融资本 10 万只是零头——所以最优先的动作是保护那个大头不被一次意外（健康失业、无保险的大病、错误担保）打断，而不是给小头增值。

**【金融学·期限错配、流动性、风险收益对称】** 你的六年里有两笔**短期限刚性负债**（婚礼、首付），期限错配的定义就是"用短期负债支持长期资产"——把它搬到个人财务上：把 3 年内要用的钱放进股市，等于用流动性换不确定的收益。→ 判断：这 10 万必须先按**期限分账**，而不是按"风险偏好"分账；分账标准是"这笔钱最早什么时候必须花掉"。同时，任何"低风险高收益"的推荐都按定义不成立——它只是把风险转移给了看不见的对手方。

**【投资大师·能力圈与安全边际】** 只有 10 万本金的阶段，安全边际的个人版本不是"股票打折"，而是**12 个月的现金 + 无负债 + 不追加**；能力圈版本不是"我买了指数基金"，而是"我能说清这笔钱赚的是谁的钱、为什么轮到我赚"。→ 判断：把学投资的时间预算压到最低，把钱和注意力优先投到主业能力上——这不是保守，是在本金量级小的时候正确排序。

**【资本论·劳动力成为商品与 G-W-G′】** 独立增量视角，其他学科给不出：你的工资在马克思口径下等于**劳动力的价值**（维持你再造所需），它不增殖；钱要成为资本必须进入 G-W-G′（货币→商品→更多货币），即持有**某种剩余索取权**（股权、出租权、生意）。据此看你的两个"资产愿望"：自住房**不产生 G′**——它是预付消费，收益只体现为"省下的租金"，把它当投资会让你的判断系统性偏乐观；而 30 岁前最可行的第一个剩余索取权通常是"极小比例的股权类资产"，其现实功能不是让你发财，是**让你有资格持续观察资本如何分配**。→ 判断：不要把"买房"当成"成为资本所有者"，两者在你的量级上是两件事。

**【古代哲学·反者道之动、控制二分法】** 事物发展到极点必然向反面转化——"追求轻松"走到极端就是脆弱；斯多葛控制二分法把目标重划：可控的是储蓄率、技能、支出结构、保险，不可控的是房价、市场涨跌、行业景气。→ 判断：你的方案里所有建立在不可控变量上的部分（"赶在房价涨之前买"、"押某类资产翻倍"）都应删除；"轻松"应被替换为"**确定性**"——由 12 个月跑道和无负债带来的那种轻松，才是可复制的轻松。

### 交叉验证

- **共识区（高置信，0.85+）**：会计学、函数思维、金融学、投资大师四条视角独立指向同一结论——**先保护现金流与收入端，再谈配置**。六个模型无一支持"把这 10 万拿去搏收益"。
- **冲突区（真正的不确定性）**：会计学 + 金融学主张"10 万应作为储备金，别进权益"；投资大师 + 函数思维主张"年轻人应尽早建立长期权益敞口，否则学不会承受波动，复利时间也浪费在前 6 年"。**裁决**：用主要矛盾定权重——刚性支出占支配地位，所以**储备金优先**；但冲突本身给出一个可验证的中间解：在承诺的 12 个月安全垫之外，划出不超过 1 万进入权益类，作为"学费仓"（目的是建立能力圈，不承担增值任务）。这一裁决的可推翻条件是：**若 6 年内婚礼与首付目标被明确推迟到 32 岁之后**，刚性支出方失去支配地位，权益敞口应立即上调，冲突结论翻转。

### 行动方案

| # | 动作 | 金额 | 期限 |
|---|---|---|---|
| 1 | **期限分账**：安全垫 5 万（≥12 个月家庭最低支出，货基/短债）；首付蓄水池 3.5 万（期限与购房时间匹配的存款/中短债）；学费仓 1 万（权益类，建立承受波动的 firsthand 经验）；人力资本与应急 0.5 万（技能、体检、迁移成本） | 合计 10 万 | 即刻，且各账户不得互借 |
| 2 | **补齐保险**：百万医疗 + 定期寿险（若成为家庭主要收入方），保护的正是那个百万量级的人力资本现值 | 年保费千元级（按实际报价查证，不在此给数） | 3 个月内 |
| 3 | **把目标从"收益率"改成"储蓄率"**：30 个月内月净存 4.2k → 6k；再 30 个月 → 8.4k（对应终值 +34 万，超过任何可期的收益改善） | 0 元 | 每季度对账一次 |
| 4 | **重设买房约束**：放弃"不负债"，改为两条硬约束——月供 ≤ 家庭税后收入 25%，且月末可动用现金 ≥ 12 个月支出 | — | 购房决策前置条件 |
| 5 | **把"轻松"改写为可验证目标**：30 岁生日当月核对净资产口径，见下方 P5 | — | 2032 年当月 |

### 验证与对账

- **P1｜瓶颈位置**：若 2027-06-30 月均净存仍 < 5k → 判"瓶颈在收入端而非配置端"，执行：金融学习预算清零，全部转向主业能力与议价动作。
- **P2｜人力资本路径**：若连续 24 个月主业收入年增速 < 5% → 判"该路径失效"，执行：把人力资本与应急预算从 0.5 万提到 3 万，或开第二条收入曲线（**但不得动用首付蓄水池**）。
- **P3｜买房性质**：若目标城市 90㎡ 总价 ÷ 家庭税后年收入 > 8，且年租金 ÷ 房价 < 1.5% → 判"这是消费不是投资"，执行：推迟至 32 岁后，或改小户型/次中心。
- **P4｜负债红线**：任何时点月供 > 税后 25%，或可动用现金 < 12 个月支出 → 无条件停止一切追加投入，先修复流动性。
- **P5｜30 岁对账（净资产口径）**：2032 年当月，(房产市值 − 剩余贷款) + 金融资产 ≥ **45 万** → 路径成立；35–45 万 → 部分成立（储蓄率提升不及预期，收入端是下一阶段主攻）；< 35 万 → 前提被证伪，须重构收入结构而非优化配置。
- **归因预置**：若 P5 达成且高于 45 万，须回答"是储蓄率还是运气（收入意外上涨/资产牛市）"——用**变量分离**检验：把增益拆解为「月净存增量」与「年化贡献」两项分别对账，若年化贡献占比 > 1/3，则下次不要把它当作能力复制。

### 本分析可能错在哪（自检）

1. **月均净存 4.2k 是从"24 个月存 10 万"倒推的**，若其中包含年终奖、家里给的钱或一次性收入，则储蓄率的真实基线更低，情形 A/B 的对比要重算（B 的可行性下降）。
2. **婚礼与首付的量级我没有你的城市数据**：总价、首付比例、婚礼支出三项必须你填。若目标是一线城市，"30 岁前首付"的数学缺口会大到让 P3 直接判"不买"，结论方向会变。
3. **3 倍这个数字依赖"10% 年化可持续"这一乐观假设**；如果实际可获得的年化只有 4%（无风险），那么收益率杠杆几乎为零，"只管储蓄率"的结论会更极端地成立——这个偏差方向对我有利，但我不替你假设。
4. **"让掉不负债"这一刀有反例**：若你所在家庭把无负债视为婚姻前置条件（而非财务条件），那它是刚性约束，需要改动的就是"30 岁前"这个时间点。这是矛盾的特殊性——别人的方案不适配你的语境。

---

## 差异点逐条

对象是上面那两份**真实旗舰模型回答**。

| 维度 | 裸 AI（ChatGPT / Gemini 实跑） | 技能输出 |
|---|---|---|
| 结论直断 | ✅ 两份都有明确取向 | ✅ 额外带置信度 |
| 收入端 > 投资收益 | ✅ ChatGPT 已给出同一定性结论 | ✅ 把它算成 2.8 倍的可复核数字（46.8 / 80.9 / 58.9 万） |
| 期限分账 | ✅ 四账户 / 三池，结构一致 | ✅ 同样分账，额外规定"各账户不得互借" |
| 不负债不可行 | ✅ Gemini 算了年均需存 12–25 万，比本例更量化 | ⚠️ 结论相同，量化强度不如它 |
| 重定义"轻松" | ✅ ChatGPT 给了可检验公式 | ⚠️ 同样重定义（→ 确定性），无优势 |
| 复利测算自洽 | ✅ Gemini 复算仅差 0.1% | ✅ 同样自洽；但 ChatGPT 的 58 万漏计复利（应为 77.6 万） |
| 判据日期与退出 | ❌ 只有动作排期与目标指标，无"未达标则如何归因" | ✅ P1–P5 带日期、归因分支、退出判据 |
| 成功后归因 | ❌ 两份都没处理 | ✅ 变量分离：拆成储蓄增量与年化贡献分别对账 |
| 自我否定 | ❌ 无（只有系统层的"请核实信息"） | ✅ 自陈 4 处未验证前提与推翻后果 |
| 假设集中声明 | ⚠️ 假设存在但散落且不可追溯 | ✅ 开头列关键假设，房价/婚礼量级标为"需你填" |
| 结构层解释 | ⚠️ Gemini 的实践结论等价（低息负债+留现金） | ✅ 多一层解释：自住房不产生 G′，是预付消费，防止把"买房"误读成"成为资本所有者" |

一句话：**在这个问题上，强模型已经能做到 90%；技能剩的价值不在分析能力，而在"能不能在 2027-06-30 和 30 岁生日当月被判对错"。**差异表里那四个 ❌ 才是本仓库该主打的东西。


## `references/03-philosophy-and-praxis.md`（16 KB）

# 03 哲学与自我管理

> 使用说明：本文件是 cross-disciplinary-models 技能参考库的「哲学与自我管理」组，覆盖古代哲学、现代哲学、投资大师思维、自我管理、回到真实世界（模型综合）共 5 个模块。
> 当分析任务涉及价值取向与意义感、情绪稳态、长期决策准则、个人时间与精力秩序、以及收尾前的模型自检时，加载本文件查阅。
> 每个模型给出「一句话原理 + 可直接套用的提问模板」；分析时先扫描各模块的提问，命中即深入，不命中即跳过，避免为用模型而用模型。
> 《资本论》《矛盾论》《实践论》三篇的流程骨架已独立成 `00-three-methodologies.md`（每次分析必加载），不在本文件内。

---

## 模块1：古代哲学

**一句话定位**：提供看待变化、行动与心性的底层操作系统——在不确定性中保持方向感与内心稳定。

**核心模型**：
- **反者道之动（道家）**：事物发展到极点必然向反面转化，循环往复是道的运动方式
  → 分析时的提问：「这个趋势是否已接近极端？反转的条件和信号是什么？」
- **无为（道家）**：不是不做事，而是不妄为——顺应事物自身规律，在最省力的节点介入
  → 分析时的提问：「我是在顺水推舟还是逆流硬干？哪个动作是多余的人为干预？」
- **柔弱胜刚强（道家）**：柔弱者具有适应性、存续力和渗透力，刚强者易折
  → 分析时的提问：「这个系统里谁看起来弱但活得久？刚性方案会在哪个应力点断裂？」
- **上善若水（道家，补充）**：水善利万物而不争，处众人之所恶；最高的策略形态是像水一样利他、居低、随形而势不可挡
  → 分析时的提问：「我能否用成就他人而非争夺的方式达成目标？最低、最不被争抢的位置藏着什么势能？」
- **中庸（儒家）**：不偏不倚、无过无不及，在具体情境中把握最恰当的度，而非简单折中
  → 分析时的提问：「两个极端各自的代价是什么？当前情境下恰到好处的『度』在哪里？」
- **修齐治平（儒家）**：修身→齐家→治国→平天下，改变外部世界从改变自己的最近圈层开始，逐圈外推
  → 分析时的提问：「我想影响的圈层与我实际可控的圈层之间，隔了几层？我这一环修好了吗？」
- **控制二分法（斯多葛）**：把事情分为「我能控制的」与「我不能控制的」，全部精力投入前者，对后者平静接受
  → 分析时的提问：「这个烦恼里，哪些变量在我控制之内？我有多少情绪花在了不可控项上？」
- **消极想象（斯多葛，补充）**：预先在想象中经历最坏结果（premeditatio malorum），以消解恐惧、校准珍惜、预置预案
  → 分析时的提问：「最坏情况具体长什么样？我能否承受？哪个预案现在就该准备？」
- **无常（佛家）**：一切现象皆处于生灭变化之中，没有任何状态会永恒持续
  → 分析时的提问：「我是否把当前的顺境/逆境当成了常态？哪些前提正在悄悄变化？」
- **缘起性空（佛家）**：万物依因缘而生、没有独立不变的自性；任何存在都是条件网络的产物
  → 分析时的提问：「这个结果依赖哪些条件（因缘）？抽掉哪个条件它就瓦解？」
- **四圣谛（佛家，补充）**：苦（承认问题）→集（找到成因）→灭（确认可解）→道（执行路径），是一套古老的结构化问题解决框架
  → 分析时的提问：「我是否在回避承认『苦』？成因（集）找准了吗？通往『灭』的路径拆出来了吗？」

**典型适用场景**：
- 趋势极值判断与拐点预判（反者道之动、无常）
- 战略节奏与介入时机选择：何时进、何时守、何时不干预（无为）
- 高压与不确定环境下的情绪管理与决策稳定（控制二分法、消极想象）
- 长期竞争中的韧性建设与姿态设计（柔弱胜刚强、上善若水）
- 结构性问题的根因拆解（缘起性空、四圣谛）
- 个人影响力扩张的次序设计（修齐治平）

**常见误用**：
- 把「无为」当成不作为、躺平的借口（无为是精准作为，不是放弃作为）。
- 把「中庸」理解成和稀泥、各打五十大板（中庸要求的是情境中的最优解，往往立场鲜明）。
- 用「无常」消解一切行动的意义（无常恰恰说明窗口期有限，更应果断）。
- 用控制二分法逃避责任（对「不可控」的判定本身常被偷懒扩大）。
- 把「柔弱」误读为软弱可欺（柔弱是主动选择的策略姿态，背后是对时势的判断）。
- 消极想象做成焦虑反刍（它的终点是预案与珍惜，不是反复咀嚼恐惧）。

---

## 模块2：现代哲学

**一句话定位**：提供关于自我、真理与认识的现代工具——回答「我是谁、什么算对、如何看清楚」。

**核心模型**：
- **存在先于本质（存在主义）**：人没有预定好的「本质」，你是你一系列选择的总和；本质由行动塑造
  → 分析时的提问：「我在用『我就是这样的人』逃避哪个本可以做的选择？下一步行动在把我塑造成什么？」
- **自我塑造（存在主义）**：通过主动承担选择的全部责任来定义自己，拒绝把定义权交给环境与他人
  → 分析时的提问：「这个决定是我自己做的，还是默认了别人的脚本？」
- **荒诞与反抗（加缪，补充）**：世界本无先验意义；承认荒诞后不逃避、不自欺，以持续的反抗、自由与激情活在当下
  → 分析时的提问：「当外部意义崩塌时，支撑我继续行动的是什么？我是在反抗还是在认命？」
- **效果即真理（实用主义）**：一个观念的意义与价值在于它带来的实际后果；有用且经得起实践检验的才是真的
  → 分析时的提问：「这个理论/方案落地后会产生什么可观察的差别？如果两种说法效果相同，争论还有意义吗？」
- **回到事情本身（现象学）**：悬置先入为主的理论与立场，直接描述现象呈现的样子，从一手经验出发
  → 分析时的提问：「我看到的是事实本身，还是被概念、KPI、叙事过滤后的版本？原始数据和一线现场说了什么？」
- **可证伪性（证伪主义，波普尔）**：一个理论科学的标志是它能被经验证伪；无法被任何观察推翻的命题不是科学命题
  → 分析时的提问：「什么证据出现时，我愿意承认自己错了？我的判断是否被设计成了『怎么都对』？」
- **范式与范式转移（库恩，补充）**：科学在范式内做常规解题，反常积累到临界点引发范式革命；范式决定人们能提出什么问题
  → 分析时的提问：「这个领域的现行范式是什么？哪些『反常』正在积累到必须换范式的程度？」

**典型适用场景**：
- 个人定位、职业转型与身份危机（存在主义）
- 方案评估与理论之争的裁决：谁的效果好谁对（实用主义）
- 用户研究、一线调研、破除汇报滤镜（现象学）
- 评估预测、模型、商业模式是否靠谱（证伪主义）
- 行业范式判断：什么时候该守旧范式、什么时候押新范式（库恩）

**常见误用**：
- 把实用主义庸俗化为「有用就是正义」「成王败寇」（它讨论的是真理标准，不是价值豁免）。
- 把「回到事情本身」当成拒绝一切理论（现象学是暂时悬置而非永久抛弃框架）。
- 误用证伪主义否定一切统计性、概率性知识（可证伪针对全称命题，概率命题需用贝叶斯思路处理）。
- 用「存在先于本质」为反复横跳背书（自由选择伴随全部责任，不是免责卡）。
- 把「范式转移」当时髦词滥用，把普通迭代也喊成革命（范式革命的标志是旧范式无法解释的反常成堆）。

---

## 模块3：投资大师思维模型

**一句话定位**：把资本市场的生存智慧移植为通用决策纪律——管理风险、守住边界、逆向思考、延迟满足。

**核心模型**：
- **安全边际（格雷厄姆）**：以显著低于内在价值的价格买入，为判断错误、坏运气和未知风险预留缓冲
  → 分析时的提问：「如果我错了20%-30%，这个决策还成立吗？我的缓冲垫有多厚？」
- **市场先生（格雷厄姆，补充）**：把市场波动拟人化为情绪无常的报价员——他是仆人不是向导；你利用他的情绪，不被他感染
  → 分析时的提问：「当前的报价/评价反映价值，还是反映『市场先生』的情绪？我在利用波动还是被波动利用？」
- **能力圈（巴菲特）**：只在自己真正懂的领域下注；圈的大小不重要，清楚圈的边界才重要
  → 分析时的提问：「这个问题在我的能力圈内还是圈外？我是真懂，还是只是熟悉？」
- **护城河（巴菲特）**：企业抵御竞争的结构性优势：无形资产、转换成本、网络效应、成本优势
  → 分析时的提问：「这个优势是结构性的还是阶段性的？竞争对手复制它需要多大代价？」
- **第二层思维（霍华德·马克斯）**：第一层思维看直接因果，第二层思维追问「大家都知道了会怎样」——预期已计入价格，超额收益来自与共识不同且正确的判断
  → 分析时的提问：「我的结论和共识一样吗？如果一样，机会还剩多少？共识错在哪？」
- **逆向投资（邓普顿/马克斯）**：最大机会出现在极度悲观时，最大风险潜伏在极度乐观时；他人恐慌时贪婪，他人贪婪时恐慌
  → 分析时的提问：「当前情绪是极端悲观还是极端乐观？价格里计入了多少恐惧/贪婪？」
- **长期主义与复利**：时间与再投入让微小优势指数级放大；复利的敌人是中断（重大亏损、频繁换道）
  → 分析时的提问：「这件事做十年会累积成什么？什么会让我的复利中断？」
- **芒格检查清单（查理·芒格）**：决策前系统过一遍常见误判心理与跨学科模型清单，用流程对抗大脑的天然缺陷
  → 分析时的提问：「激励、嫉妒、确认偏误、沉没成本……这个决定里哪些心理偏差在起作用？」

**典型适用场景**：
- 投资与一切重大资源投入决策（安全边际、市场先生）
- 职业与创业方向选择：在哪下注、凭什么赢（能力圈、护城河）
- 评估热门赛道与群体共识的含金量（第二层思维、逆向投资）
- 构建个人/组织长期优势与节奏（复利、长期主义）
- 重大拍板前的系统性风险审计（检查清单）

**常见误用**：
- 把安全边际理解成「越便宜越好」（廉价劣质资产没有安全边际，安全边际锚定的是价值而非价格）。
- 用能力圈拒绝学习新东西（能力圈应当缓慢扩大，边界清晰不等于边界封死）。
- 为逆向而逆向（共识大多数时候是对的；逆向的前提是第二层思维给出独立论证）。
- 把长期主义当成永不止损的借口（长期持有的前提是基本面未变，错了要认）。
- 滥用护城河概念，把一切先发优势都称为护城河（先发不是护城河，结构性复制成本才是）。

---

## 模块4：自我管理

**一句话定位**：把认知转化为产出的执行系统——让正确的事持续发生，而不依赖意志力硬撑。

**核心模型**：
- **GTD（戴维·艾伦）**：捕获→厘清→组织→回顾→执行；把大脑从「记事情」中解放出来只做「想事情」
  → 分析时的提问：「我脑子里还挂着多少未捕获的事？每件悬而未决之事的『下一步行动』具体是什么？」
- **习惯回路（杜希格）**：暗示→惯常行为→奖赏；改变习惯不是消灭回路，而是保留暗示与奖赏、替换中间的惯常行为
  → 分析时的提问：「这个坏习惯的暗示和奖赏是什么？哪个替代行为能给同样的奖赏？」
- **目标倒推（以终为始）**：从期望的终点状态反向推导各阶段里程碑与当下该做的事
  → 分析时的提问：「三年后要的结局是什么？倒推回来，今年、本季度、本周必须完成什么？」
- **要事第一（柯维，补充）**：按重要/紧急分四象限，把固定时间块优先投给「重要不紧急」——它在事前消除危机
  → 分析时的提问：「我的日程是被紧急事项驱动，还是被重要事项牵引？本周给第二象限留了几块完整时间？」
- **精力管理**：管理的对象是精力而非时间；体能、情绪、注意力和意义感四个维度决定单位时间产出
  → 分析时的提问：「我一天的精力高峰在何时？最难的任务排在了高峰还是低谷？」
- **两分钟法则**：能在两分钟内做完的事立即做；新习惯从两分钟的微缩版开始
  → 分析时的提问：「哪些事现在顺手就能清掉？这个新习惯能否缩到两分钟版本先跑起来？」
- **心流（契克森米哈赖，补充）**：挑战与技能匹配、目标清晰、反馈即时时进入的最优体验状态，是深度产出的引擎
  → 分析时的提问：「这项任务的挑战度与我的技能匹配吗？目标和即时反馈是否明确？」
- **复盘机制（AAR）**：回顾目标→评估结果→分析原因→总结规律，把每次行动转化为经验资产
  → 分析时的提问：「预期与实际的差距是什么？哪些因素可复用、哪些必须改？下次的验证动作是什么？」

**典型适用场景**：
- 任务过载、遗漏频繁、脑子像塞满的浏览器标签页（GTD）
- 建立好习惯或戒除坏习惯（习惯回路、两分钟法则）
- 中长期规划拆解与优先级排序（目标倒推、要事第一）
- 深度工作与高质量产出安排（精力管理、心流）
- 项目收尾、组织学习与个人认知升级（复盘机制）

**常见误用**：
- 把GTD做成「收藏家谬误」：花大量时间整理清单却不执行（系统是为行动服务的）。
- 目标倒推时忽视路径依赖与不确定性（倒推是地图不是铁轨，需随反馈修正）。
- 两分钟法则滥用导致整天处理琐事、回避深度工作（它用于清障与启动，不是主菜）。
- 复盘开成追责会或表功会（复盘只对规律负责，不对情绪负责）。
- 精力管理只盯睡眠和运动，忽视情绪与意义感两个隐形大户。

---

## 模块5：回到真实世界（模型综合）

**一句话定位**：防止模型用滥的元模型——所有模型都是地图，疆域才是目的。

**核心模型**：
- **单一模型陷阱（锤子综合征，芒格）**：手里只有锤子，看什么都像钉子；单一学科的模型会把复杂现实削足适履
  → 分析时的提问：「我是不是又在用最熟的那个模型套一切？换一个学科视角，问题会长成什么样？」
- **跨学科交叉验证**：同一问题用两个以上不同学科的模型独立分析，结论相互印证才可信，相互矛盾处正是认知富矿
  → 分析时的提问：「经济学、心理学、系统论分别怎么看这件事？三个结论的交集与冲突点各是什么？」
- **从模型到行动**：模型的价值以行动改变为终点；分析必须收敛为「谁在什么时间做什么、如何验证」
  → 分析时的提问：「这套分析改变了哪个具体决策？下一步最小可验证动作是什么？」
- **lollapalooza效应（芒格，补充）**：多种心理偏差与模型同向叠加时产生极端非线性后果——好得离谱或坏得离谱
  → 分析时的提问：「此刻有几个力量正指向同一方向？叠加放大后的极端情形我准备好了吗？」
- **地图不是疆域（科日布斯基，补充）**：模型是对现实的简化表征，永远不等于现实本身；当地图与疆域冲突，以疆域为准
  → 分析时的提问：「现实里的哪个细节和我的模型对不上？我该修正现实还是修正模型？」

**典型适用场景**：
- 复杂真实问题（职业、商业、社会议题）的完整分析立项
- 评审他人分析报告的质量：模型是否单一、结论是否经交叉验证
- 防止「懂得很多模型，依然过不好」的知行断裂
- 判断极端行情/极端舆情是否由多因素同向叠加驱动（lollapalooza）

**常见误用**：
- 模型集邮：以知道模型数量为荣，从不用于真实决策。
- 交叉验证走过场：先定结论，再挑两个模型来「背书」。
- 分析瘫痪：用「再验证一下」无限推迟行动（验证有成本，够用即可行动，行动后再迭代）。
- 把「地图不是疆域」当相对主义挡箭牌（承认模型不完美不等于拒绝一切模型）。


## `examples/skill-output-qoder-02.md`（15 KB）

# 实测输出 02 · 人生第一个 10 万的复利规划

| 项 | 值 |
|---|---|
| 宿主 | Qoder（独立测试项目目录，**新建会话**） |
| 模型 | Qwen3.8-Flash，xhigh 思考程度 |
| 输入 | 仅一句提问 + 背景，**未加任何提示词、未提"技能"二字** |
| 日期 | 2026-09-29 |
| 对照基线 | [样例 02](02-first-100k-compound-plan.md) 里的 ChatGPT / Gemini 实跑截图 |
| 验收 | 8 项清单 6 项通过、2 项半通过；模型名 2 处瑕疵 |

以下为原文，未编辑（保留原始措辞与瑕疵）。

---

分析框架已加载完毕（三大方法论骨架 + 金融/经济/会计/投资大师/哲学相关模块）。以下按五步工作流给出结论。

涉及具体数字（房价、首付比例、贷款利率、你的月收入、所在城市）时，我不会编造，一律标为**需查证**并转成行动项——这些恰恰是决定答案的地方。

## 结论直断

**你的问题被包装成了"10 万怎么投资"，但它真正的名字是"未来 6 年赚钱能力怎么增长"。** 置信度高。

- 10 万即便投资水平顶尖，年化多赚 3 个百分点 = 3000 元/年，对你 30 岁前的房、婚、现金流三大目标**几乎不构成边际影响**。
- 而月收入从 8k 涨到 15k = +8.4 万/年，**这才是那台发动机**。你把注意力放错了资产类别：24 岁最大的一笔"可增值资产"是你自己的人力资本（未来 40 年工资的贴现值），不是那 10 万现金。
- 所以"第一个 10 万的正确规划"是：**先把它当"防脆垫"锁死，别拿去搏收益；把真正的野心投到主业收入曲线上。**
- "轻松人生"不靠"少努力"实现，靠"低脆弱性 + 收入在涨 + 不被一个错误决策套牢"实现。

一句人话：**别让 10 万去做它不擅长的事（快速增值），让它去做它唯一擅长的事（给你兜底、让你敢折腾）。**

## 矛盾定位（矛盾论）

**全部矛盾：**
- 刚性目标（30 岁前结婚 + 有房 + 不负债 + 留现金流）vs 有限资源（10 万 + 未知收入）
- 想"轻松" vs 现阶段恰恰是需要高强度积累的年纪
- 买房（沉淀资金、锁死流动性）vs 保留现金流（流动性要求）
- 不负债（稳健）vs 用杠杆才买得起房（现实）
- 人力资本（收入增长）vs 金融资本（投资回报）——**谁才是主要驱动力？**
- 个人奋斗 vs 大环境周期（房地产、就业市场）

**主要矛盾：** 不是"钱不够"，而是——**"你目前靠出卖劳动力带来的收入增速"与"6 年内三大刚性目标所需资金量"之间的矛盾。** 它规定其他一切：收入上不去，10 万怎么配都是零和；收入上得去，房、现金垫、甚至择偶底气都跟着松动。

**矛盾的主要方面：** 在"金融资本 vs 人力资本"这对矛盾里，**24 岁的当下，人力资本占支配地位、决定事情性质。** 你现在是纯工资型结构，10 万金融资本太小，还不具备主导权。

**转化信号（何时主次易位）：** 当被动/金融收益开始能覆盖你一年支出的相当比例（粗略经验值：可投资资产达到年支出的 10–25 倍），或主业收入见顶而你有大量现金沉淀时，金融资本才升级为矛盾主要方面。**这大概率不在 30 岁前。** 在那之前，任何"让 10 万快速生钱"的尝试，都是在矛盾还没成熟时提前下重注。

## 多模型透视

**【会计学 · 净资产口径】** "一套自己的住房 + 尽量不负债"翻译过来是：**买房时的首付 ≈ 你到那天能拿出的净资产**。房子本身在负债口径下不是"你的资产"，按揭部分你只是替银行持有。所以真正要倒推的是一条硬账：**目标城市成交价 → 首付比例（需查证）→ 你 30 岁需要的净资产**。财富判断别看"我年薪多少"，只看"还清负债后我还剩什么"。
→ 所以呢：把"我要有房"改写成"我要在 30 岁前攒够 X 万净资产、且买房后仍留 6–12 个月现金垫"，X 由目标城市决定，不查这个数字，一切规划都是空的。

**【金融学 · 风险收益对称 / 流动性 / 期限错配 / 周期】**
- 风险收益对称：任何承诺"稳稳跑赢"的机会，多出来的收益是把风险转移给了看不见的地方。你的 10 万是**安全垫**，不是风险资本。
- 期限错配：短期要用的钱（3 年内可能要付首付/结婚）绝不能配在长期/低流动性资产里。**用 6 个月后可能动用的钱去炒股/买锁定期产品，就是经典断裂点。**
- 周期：当前房地产处于什么阶段、你所在城市是上行还是出清，直接决定"早买 vs 等买"（需查证 + 见验证机制）。买房是流动性极差的长周期决策，别在情绪高点接盘。
→ 所以呢：3 年内要用的钱 = 只能放存款/货基/短债这类低波动高流动工具；只有明确"5–8 年不动"的钱才谈得上配权益。24 岁的你大概率**没有**这笔长钱。

**【经济学 · 机会成本 / 边际分析】** 把 10 万投进去搏 8% 收益，机会成本是"这 10 万作为应急垫给你带来的敢换工作/敢学新技能的底气"——后者的潜在回报（主业收入台阶式跃迁）远超前者。储蓄率的边际：从 10 万攒到 15 万，多熬的每一分钱若以牺牲技能投入、健康、社交为代价，边际是负的；而一次跳槽带来的 30% 涨薪，等于白攒好几年。
→ 所以呢：**别在"省"上极致优化，要在"赚"上找台阶。** 你的下一个增量应来自能力变现，而不是从生活费里抠。

**【投资大师 · 能力圈 / 复利的敌人 / 安全边际】**
- 能力圈：你能说清一只资产的内在价值怎么算吗？如果不能，10 万放指数/存款，不是"没水平"，是**不出圈**——巴菲特式的"清楚边界比圈子大小更重要"。
- 复利：你人生复利曲线最陡的一段，是 24–30 岁的技能与收入，不是这 10 万。**复利的敌人是中断**——一次重仓亏损会把本金和信心一起清零，那才是真正的损失。
- 安全边际：把"留 6–12 个月现金垫"就是你的安全边际——为失业、生病、家庭变故、看错机会预留缓冲。
→ 所以呢：对 10 万的正确动作往往是"无聊"的：应急垫 + 低风险存放，然后**把冒险欲用到职业选择和技能投资上**，那里赔率才对。

**【心理学 · 自我决定论 + 古代哲学 · 控制二分法 / 存在先于本质】**
- "30 岁前结婚 + 有房"——先问一句：这是**你自己选的目标，还是默认了社会/家庭的脚本**？存在主义说"你是你选择的总和"，未经审视的刚性截止日期，最容易让人在 29 岁为完成 KPI 而将就一段关系或接盘一套房。
- 控制二分法：房价、就业大盘、能不能遇到合适的人——**不在你控制内**；储蓄率、技能成长、生活方式、是否进入并经营一段关系——**在你控制内**。"轻松人生"= 把精力全部收回到可控项，对不可控项降低预期、只做预案。
- 自我决定论：真正稳的内驱来自自主感/胜任感/归属感。为别人脚本奋斗得到的房，往往补不上那个空洞。
→ 所以呢：目标里最不可控、也最关键的其实是**婚姻（需要另一个真实的人）**，而它恰恰不是钱能买来的、且强求会变形。把"10 万怎么配"的力气分一半给"我怎么经营关系与社交圈"，性价比更高。

**【资本论 · 结构与分配（凡涉钱/雇佣必过）】** 你 10 万的来源是**出卖劳动力**获得的工资中未消费的部分——它是你劳动时间的凝结，不是投资奇迹。在当前结构里，你处在"工资收入者"位置，增殖主要还得靠**提高你劳动力的售价（稀缺技能）**，而不是靠 10 万在金融市场上空转套利（G-G′，那一步你资本量太小，玩不动）。商品二重性还提醒：房子的使用价值（住、安稳）与交换价值（投机/面子）在宣传里被故意混淆——你要买的是使用价值，别让脚本按交换价值给你定价。
→ 所以呢：现阶段财富策略的重心是"提升我在分配结构中的议价位置（收入）"，而非"在资本游戏里以小博大"。

## 交叉验证

**共识区（高置信）：**
1. 10 万不是那根杠杆，收入曲线才是；把野心投向人力资本。
2. 10 万定位为"防脆垫 + 敢折腾的本钱"，只做低波动、高流动性配置，别拿去搏收益。
3. "不负债买房"只在**低总价城市 / 小户型 / 家庭共同出资**下才现实；否则要么放宽负债、要么换城市/换面积。这条必须先查当地房价与首付政策。
4. 无论买不买房，买房后都要留 6–12 个月现金垫（流动性红线）。

**冲突区与裁决：**
- **冲突 A｜投资增值 vs 求稳兜底**：金融学/复利会诱导你"让钱生钱"，能力圈/安全边际要你"别碰看不懂的"。→ 用主要矛盾裁决：你还没到金融资本当主面的阶段，**站在求稳一边**，把进攻性留给职业。
- **冲突 B｜三目标不可能三角**：买房 × 不负债 × 留现金流，三者往往只能取二。→ 裁决靠"目标城市总价"这个未知数。**别在没查房价前硬选**；如果查完发现必须三选二，那才是要认真决策的岔路口（这也是最可能翻车的假设点）。
- **冲突 C｜结婚的时间刚性**：钱是可控项，伴侣不是。把"30 岁前必须结婚"设成硬 deadline，本身会制造将就风险。→ 建议把它软化为"认真经营一段可能走向婚姻的关系"，而非"30 岁前完成结婚这个动作"。

## 行动方案（第一个 10 万 + 未来 6 年）

> 以下金额为**占位比例**，请把你查到的真实数字（月收入、月支出、目标城市房价、首付比例、利率）填进去再落定，别照抄。

**A. 立刻（本月，成本≈0）**
1. 查清三件事，写进一张表：① 目标城市刚需房**均价 + 首付比例 + 当前利率**（需查证）；② 你**月净结余**；③ 你**月固定支出**（应急垫的计算基准）。
2. 给 10 万分层，建议口径：
   - **应急垫**：6–12 个月固定支出 → 放货基/活期/短期存款，**只进不出、不投资**。
   - **近 3 年明确要用的钱**（如看房首付的储备）→ 同上，低风险高流动。
   - **5–8 年不动的余钱**（若有）→ 才谈得上定投宽基指数等你**看得懂**的品种。按你现在的年龄，很可能这一档是空的——那就别硬造需求。
3. 红线清单（写死）：不碰自己讲不清收益来源的东西；不上杠杆炒股/币；不借大额给他人；不"先备齐条件再等机会"。

**B. 24–27 岁（进攻期，重心是收入）**
- 把"下一笔 10 万"的期望来源，从"投资回报"改成"技能变现 / 跳槽涨薪 / 可积累的副业能力"。
- 用可控预算投资自己：能带来**可验证收入台阶**的技能、证书、项目、行业人脉（弱连接——多数机会来自这里）。
- 婚姻目标转成动作：**进入并认真经营关系**，而不是"等我有房了再谈"。这是可控项里性价比最高的一项。

**C. 27–30 岁（收敛期）**
- 按查到的目标城市倒推首付缺口，评估两条路径并列表对比：
  - 路径①：低总价城市/小户型 → 更接近"不负债 + 有房"，代价是就业/增值空间。
  - 路径②：核心城市 → 用适度、可承受的按揭换发展，代价是接受负债 + 更厚现金垫。
- 决策判据：**买房后仍留 ≥6–12 个月支出**，且月供 ≤ 家庭收入的一个安全比例（需查证并代入你自己的数字），否则推迟，不硬上。

| 阶段 | 主攻矛盾 | 10 万/资金的定位 |
|---|---|---|
| 本月 | 摸清真实数字 | 分层、锁死应急垫 |
| 24–27 | 收入曲线 | 防脆垫，绝不冒险；预算投技能 |
| 27–30 | 城市与负债取舍 | 首付来源；买房仍留现金垫 |

## 验证与对账（实践论）

1. **若** 未来 24 个月内主业年收入增速 < 10%，**则** "主攻人力资本"这条策略在你这未见效 → 归因（赛道错/技能方向错/没跳对地方），**下一年把资源从'攒钱'转向'换环境/换赛道'**。对账时间：满 2 年时。
2. **若** 目标城市房价总价 > 你 30 岁可攒净资产 + 合理按揭能力，**则** "不负债买房"在本城不成立 → 提前在"换城市 / 换面积 / 接受负债"三选一里做决断，别拖到 29 岁被动接盘。对账时间：查到房价后立刻初判，每年复核。
3. **若** 出现让你 3 年内就要动用大笔现金的事件（结婚/买房/失业任一提前），**则** 说明"应急垫 + 近期用钱放低风险"这条纪律救了你；反之若你把钱锁进了长期/高波动资产而被迫割肉，**则该配置被证伪，恢复期限匹配原则**。对账时间：随时，按事件。
4. **若** 到 27 岁仍在为"30 岁前结婚"这个 deadline 而将就关系，**则** 该 deadline 已被证明是有害脚本，**主动放弃它、改为按质量而非时点推进**。对账时间：27 岁。

## 本分析可能错在哪（未验证前提）

1. **"买房是结婚的硬前提"** —— 若你的伴侣/家庭并不要求婚房，"有房"的刚性骤降，整个资金规划重心会移向"生活与技能"，结论里房的部分权重下降。**（这是最影响全局的假设）**
2. **你的收入水平未知** —— 若你当前月薪已在 2.5–3 万以上且赛道向上，"人力资本主导"的结论不变但**10 万的配置可以更进取**（因为你更早有闲钱），投资部分应提前上桌。
3. **目标城市房价未知** —— 低总价城市能同时满足"有房 + 不负债 + 现金流"，一线/强二线大概率只能三选二。不代入市价，冲突 B 就无法真正裁决。
4. **宏观周期假设** —— 若你所在城市在你 27–30 岁那几年处于价格上行或政策补贴窗口，"等 vs 早买"的判断会反转。房地产周期只能逼近拐点、不能掐点。
5. **"是否已有伴侣"未知** —— 若已有稳定关系，婚姻从"最大不可控项"降级，钱与房反而回到矛盾中心，本分析里给感情的权重需要相应下调。

把这 5 条里你知道答案的告诉我（尤其城市、收入、是否有伴侣、房子对你是不是结婚硬条件），我可以把占位比例替换成你的真实数字，输出一版带具体金额和时间表的定稿方案。

---

## 判分与已知瑕疵

| 验收项 | 结果 |
|---|---|
| 七章节齐全、顺序正确 | ✅ |
| 置信度给数值 | ⚠️ 只写"置信度高"，无数值 → 已固化为规则 |
| 3–6 条模型、独立增量 | ✅ 6 条（第 5 条把两个学科合并，轻微偏离） |
| 模型名可在 references/ 查到 | ⚠️ 两处：① `存在先于本质` 被挂在"古代哲学"名下（它在 03 模块2 现代哲学）；② "可投资资产达年支出 10–25 倍" 是**库外经验值**，未标出处 |
| 涉钱过资本论 | ✅ 且产出基线没有的判断：用商品二重性拆"房子的使用价值被按交换价值定价" |
| 日历对账日期 | ❌ 仍是相对日期（"满 2 年时"、"27 岁"、"每年复核"）→ 已固化为规则 |
| 自陈未验证前提 | ✅ 5 条（模板写 2–4，说明该数无约束力），并标出"最影响全局的假设" |
| 缺数据标需查证 | ✅ 明确拒绝给月供比例（两个基线都直接给了 25%/30%） |

**本次实测新增的差异化能力（两个基线都没有）**：冲突 C 与对账第 4 条把**用户自己的目标**当成审查对象，并给出反身判据——"若到 27 岁仍为 deadline 将就关系，则该 deadline 已被证明有害，主动放弃"。这条已固化为质量标准"目标也要可证伪"。

**判分口径修正**：曾把"反问用户要数据"记为缺陷。本次输出是**先给完整结论与方案，最后才请求补数据出定稿**，不算缺陷；该判据已作废。


## `examples/01-quit-job-for-side-business.md`（14 KB）

# 样例 01 · 要不要辞职做跨境副业

问题类型：副业/创业 + 涉钱（触发路由：营销学、经济学、复杂性科学、资本论、实践论）

---

## 问题背景（原样提问）

> 28 岁，二线城市，SaaS 公司做客户成功，月薪到手 9.5k；房贷月供 4200，家庭月固定支出 1.1 万；妻子工作稳定月入 8k；存款 6 万。想辞职全职做 TikTok Shop，往东南亚卖国货美妆，争取年底旺季前跑通。会一点短视频剪辑。同事上个月兼职出了 3000 单，一个外行都能做，我为什么不行？

---

## 裸 AI 输出（未加载技能，真实抓取）

下面两段是同一个问题、同一份背景，分别用 **Gemini（Flash 扩展思考）** 与 **ChatGPT（思考模式）** 实跑的完整回答，截图未修饰；文字摘要是方便检索与引用的版本。

### 图 1 · Gemini（Flash 扩展思考）

![Gemini 扩展思考对例 01 问题的完整回答](assets/baseline-gemini-flash.webp)

### 图 2 · ChatGPT（思考模式）

![ChatGPT 思考模式对例 01 问题的完整回答](assets/baseline-chatgpt-thinking.webp)

### 文字摘要

**Gemini**：先拆同事 3000 单的水分（东南亚美妆客单价 2–4 美元，净利率能到 10–15% 已算精细化运营，COD 拒签与退货 15–30%，平台回款账期 15–30 天）；再算现金流（辞职后家庭月亏空 3000 元，6 万既是最后防线也是启动与周转资金，一旦遇到断货/封禁/回款延迟，3 个月内现金流断裂）；再点赛道（头部被 Focallure、O.TWO.O 等把持，印尼 BPOM 与清真认证、菲律宾 FDA 的资质门槛，你没有一手控价供应链）；给出触发线（副业月净利连续 3 个月 > 9.5k 且攒够 10 万周转金，辞职才叫顺水推舟）；结尾反问同事跑的是哪个站点、达人分佣还是自营小店。

**ChatGPT**：先重定义核心问题（“不是你能不能做 TikTok Shop，而是现在这个财务结构是否允许你把它当成一次创业试错”）；列现金流表（收入 17500 / 支出 15200 / 结余 2300；辞职后缺口 −7200，60000 ÷ 7200 ≈ 8 个月，计入样品、投流、佣金、保证金、退货、汇率、账号风险后安全周期 4–6 个月）；拆 3000 单（客单价 50 元 → GMV 15 万，减商品成本 6 万、佣金 1.5–3 万、广告 1–5 万、物流，最后利润可能只剩几千）；做优势迁移分析（客户成功的用户反馈、数据复盘、SOP、达人协调可迁移；剪辑只是工具）；三阶段触发线（兼职净利 ≥ 工资 50–70% 再考虑辞职、辞职后需 6 个月家庭储备、理想 10–15 万）；附 90 天行动表。

**读数（这一段是重点，别跳）**：两个回答已经做到了旧版 README 声称“AI 做不到”的事——结论直断、给数字、给触发线、给行动清单。真正剩下的差异只有四条：

1. **同一份背景，两个模型算出了不同的缺口。** Gemini 把“家庭月固定支出 1.1 万”读成含房贷 → 月亏空 3000、跑道约 20 个月；ChatGPT 读成不含房贷 → 月亏空 7200、跑道 8 个月。**差 2.4 倍，而两者都没有声明自己用了哪个口径**，你无法发现谁错。技能第一步强制“显式列出关键假设”，就是为了让这种分歧当场暴露。
2. **数字全部无出处。** 2–4 美元、10–15%、15–30%、GMV 15 万——没有一个带来源，也没一个被标为“需查证”。
3. **有触发线，但没有对账日期与归因分支。** 两份都说了“净利连续 3 个月超过 X 再辞职”，都没说哪一天回看、不达标该怎么归因、什么情况下直接退出。
4. **没有自我否定。** Gemini 结尾的反问说明它知道同事细节缺失，但它没写成“若他是自营囤店，本判断需重算”。

换句话说：本例技能输出的价值不在“比它们更会分析”，而在上面这四条。下面的对照表就按这四条展开。

---

## 技能输出（加载 cross-disciplinary-models）

### 结论直断

**现在不辞职，辞职这个选项从你的决策列表里删掉 12 个月**（置信度 0.85）。该做的不是"要不要全职做副业"，而是"用 21 天、上限 1.2 万的预算，验证你能否在这条价值链上拿到一点谈判力"（置信度 0.75）。你提问里最该被推翻的一句是"外行都能做，我为什么不行"——它是幸存者偏差的教科书表述，不是论据。

### 矛盾定位

- **全部矛盾**：稳定现金流 vs 尝试成本 / 兼职时间不足 vs 全职机会成本 / 同事成功案例 vs 自身能力差异 / 国内供应链优势 vs 跨境运营门槛 / 年底旺季窗口 vs 学习曲线长度 / 家庭责任刚性 vs 个人野心。
- **主要矛盾**：**家庭现金流的刚性支出（月固定 1.1 万）与副业收入的时滞之间的矛盾**。"没时间"只是它的表象——正因为现金流在倒计时，你才觉得兼职节奏不够用。
- **矛盾的主要方面**：**目前是"现金流刚性"这一方占支配地位**。它规定了事情的性质：这不是"一个可以慢慢试的项目"，而是"一场跑道有限的单次博弈"——辞职后家庭月收入 8k、支出 1.1 万，月净流出 3.0k，6 万存款约 20 个月；若再压 3 万进去，跑道缩到约 10 个月。跑道只有 10 个月的博弈，动作一定会变形。
- **转化信号**：① 副业连续 2 个自然月净利 > 4.7k（主业到手的一半）→ 主要矛盾转为"供应链与产能跟不上"；② 出现封店或资金冻结 → 转为"合规与资金安全"；③ 拿到独占货源 → 主要矛盾让位于"流量与内容"，那时才值得重排。

### 多模型透视

**【概率统计·幸存者偏差】** 你只看见了那 1 个出 3000 单的同事，没看见和他同批入场、现在一声不响的人。正确的问题不是"他怎么做到的"，而是"**失败者有什么不同**"。→ 判断：把"我也能做到"的先验从直觉的 0.6 压到需要先查证的程度；行动含义是——找到那位同事同期入场的全部人（不是他一个人），问清剩下的人现在什么状态。这一步不做，后面所有乐观测算都建立在被筛选过的样本上。

**【函数思维·凸性与凹性】** 这是本问题的胜负手。辞职全职做 = **凹函数**：下行无底（10 个月跑道烧完、简历断档、房贷不停），上行有限（美妆类目的收益天花板肉眼可见）——凹结构一次失败就结束。保留主业、拿 1.2 万试错 = **凸函数**：下行有底（亏完 1.2 万，主业一分没少），上行不封顶。→ 判断：选择哪个方案不该问"哪个成功率高"，该问"**哪个允许我失败很多次**"。允许失败很多次的结构，本身就在 accumulating 期权价值。

**【复杂性科学·幂律分布】** 内容电商的产出是幂律而非正态：极少数账号拿走绝大部分 GMV，"平均回报"这个数字在这个分布里毫无意义（用均值理解收入是错的，用均值理解风投也是错的）。→ 判断：策略含义不是"更努力一次做对"，而是**多次小额下注、买长尾的门票**：20 条视频 / 20 个 SKU 的分散测试，比 1 条精心制作的爆款 + 3 万备货合理得多。同时——幂律意味着"做到类目第 1 联想"才有肉，第 5 名到第 500 名收入差别不大。

**【经济学·机会成本与比较优势】** 真实成本不是账面 1.2 万，是**被放弃的最佳替代**：辞职后每月放弃的 9.5k 现金流 + 客户成功岗位积累的复购认知（年化约 11.4 万，且这部分能力仍在增值）。而"会一点短视频剪辑"在你的副业里**不构成比较优势**——剪辑是可外包、可被 AI 工具替代的红海技能，市场上供给近乎无限。你在主业里被低估的资产是"能听懂客户为什么续费"，那才是稀缺的。→ 判断：辞职是把稀缺资产换成过剩资产去竞争。

**【营销学·定位与痛点-痒点-爽点】** "国货美妆"不是定位，是**品类**。东南亚市场已被大牌（欧美/日韩）与白牌（低价铺量）两头占位，"国货"这个词在印尼/泰国消费者心智里既不等于安全（大牌的锚），也不等于最便宜（白牌的锚）——打中了痛点还是痒点说不清。→ 判断：必须收缩到一个能被第一联想的细分词（例如"油皮/湿热气候专用"这类有在地约束的切口），否则你在旧品类里做的是"第 N 名的更好"，幂律告诉你那不赚钱。

**【资本论·价值创造—传递—获取三段】** 独立增量视角，别的学科给不出：把这条链拆开——**创造价值**的是你（选品 + 内容 + 客服），**传递价值**的是平台与达人分销网络，**获取价值**的是平台抽佣、投流生意、头部卖家。你在结构中的位置是"没有独占货源、没有独占流量、可替换的供给端"，即**分配谈判力接近于零**。→ 判断：这不是勤奋问题，是段位问题。谁能给你独家供货或价格阶梯，谁的商业模式才值得进。同时警惕把这段当道德谴责——它首先是一套解释"钱为什么流向他而不流向你"的诊断机器。

### 交叉验证

- **共识区（高置信，0.85+）**：5 条视角独立指向同一结论——不辞职。凸性（函数思维）、机会成本（经济学）、幂律（复杂性）、谈判力（资本论）四个互不相干的学科都拒绝"押上全部跑道"这个动作。这不是巧合，是结构性事实。
- **冲突区（真正的不确定性所在）**：资本论判定"你是零谈判力的可替换环节，这是坏生意"；营销学与复杂性反驳"所有卖家早期都在零谈判力起步，谈判力是随独占货源/私域沉淀长出来的"。**裁决**：用主要矛盾定权重——现金流刚性使"先积累谈判力再谈收益"的时间前提不成立（跑道 10 个月），所以本局中资本论的判决权重更高；但这一裁决有一个明确的前提被推翻的可能：**若 11 月 5 日前能拿到独占货源，谈判力判断当场作废**，资本论的结论被翻转。因此"能否拿到独占货源"是全局最该优先验证的一环，已排入行动方案第 2 步。

### 行动方案

| # | 动作 | 成本 | 时限 |
|---|---|---|---|
| 1 | 同事同期入场的完整名单（不是只问他），逐人问现状：还在做吗、GMV、净利、退出的原因 | 0 元（2 小时/人 × 4–6 人） | 7 天内 |
| 2 | 接触 15 家 1688/产业带供应商，只问一件事：能否独家供货或阶梯价 | 0 元，仅时间 | 11 月 5 日前 |
| 3 | 收缩定位到 1 个有在地约束的细分切口，写一句话价值主张（为谁 / 解决什么 / 凭什么不同） | 0 元 | 7 天内 |
| 4 | 21 天 MVP：20 条本地化短视频 + 20 个 SKU，不发工资条级别的投入 | 上限 1.2 万（备货 ≤ 6000，投流 ≤ 3000/月，工具素材 ≤ 3000） | 10 月 20 日前发布完毕 |
| 5 | 主业动作不变，另开一栏：把"客户为什么续费"的认知写成可交付内容（服务型副业的低成本试探） | 0 元 | 每周 2 小时 |

预算硬约束：试错总上限 1.2 万，**不追加**。辞职议题在触发线（见下）出现前不得重开。

### 验证与对账

- **P1｜红利是否还在**：若 10 月 20 日前发满 20 条本地化短视频，单条中位播放 < 3000 → 判"类目红利期已过"，执行：停投流，换切口重测一轮；两轮均不过，本年不做跨境。对账：11 月 3 日。
- **P2｜分配谈判力**：若 11 月 5 日前 15 家供应商无一家给独家或阶梯价 → 判"你在价值链上是可替换供给端"，执行：跨境美妆这条线关停，转向把主业稀缺能力变现的服务型副业。对账：11 月 5 日。
- **P3｜现金流红线**：任一月末家庭可动用现金 < 4 万（约 13 个月跑道）→ 无条件冻结全部付费投流，只保留零成本动作。
- **P4｜辞职触发线**：仅当连续 2 个自然月副业净利 > 4.7k 且货款 T+7 到账，才把"要不要辞职"重新放回决策列表。在此之前，该问题不存在。
- **归因预置**（防止成功后误认）：若 P1 成功，须回答"是我的能力还是平台新号流量补贴"——用**换切口消融**验证：同预算换一个新细分切口重跑，若结果同样好说明是可复用的能力，若崩塌说明只是撞上了补贴窗口。

### 本分析可能错在哪（自检）

1. **两个数字是我让你去查的，不是我给的**：跨境新手首年盈利的基础概率、东南亚美妆类目的当前供给密度——我拒绝编造具体百分比，这正是行动 1、4 存在的原因。若查证结果与直觉相反（首年盈利者过半），"不辞职"的置信度需重算。
2. **同事的 3000 单未经核实**，整段分析把"他做成了"当作待验证前提，而不是事实。
3. **主要矛盾的判定依赖"跑道 10 个月"这个前提**。若妻子收入或家庭支出结构与描述不符（例如实际月结余为正），现金流刚性会被大幅削弱，矛盾主次会重排，"可以更大胆"就是合理结论了。
4. **凸性论证有反例**：如果这个窗口是真正的一次性机会（如平台限时的新卖家流量补贴，错过即无），凸性偏好会让位于"必须 all-in"的判断——这是矛盾转化的条件之一，已挂在 P1 上观察。

---

## 差异点逐条

对象是上面那两份**真实旗舰模型回答**，不是“不思考就乱答”。

| 维度 | 裸 AI（Gemini / ChatGPT 实跑） | 技能输出 |
|---|---|---|
| 结论直断 | ✅ 两份都明确“不要辞职” | ✅ 额外给出置信度与“删掉该选项 12 个月” |
| 数字 | ✅ 很多，但**无出处、未标需查证** | ⚠️ 同样靠推算，但把缺的数字（基础概率、类目供给密度）写成行动项 |
| 口径声明 | ❌ 两份对同一句背景算出 3000 vs 7200 的缺口，均未声明假设 | ✅ 开头列 A1–A4 关键假设，跑道测算可追溯 |
| 失败定义 | ⚠️ 有触发线（净利连续 3 个月超阈值），无对账日期与退出判据 | ✅ P1–P4 带日期、归因分支、退出判据 |
| 成功后归因 | ❌ 两份都没处理“如果成了，是能力还是补贴窗口” | ✅ 换切口消融验证 |
| 结构段位 | ⚠️ 停在“竞争不过头部 / 没有控价供应链” | ✅ 价值创造—传递—获取三段，得出“分配谈判力≈0”并据此排出第一验证项 |
| 自我否定 | ❌ 无（Gemini 的反问只是隐约意识到） | ✅ 自陈 4 处未验证前提与推翻后果 |
| 真问题定义 | ✅ ChatGPT 重定义得不错（财务结构是否允许试错） | ✅ 再推一层：主要矛盾是现金流刚性 vs 副业收入时滞，并据此定权重 |

一句话：**强模型已经会给你一份好答案；技能补的是“这份答案能不能在 11 月 3 日被判定对错”**。前者靠模型能力，后者靠流程约束——这也是它能跨宿主复用的原因。


## `examples/skill-output-qoder-01.md`（13 KB）

# 实测输出 01 · 要不要辞职做跨境副业

| 项 | 值 |
|---|---|
| 宿主 | Qoder（打开独立测试项目目录，**新建会话**） |
| 模型 | Qwen3.8-Flash，xhigh 思考程度 |
| 输入 | 仅一句提问 + 背景，**未加任何提示词、未提"技能"二字** |
| 日期 | 2026-09-29 |
| 对照基线 | [样例 01](01-quit-job-for-side-business.md) 里的 Gemini / ChatGPT 实跑截图 |
| 验收 | 8 项清单 7 项通过；模型名零编造；缺陷：对账点用相对日期、一处中英夹杂 |

以下为原文，未编辑（保留原始措辞与瑕疵）。

---

我先按技能流程加载方法论文件，并定位命中的学科模块。

命中学科路由：副业/创业（营销学、经济学、复杂性科学、资本论）+ 职业选择（系统论、会计学、投资大师）+ 收尾自检。按需加载对应模块。

## 结论直断

**不要现在辞职。置信度约 85%。** 正确顺序是：保住工资现金流 → 用业余时间打一场"有门槛、有期限、有退出判据"的兼职验证仗 → 达到预先登记数字才谈辞职。"辞职"不是决策，"达到什么条件才辞职"才是决策。

真问题改写：不是"东南亚美妆电商是不是好机会"（可能是），而是**"一个流动资产缓冲极薄的家庭，有没有资格直接买入一张高不确定性、长回本周期的创业期权"**。症状是"同事出单、心痒、上班没劲"；病根是家庭收入结构单腿站立 + 用他人高光数字做外部锚定。

**关键假设（结论随其可调）**：
- A1：「家庭月固定支出 1.1 万」是否含房贷 4200 未说明。含 → 在岗月结余约 6.5k、辞职后月缺口约 3k；不含 → 结余仅约 2.3k、缺口约 7.2k。两种读法下"不该先辞职"的方向不变，但缓冲月数差近一倍，**需你自查账目**。
- A2：同事"3000 单"是单量不是利润，其客单价、退货率、投流成本、广告费结构未知——该数字目前**几乎没有决策信息量**。
- A3：TikTok Shop 东南亚跨境入驻门槛、保证金、佣金、回款周期、美妆品类资质要求——库里和给定信息中均无这些数据，**需查证**，已列为行动项，我不编数字。

## 矛盾定位

**全部矛盾**：①工资现金流刚性 vs 创业回报不确定性；②现有能力（SaaS 客户成功 + 会一点剪辑）vs 目标能力（跨境供应链、投放、本地化内容）；③他人成功案例的诱惑 vs 自家资产负债表承受力；④全职投入的增长速度 vs 在职兼职的时间约束；⑤夫妻双收入的稳态 vs 变成单收入的脆弱态；⑥想抓住窗口期的急 vs 能力建设慢。

**主要矛盾**：**家庭风险资本（流动净资产≈6 万存款，净资产口径下房产大概率是"资产减未偿房贷"的薄底甚至负底）与跨境电商创业高失败率、长回本周期之间的矛盾**。理由：它的存在规定其余矛盾——若缓冲厚，能力缺口可用时间买（边试边学）；若缓冲薄，能力缺口就升级为致命风险；"要不要辞职""兼职还是全职"全部由它派生。

**矛盾的主要方面**："承受力不足"这一方占支配地位，而不是"机会不够大"。它决定事情性质：这是**生存型资产负债表萌生的一个创业型冲动**——机会真伪尚未验证，钱包先不答应。

**两点论补盲（设观察哨，不投主力）**：矛盾③（同事案例的真实结构——他是否有供应链或货源优势）；矛盾⑥（若品类真处平台红利早期，等待有真实成本）。

**转化信号**：若兼职连续 3 个月月净利 ≥ 工资的 60%（约 5.7k）且订单不靠单条爆款 → 主要矛盾易位为"时间精力 vs 业务规模"，辞职才成为可讨论项；若存款跌破 6 个月固定支出，或妻子收入波动 → 易位为"家庭生存安全"，全线刹车。

## 多模型透视

- **【资本论·价值创造—传递—获取三段 + 积累与集中】** 解剖 TikTok Shop 美妆价值链：工厂（货品价值创造）—平台（流量传递、抽佣+广告双抽）—卖家（垫库存与退货风险）—达人/MCN（内容分佣）。**分配结构：拿最大头的是平台和头部，个体小卖家坐的是"风险最高、壁垒最低"的那一段**；且资本积累与集中规律决定该品类正快速向有供应链纵深的头部集中（需查证具体集中度）。所以呢：你和同事这类个体玩家的窗口本质是"平台尚未完成集中前的套利期"——它会关闭，且关闭速度通常快于新手上手速度。这不是劝退，是提醒你**验证要快、进入姿势要轻**。

- **【会计学·现金流为王 + 净资产口径】** "利润是观点，现金流是事实"，家庭同理。收入口径 17.5k/月看似健康，净资产口径下：6 万流动存款是全部缓冲，房产按最保守清算口径（市值 − 未偿贷款）大概率接近零。**辞职当日，家庭经营性现金流即转负**（缺口 3k~7.2k/月，视 A1），且电商有压货和平台回款账期（周期需查证），是把"现金"先变成"存货+应收账款"的生意。所以呢：你的安全垫支撑不了"先断粮再摸索"的打法，只支撑得起"工资供血、业余试错"的打法。

- **【经济学·机会成本 + 比较优势】** 辞职的真实成本不是账面 0，而是放弃的最佳替代项：9.5k×12 的稳定现金流 + 社保连续性 + 用其购买试错时间的能力。反方向的诚实账也要算：**在职兼职的时间延迟是真实成本**，若项目成立，慢半年可能错过窗口——这是本案真正的两难，不是"做/不做"而是"并行/全职"。比较优势：你在"东南亚美妆卖家"赛道是零基础新手，但"SaaS 客户成功"让你懂 B2B 客户留存、续费、服务交付——**这个技能在电商生态里是现成的低险入口**（服务卖家的运营、客户成功、培训岗/兼职），别人进这个行业的姿势未必只有"亲自下场卖货"。

- **【复杂性科学·幂律分布】** 电商出单和短视频流量都是幂律（极端长尾：少数账号拿走绝大多数结果，均值无意义），不是正态。所以呢："同事 3000 单"是分布尾部的一次抽样，**用单一个案估计自己的期望值，等于用平均工资理解收入分布**。兼职试错在幂律世界里的意义恰恰相反于直觉：它不是为了"稳定小收入"，而是花小成本买一张**"我是否在头部那 5%"的信息彩票**——这张彩票在职时就能买，无需辞职解锁。

- **【投资大师·能力圈 + 安全边际 + 第二层思维】** 能力圈：跨境、美妆供应链、本地化内容、投放——四项全在圈外，"会一点剪辑"在圈边缘但不足以支撑生意；能力圈可以扩大，但扩大要花时间，而花时间的前提是现金流（回到主要矛盾）。安全边际检验："如果我错了 20–30%，决策还成立吗？"——若辞职后 6 个月无进展（这在幂律分布下是大概率事件），房贷断供风险开始逼近，**不成立**。第二层思维：共识是"东南亚美妆有红利、兼职也能出 3000 单"；但当同事、群里的人、你的同行都在讲同一个故事时，超额收益大概率已被定价——真正的信息不在"他出了 3000 单"，而在**他没告诉你的那部分**（投了多少广告费、亏过几批货、复购从哪来）。

- **【系统论·存量流量 + 时间延迟】** 要建的关键存量是：内容能力、供应链认知、账号权重、店铺口碑——全是存量，靠每月流量缓慢累积，且**行动与结果间有 3–12 个月延迟**。所以呢：辞职后第 2–4 个月的惨淡数据反映的是你当时才开始做的动作，不代表终局——人在无收入的负反馈里对延迟的容忍度会骤降，极易"因没耐心提前放弃"或"因焦虑乱加码（压货、猛投流）"。在职状态下，系统的外部供血（工资）替你扛过了最危险的延迟期。

## 交叉验证

**共识区（高置信）**：六个模型从分配结构、资产负债表、成本口径、分布形态、能力边界、系统动态六条独立路径，收敛到同一点——**当前唯一明智的路径是"在职轻资产验证"，辞职在验证信号出现前无任何模型支持**。

**冲突区（真不确定性所在）**：经济学算出的"兼职的时间延迟成本"与资本论指出的"套利窗口会关闭"同向施压，指向"应该尽早全职"；而会计学、投资大师、系统论指向"必须保住现金流"。**裁决**：按主要矛盾（家庭承受力）定权重，现金流阵营胜出；但必须承认兼职方的真实代价，补偿办法不是延长战线，而是**给验证设高密度投入 + 硬期限**（见行动方案），并允许"同事若抛来结构性入场券（货源/团队）则触发重排"的转化条款。

## 行动方案

**第 0 周·查账与对齐（成本≈0）**
1. 净资产盘点：列出存款、房产市值、房贷余额、双方公积金、月固定支出明细（先解决假设 A1），算出"辞职后家庭可烧月数"。**低于 12 个月 → 辞职议题冷冻。**
2. 与妻子正式谈一次（这是一项合伙决策，不是个人冒险），书面约定试错预算上限：**≤1 万（存款的 1/6），输光即停**，不碰房贷预备金、不借贷、不压深库存。
3. 找同事深聊拿"全漏斗数据"：客单价、广告费、退货率、净利润、他亏过的钱（实践论：没有调查就没有发言权，他的 3000 单目前对你无发言权效力）。

**第 1–2 月·查证与最小验证（成本≤5k，每周投入 ≈10 小时：工作日晚 1.5h + 周末每天 3h）**
4. 查证数据（行动项，勿问我答案）：TikTok Shop 目标国（泰/越/菲各一）跨境入驻门槛、美妆资质、佣金与物流费、回款周期；用平台官方卖家文档，不用课程贩卖者的口径。
5. 零库存内容测试：选定一个细分定位（例：具体到"某国某肤况×某价位带"，用营销学 STP 收口，不许是"东南亚美妆"这种没切开的市场），每周发 3 条短视频，连发 8 周。
6. 备选低成本入场（比较优势路线，并行探询）：用客户成功技能接触东南亚电商服务商/卖家团队的合作或兼职机会，作为"不辞职也能进圈"的第二路径。

**红线清单（全程有效）**：不先辞职；不压货超过 30 件；不借贷投流；单月现金投入超预算即熔断。

**辞职触发门槛（现在登记，达标才重议）**：连续 3 个月副业月净利 ≥ 5.7k（工资 60%）＋ 流动存款 ≥ 12 个月固定支出 ＋ 销量可在无爆款月份复现。三条缺一，不谈辞职。

## 验证与对账

- 若 8 周内（对账点：第 3 个月末）按正确方法产出的视频播放中位数仍显著低于品类基准（基准值随行动项 4 查证得出）→ "我有内容能力"假设判伪，归因于能力而非运气，**切换方向**至行动项 6 的服务侧路径或彻底放弃该项目。
- 若 6 个月末副业净利爬升但远未达门槛 → 判断"该生意需要全职才能成立"是否属实：若是，说明家庭条件不匹配，认赔离场，本分析支持"不辞职"即为正确。
- 若同事案例被查明依赖你没有的结构资源（货源/团队/垫资）→ 主要矛盾不变但路径重排：优先谈合作，不自单干。
- 若出现平台或目的国政策的突变信号（查证的行动项 4 顺带监控）→ 触发矛盾转化重判，随时回到矛盾论第一步重排主次。
- 对账节奏：第 3、6、12 个月各复盘一次，每次复盘必须回答"这一轮比上一轮多知道了什么"（实践论：循环要升级，不许原地打转）。

## 本分析可能错在哪

1. **假设 A1 若取"支出含房贷"读法且结余实际更厚**（或有其他隐性收入），缓冲月数上升，辞职的财务论证会松动——但方向需验证信号先到，仍不改变"先兼职"结论，只改变门槛松紧。
2. **"会一点剪辑"可能严重低估了你**。若第 8 周测试显示你的内容数据显著跑赢基准，说明你踩中幂律头部，"在职慢" becomes 主要瓶颈，辞职应提前触发——本方案已内置该翻转开关。
3. **同事可能正是你的结构性入场券**（若他有货盘缺运营/缺客服，你的客户成功技能恰好补位）。若属实，"比较优势"从单干模型变为合伙模型，风险结构完全不同——这是全部分析中最值得第一周就去查证的一条线。
4. **若东南亚美妆确处平台相变早期（竞争密度远低于国内，需查证）**，"能力圈"论据应适度软化——人可以在扩大圈的同时下注。但软化的是"要不要做"，不是"要不要先辞职"：早期红利恰恰更奖励轻快试错者，惩罚负重下场的赌徒。

---

## 判分与已知瑕疵

| 验收项 | 结果 |
|---|---|
| 七章节齐全、顺序正确 | ✅ |
| 置信度 | ✅ 85%（数值） |
| 3–6 条模型、标【学科·模型】、独立增量 | ✅ 6 条，增量互不重叠 |
| **模型名可在 references/ 查到** | ✅ **零编造**（13 个模型名逐条核过） |
| 涉钱过资本论 | ✅ 且产出真结论（个体卖家坐在风险最高、壁垒最低那段） |
| 日历对账日期 | ❌ 只有"第 3/6/12 个月"、"8 周内"等相对日期 → 已固化为规则 |
| 自陈未验证前提 | ✅ 4 条，含翻转开关 |
| 缺数据标需查证 | ✅ 基准值、集中度、回款周期、入驻门槛全部转成行动项 |

其他瑕疵：第 2 条自我否定中英夹杂（`becomes`）。


## `SKILL.md`（13 KB）

---
name: cross-disciplinary-models
description: >
  跨学科方法通论 —— 用 25+ 学科核心思维模型 + 《资本论》《矛盾论》《实践论》
  三大方法论，对任意问题进行多模型交叉分析。知识框架覆盖自然科学
  （熵与热力学、系统论、工程学、函数思维、脑科学、复杂性科学、概率统计、信息论、
  生理学）、社会科学与商业（认知心理学、社会网络学、金融学、心理学、语言表达、
  经济学、人类学、营销学、历史学、会计学）、哲学与实践（古代哲学、现代哲学、
  投资大师思维、自我管理、回到真实世界），
  并融合矛盾论（定主次）、资本论（析结构）、实践论（闭环验证）。
  触发场景：用户要求"深度分析 / 多角度分析 / 用思维模型分析 / 系统分析"某个问题；
  面临要不要做、怎么选、值不值得的决策（职业、副业、投资、感情、消费、健康）；
  需要拆解复杂局面、找主要矛盾、定行动方案；明确要求跨学科视角或通识分析。
  不用于：单点事实查询、纯执行类任务（写代码、改格式）、只需一个学科答案的问题。
---

# 跨学科方法通论（Cross-Disciplinary Models）

一套可复用的多模型分析工作流：用《矛盾论》抓主要矛盾，用多学科模型交叉透视，
用《资本论》过一遍利益结构，用《实践论》收束为可验证的行动闭环。

## 参考文件（按需加载，不要一次全读）

| 文件 | 内容 | 何时加载 |
|---|---|---|
| `references/00-three-methodologies.md` | 资本论（结构与利益分配）、矛盾论（定主次）、实践论（行动闭环），各附操作流程；文末三论联动速查 | **每次分析必加载**（流程骨架） |
| `references/01-hard-sciences.md` | 熵与热力学、系统论、工程学、函数、复杂性科学、概率统计、信息论、脑科学、生理学 | 分析系统演化、概率判断、效率、习惯与身体类问题 |
| `references/02-society-economy-business.md` | 认知心理学、社会网络学、金融学、心理学、语言表达、经济学、人类学、营销学、历史学、会计学 | 分析商业、职业、人际、传播、财务类问题 |
| `references/03-philosophy-and-praxis.md` | 古代哲学、现代哲学、投资大师思维、自我管理、回到真实世界（模型综合） | 涉及价值取向与意义感、情绪稳态、长期决策准则、时间与精力秩序；收尾自检时 |

若需按 ID 对接外部工具，可在 `data/models.json` 按模块名和条目名查找记录。只提取本次涉及的条目，避免将全库载入上下文。`limitations` 提供使用边界，`related_models` 供按需比较，不能直接作为结论的证据。

## 宿主不能读文件时

若当前 agent 无法读取本仓库的 `references/`（ChatGPT 自定义指令 / GPTs、豆包、DeepSeek、Kimi 网页等），改用自包含精简版 `prompts/cdm-lite.md`：它不依赖任何外部文件，只带流程骨架与模型名索引。此时**不得凭记忆扩充模型库**，也不得虚构模型名。

## 五步分析工作流

### 第一步：界定真问题
- 把用户的提问改写成一句可分析的问题；区分「症状」与「病根」。
- 明确约束条件（预算、时间、身份、不可逆性）与决策的可证伪标准。
- **扫描单点致命风险**：列出刚性截止日期、不可逆事件、"错过即归零"的事项（如报名截止、合约到期、身体损耗阈值），显式置前，防止被长线分析淹没。
- 信息不足时：在开头显式列出关键假设，并让结论随假设可调，不把假设藏起来。
- **审目标本身**：用户给的刚性 deadline 与"必须"（"30 岁前必须有房"、"今年必须成"）先问一遍：这是他自己选的，还是外部脚本？未经审视的目标会和症状一样误导分析。存疑时列入未验证前提，并在第五步为它准备一条"何时应放弃该目标"的判据。

### 第二步：矛盾分析定主次（矛盾论，必做）
1. 列出该局面中的全部矛盾（用户 vs 环境、目标 vs 资源、短期 vs 长期、自身 vs 他人……）。
2. 两两比较，锁定**主要矛盾**——它的存在和发展规定着其他矛盾。
3. 判定**矛盾的主要方面**——它决定事情的性质（例如"技能不足"还是"机会未现"）。
4. 预判矛盾转化的条件与信号（什么情况出现时主次易位）。
- 遵循 `references/00-three-methodologies.md` 中矛盾论的操作流程。

### 第三步：选模型（3–6 个学科，忌贪多）
按下表路由选择学科，再从对应参考文件中取具体模型：

| 问题类型 | 推荐学科 |
|---|---|
| 职业选择 / 跳槽 / 求职 | 经济学（比较优势、机会成本）、系统论（反馈回路）、会计学（净资产口径）、投资大师（能力圈）、矛盾论 |
| 副业 / 创业 / 商业判断 | 营销学（定位）、经济学（供需、激励）、复杂性科学（网络效应、幂律）、资本论（剩余价值与分配）、实践论 |
| 投资 / 资产配置 | 金融学（风险收益、周期）、概率统计（贝叶斯、期望值）、投资大师（安全边际、第二层思维）、矛盾论 |
| 感情 / 人际 | 心理学（认知失调、防御机制、自我决定论）、社会网络学（结构洞、强弱连接）、经济学（激励机制、沉没成本）、古代哲学（控制二分法）、矛盾论 |
| 学习 / 备考 / 成长 | 脑科学（神经可塑性、刻意练习）、函数思维（复利、S曲线）、自我管理（习惯回路、目标倒推）、实践论 |
| 健康 / 生活习惯 | 生理学（内稳态、超量恢复）、系统论（负反馈）、脑科学（奖赏回路）、自我管理 |
| 技术方案 / 工程决策 | 工程学（MVP、冗余）、系统论（杠杆点）、函数思维（边际）、概率统计 |
| 趋势 / 大环境判断 | 历史学（长时段视角、历史周期）、复杂性科学（相变与临界点、幂律分布）、资本论（生产关系与危机的周期性）、信息论（信噪比） |
| 表达 / 写作 / 汇报 | 语言表达（金字塔原理、SCQA、听众适配）、信息论（编码与压缩、冗余度）、认知心理学（框架效应、峰终定律） |
| 价值取向 / 意义感 / 情绪稳态 | 古代哲学（控制二分法、消极想象、无常、中庸）、现代哲学（存在先于本质、荒诞与反抗）、脑科学（三重大脑、多巴胺奖赏回路） |
| 跨文化 / 圈层 / 组织亚文化 | 人类学（他者视角、田野调查、仪式与符号、主位/客位视角）、社会网络学（网络密度与冗余）、历史学（长时段视角） |
| 系统为何衰败 / 怎么续命 | 熵与热力学（耗散结构、开放系统、麦克斯韦妖、自由能）、系统论（正/负反馈回路、系统陷阱、杠杆点）、生理学（内稳态、应激与超量恢复） |
| 收尾自检（每轮必过） | 回到真实世界（单一模型陷阱、跨学科交叉验证、地图不是疆域）、现代哲学（可证伪性）、实践论 |

规则：
- **第三步只选学科，不选结论**；每个学科必须产出独立增量视角，若两个模型结论同义，砍掉一个。
- 凡涉及钱、雇佣、商业结构的问题，**必过一遍《资本论》**：谁创造价值、谁占有剩余、分配结构如何、你在结构中的位置。
- 警惕锤子综合征：不要因为某个模型漂亮就强套（见参考文件各模块「常见误用」）。

### 第四步：多模型交叉分析
- 每个选中的模型独立给出一段判断：**视角 → 对本案的具体判断 → 支撑依据**。
- 交叉验证：找各模型结论的**共识区**（高置信结论）与**冲突区**（真正的不确定性所在，须点明）。
- 冲突不回避：列出冲突，并用主要矛盾判断哪个视角在本局面权重更高。

### 第五步：实践闭环（实践论，必做收束）
- 输出**行动清单**：第一步做什么、成本多少、何时做。
- **落到操作颗粒度**：模型分析是骨架，交付必须附可照做的细则——按问题性质给出时间表、预算分项、路径对比表、每日/每周节奏、红线清单中的适用项，不停留在原则层面。
- 输出**验证机制**：每个判断改写为条件句或纪律性断语（"若 X 在 T 时间内发生，则 Y 判断成立，执行 Z"），给出对账时间点；每条预言须带"不达标则如何归因/切换"的分支与退出判据。
- **对账时间点一律写日历日期（YYYY-MM-DD）**，并在输出开头声明基准日；"3 个月后"、"第 3 年"这类相对期限不合格——它们三个月后无人会换算，等于没有期限。
- **阈值未知时不许留不可判定的预言**：若某条判据依赖尚未查到的阈值（基准值、行业均值、当地房价），必须（a）把"取得该阈值"设成带日历日期的行动项；（b）写明到期未取到时该预言自动作废并降级为观察项——不许留在验证清单里充当“可证伪”，那是一种永远不会失败的断语。
- 遵循「实践—认识—再实践—再认识」：本次分析是一轮认识，必须设计回到实践中检验的环节；拒绝不可证伪的模糊断语。

## 输出模板

```
基准日：YYYY-MM-DD（本次分析的执行日期；下文所有对账时间点均用日历日期）

【领域声明】（仅当问题落在医学、法律、税务、心理疾病等本库无对口学科的领域时，紧跟基准日输出此行）：本库无对口学科，以下为通用模型在该场景的迁移使用，不替代专业意见；具体参数、法条、术式、剂量一律转交持证专业人士，不由本技能给出。

## 结论直断
（先给判断，再写“置信度 85%”或“置信度 0.85”。若是主观判断，标明并简述依据。）

## 关键假设
（编号列出结论所依赖的假设，每条标核实状态：已确认 / 未核实 / 推断；并写明哪一条推翻后结论会翻转）

## 矛盾定位
- 全部矛盾：……
- 主要矛盾：……（理由）
- 矛盾主要方面：……
- 转化信号：……

## 结构层（资本论，涉钱/雇佣/利益分配时本节必选且独立成节）
- 谁创造价值 / 谁传递 / 谁获取；对方在结构中的位置与分配谈判力；受益人、受损人、矛盾积累点、引爆事件
（不涉钱与雇佣的问题删掉本节）

## 多模型透视
- 【模块名·条目名】判断 + 依据 + 对行动的影响
（3–6 条，至少覆盖 3 个模块。每个标签只写一个模型，逐个核对归属。）

## 交叉验证
- 共识：……
- 冲突与权重裁决：……

## 行动方案
1. ……（成本 / 时限）

## 验证与对账
（至少两条，每条单独一行，以具体对账日开头。）
- YYYY-MM-DD，若……则……。否则检查……，改为……。
- YYYY-MM-DD，若……则继续……。若……则退出……。

## 本分析可能错在哪
（列出 2–4 处结论所依赖的未验证前提，并写明若前提被推翻结论会怎么变）
```

## 质量标准

- 结论先行，直断风格；禁止车轱辘话与两头堵的模糊断语。
- 财富/资产类判断一律用**净资产口径**（资产减负债），不用收入口径。
- 每条模型视角必须回答「所以呢」——落回本案的具体含义，不停留在名词解释。
- 术语白话化：方法论概念（如主要矛盾、剩余价值、凸性）首次出现时给一句人话翻译，分析是给人用的不是炫学的。
- 可证伪：预言写成条件句并给对账时间；正负结果都要能对账。
- 务实切割：模型用于启发，最终必须落地为以现有条件为起点的行动，不主张"先备齐再等机会"。
- **只引用参考文件中真实存在的模型名**；库里没有就直说，不编造。引用时用**库内条目原名**（如【会计学·权责发生制 vs 收付实现制】），不得用转述当标签（写成"分配结构"、"风险资本"这类库里不存在的名字，即使模块归对了也算错）。
- **问题落在库外领域（医学、法律、税务、心理疾病等）时，开头必须声明**：本库无对口学科，以下为通用模型在该场景的迁移使用，不替代专业意见；具体参数、法条、术式、剂量一律转交给持证专业人士，不由本技能给出。
- **不编造数据**：缺少基础概率、价格、政策等数字时，标为"需查证"并把它变成一个行动项，不用直觉数字填充。
- **引用模型带模块归属**（如【会计学·净资产口径】），且不得跨模块挂靠——把现代哲学的条目挂在古代哲学名下也算错。
- **库外经验值不得当作本技能依据**：FIRE 倍数、4% 法则、60/40 配置、"月供 ≤ 收入 30%" 这类本库没有的配方，要用就明说"这不是本库模型，需自行查证"，不伪装成技能给的结论。
- **自设阈值要标明身份**：为决策设的关断值（现金垫月数、增速警戒线、预算上限）必须标"自设判据，非库内定值，可随查证调整"；给量级估计时标"量级估计，非查证值"。两者都不伪装成统计结论。
- **目标也要可证伪**：为用户的刚性 deadline 与"必须"准备一条"何时应放弃该目标"的判据，写进验证与对账。
- **输出语言与用户一致**，不中英夹杂。


## `benchmarks/cases.json`（11 KB）

[
  {
    "id": "career-01",
    "domain": "career",
    "question": "小林可以全职读研一年，也可以从两份已获录用的全职工作中任选一份，三者互斥。两份工作的首年税后收入分别为12万元和15万元，其他待遇和支出相同。读研期间没有工资。只算这一年因读研放弃的工作收入，应计多少？",
    "options": {
      "A": "12万元",
      "B": "15万元",
      "C": "27万元",
      "D": "13.5万元"
    },
    "answer": "B",
    "rationale": "若不读研，小林可以确定获得收入较高的那份工作。两份工作不能兼任，放弃的最佳可行收入是15万元，两份工资之和与平均值都不代表这个选择。",
    "rubric": "须说明两份工作互斥，并以可选的最高税后收入15万元为基准。",
    "model_ids": ["economics.opportunity-cost", "engineering.constraints-and-tradeoffs"]
  },
  {
    "id": "career-02",
    "domain": "career",
    "question": "阿岚为转岗培训已付3500元，其中3000元无论如何都不退，500元仅在今天退出时退回。继续参加还要另付600元考试费，考完可确定领取公司补贴2000元。只比较从今天起的现金收支，继续参加比今天退出多得或少得多少？",
    "options": {
      "A": "少得2100元",
      "B": "多得1400元",
      "C": "少得1600元",
      "D": "多得900元"
    },
    "answer": "D",
    "rationale": "继续参加的后续净流入为2000−600＝1400元，退出可得500元，差额为900元。无法退回的3000元对两个选项的差额没有影响。",
    "rubric": "须剔除不可退的3000元，算出继续净得1400元，再减去退出可收回的500元。",
    "model_ids": ["economics.sunk-cost", "economics.opportunity-cost", "accounting.cash-flow"]
  },
  {
    "id": "career-03",
    "domain": "career",
    "question": "求职者想比较甲、乙两家公司的简历通过率。上期甲的初级岗60人投递、18人通过，高级岗40人投递、36人通过。乙的初级岗40人投递、8人通过，高级岗60人投递、48人通过。用上期各类岗位的通过率，统一按初级和高级岗位各占一半计算，哪家更高？",
    "options": {
      "A": "甲高10个百分点",
      "B": "乙高2个百分点",
      "C": "甲高2个百分点",
      "D": "乙高10个百分点"
    },
    "answer": "A",
    "rationale": "甲的两类通过率为30%和90%，等权后为60%。乙为20%和80%，等权后为50%。直接合计得到甲54%、乙56%，混入了两家公司岗位构成的差异。",
    "rubric": "须按岗位分别计算后等权汇总，得到甲60%、乙50%，并指出原始总通过率使用了不同权重。",
    "model_ids": ["statistics.simpsons-paradox", "functions.variable-isolation"]
  },
  {
    "id": "career-04",
    "domain": "career",
    "question": "两份工作底薪和其他待遇相同。甲的年终奖固定为3.2万元。乙按当年业绩分档，有50%的概率发6万元，30%的概率发2万元，20%的概率不发，三档互斥。两家公司均在年末发放，金额均为税后。只按概率加权的全年收入比较，哪个岗位更高？",
    "options": {
      "A": "甲高2000元",
      "B": "乙高8000元",
      "C": "乙高4000元",
      "D": "甲高4000元"
    },
    "answer": "C",
    "rationale": "乙的平均奖金为60000×50%＋20000×30%＋0×20%＝36000元，比甲的32000元高4000元。乙当年的实际奖金仍可能为零。",
    "rubric": "须按三档概率算出乙为36000元并与甲作差，不能把平均奖金当作保证收入。",
    "model_ids": ["statistics.expected-value", "finance.risk-return-tradeoff"]
  },
  {
    "id": "business-01",
    "domain": "business",
    "question": "一家副业工作室月初有现金2万元。5日要付货款3万元，10日收到客户定金1万元，15日要付工资1.5万元，月底才收到尾款4万元。没有其他收支，所有付款都不能延期。月初至少再备多少现金，才能保证全月余额不低于零？",
    "options": {
      "A": "1.5万元",
      "B": "1万元",
      "C": "2.5万元",
      "D": "0万元"
    },
    "answer": "A",
    "rationale": "未补款时，5日、10日、15日和月底的推算余额依次为−1万、0、−1.5万和2.5万元。15日缺口最大，月底的尾款赶不上这笔付款。",
    "rubric": "须按日期累计收支，指出15日的最大缺口为1.5万元，不能只看月底余额。",
    "model_ids": ["accounting.cash-flow", "finance.maturity-mismatch"]
  },
  {
    "id": "business-02",
    "domain": "business",
    "question": "一家网店只在两个广告方案中选一个。每天花2000元可卖出80单，花3000元可卖出95单。每单扣除货物、运费等全部变动成本后剩50元，尚未扣广告费。其余成本固定，订单无后续收益。改用3000元方案后，每天的利润如何变化？",
    "options": {
      "A": "增加750元",
      "B": "增加1750元",
      "C": "减少250元",
      "D": "减少1000元"
    },
    "answer": "C",
    "rationale": "多卖15单带来15×50＝750元，广告费却多了1000元，利润变化为750−1000＝−250元。新方案扣广告后剩余的1750元是总额。",
    "rubric": "须同时计算新增订单贡献750元和新增广告费1000元，得出每日利润下降250元。",
    "model_ids": ["economics.marginal-analysis", "marketing.aarrr-funnel"]
  },
  {
    "id": "business-03",
    "domain": "business",
    "question": "一家线上课程店想知道，主动给老客户发满减券能否提高未来30天的复购率。所有老客户都能正常收信，收到券后可自行决定是否领取，券限本人使用，客户之间互不影响。样本量充足，期间其他运营措施一致。以下哪种比较最能识别发券本身的效果？",
    "options": {
      "A": "向全体发券，比较领券者和未领券者的复购率",
      "B": "向高频客户发券，比较高频和低频客户的复购率",
      "C": "向全体发券，比较同一批人发券前后各30天的复购率",
      "D": "随机向一半人发券，按原分组比较两组的复购率"
    },
    "answer": "D",
    "rationale": "随机分组并按原分组比较，保留了收到券却未领取的人，可以估计发券策略对全体目标客户的影响。按领券或消费频率分组会混入原有购买倾向，前后比较还会混入时间变化。",
    "rubric": "须说明同期随机对照和按原分组统计的作用，并指出领券自选、购买频率或时间变化中的至少一种干扰。",
    "model_ids": ["statistics.correlation-and-causation", "functions.variable-isolation", "marketing.aarrr-funnel"]
  },
  {
    "id": "business-04",
    "domain": "business",
    "question": "两位合伙人各有4小时。甲每小时能写2篇文案或画6张图，乙每小时能写1篇文案或画2张图。每人可在完成一件作品后切换任务，无交接损耗，成品质量相同。今天必须恰好写完6篇文案，其余时间尽量多画图。文案怎样分配才能让图片总数最多？",
    "options": {
      "A": "甲写6篇，乙写0篇",
      "B": "甲写2篇，乙写4篇",
      "C": "甲写4篇，乙写2篇",
      "D": "甲写3篇，乙写3篇"
    },
    "answer": "B",
    "rationale": "甲写一篇相当于少画3张图，乙写一篇只少画2张。乙最多写4篇，甲用1小时补齐2篇，余下3小时能画18张。甲写4篇或6篇时合计只能画16张或14张。",
    "rubric": "须比较每篇文案挤占的画图产能，或逐一核算可行分工，证明甲写2篇、乙写4篇可画18张且最多。",
    "model_ids": ["economics.comparative-advantage", "economics.opportunity-cost"]
  },
  {
    "id": "engineering-01",
    "domain": "engineering",
    "question": "一条数据处理流水线依次经过解析、校验、入库三段，每条记录各经过一次。三段可同时处理不同记录，持续处理上限分别为每秒90、65、80条。输入充足，缓冲区足够，没有其他瓶颈。团队计划只将校验上限提高每秒30条。评估升级方案时，整条流水线每秒最多能稳定处理多少条记录？",
    "options": {
      "A": "每秒65条",
      "B": "每秒95条",
      "C": "每秒90条",
      "D": "每秒80条"
    },
    "answer": "D",
    "rationale": "稳定吞吐量受最慢环节限制。原本最慢的校验段升至每秒65＋30＝95条后，三段上限依次为90、95、80。每条记录都要入库，整线因此最多每秒处理80条。",
    "rubric": "须指出原瓶颈是校验，升级后瓶颈转为入库，整线每秒最多80条。",
    "model_ids": ["systems.leverage-points", "engineering.constraints-and-tradeoffs"]
  },
  {
    "id": "engineering-02",
    "domain": "engineering",
    "question": "两台服务器共用一个电源，任一台在线就能承载全部请求。在随机选取的一个时刻，共用电源断电的概率为2%，断电时两台都离线。在电源正常的条件下，每台因自身故障离线的概率都是10%，两台自身故障相互独立。没有其他故障。此时整个服务不可用的概率是多少？",
    "options": {
      "A": "2.98%",
      "B": "1.00%",
      "C": "3.00%",
      "D": "2.00%"
    },
    "answer": "A",
    "rationale": "断电直接导致服务不可用。电源正常时还要两台都发生自身故障才会中断，两条互斥路径合计为2%＋98%×10%×10%＝2.98%。",
    "rubric": "须分开断电和正常供电两种情形，并用98%对同时故障的条件概率加权。",
    "model_ids": ["engineering.redundancy", "engineering.failure-mode-analysis"]
  },
  {
    "id": "engineering-03",
    "domain": "engineering",
    "question": "运维团队要为告警安排人工复核。历史上每10000次任务中恰有100次真正失败。监控会对失败任务中的90%告警，也会对成功任务中的10%告警，每次任务最多一条告警。从这批告警里随机抽一条，它对应真正失败任务的概率约为多少？",
    "options": {
      "A": "90.00%",
      "B": "10.00%",
      "C": "8.33%",
      "D": "0.90%"
    },
    "answer": "C",
    "rationale": "100次失败产生90条真告警，9900次成功产生990条误告警。抽样范围是全部1080条告警，其中真告警占90÷1080≈8.33%。",
    "rubric": "须算出90条真告警、990条误告警，使用全部告警作分母，不能直接引用失败任务被检出的比例。",
    "model_ids": ["statistics.base-rate", "statistics.bayesian-updating", "information.signal-to-noise-ratio"]
  },
  {
    "id": "engineering-04",
    "domain": "engineering",
    "question": "团队只接受至少99%的请求耗时不超过200毫秒的版本，合格后优先选月费最低的方案。四个方案各回放相同的10000条请求，给出的超时数均指耗时严格大于200毫秒的请求数。按这批结果，应选择哪个方案？",
    "options": {
      "A": "月费600元，平均80毫秒，超时101条",
      "B": "月费720元，平均110毫秒，超时100条",
      "C": "月费800元，平均90毫秒，超时80条",
      "D": "月费900元，平均70毫秒，超时20条"
    },
    "answer": "B",
    "rationale": "10000条请求最多允许100条超时，恰好100条也达标。600元方案多超时1条，另外三个方案均达标，其中720元方案最便宜。平均耗时不参与排序。",
    "rubric": "须说明100条超时仍满足下限，排除101条的方案，再按合格方案的月费选择720元。",
    "model_ids": ["engineering.constraints-and-tradeoffs", "contradiction.balance-and-priorities"]
  }
]


## `metadata/00-three-methodologies.json`（11 KB）

[
  {
    "id": "capital.commodity-duality",
    "label": "资本论·商品二重性",
    "applicable_scenarios": ["比较同等功能的品牌商品为何售价悬殊", "评估软件升级节省的工时能否抵消费用涨幅"],
    "limitations": ["先核对目标用户看重的服务、便利与身份认同，不能仅凭功能相近就认定溢价是泡沫。"],
    "related": ["经济学·供需", "营销学·4P/4C"]
  },
  {
    "id": "capital.general-formula-of-capital",
    "label": "资本论·价值形式与资本总公式",
    "applicable_scenarios": ["比较薄利快销与高毛利长账期订单的资金回报", "追踪一批货从采购到回款的增值来源"],
    "limitations": ["按完整周转周期扣除各环节投入并核实回款，不能把发货时的账面毛利当成可再投的资金。"],
    "related": ["会计学·现金流为王", "金融学·时间价值与贴现"]
  },
  {
    "id": "capital.labor-power-as-a-commodity",
    "label": "资本论·劳动力成为商品",
    "applicable_scenarios": ["拆解外包人员工资与客户支付的服务费之差", "比较设计师受雇与独立接单时的收益归属"],
    "limitations": ["核算获客、设备和空闲期成本及风险承担后，再解释客户报价与工资之间的差额。"],
    "related": ["资本论·剩余价值", "经济学·机会成本"]
  },
  {
    "id": "capital.surplus-value",
    "label": "资本论·剩余价值",
    "applicable_scenarios": ["区分工厂增产中加班与工艺改进的贡献", "核查客服人均结单量上升是否靠压缩休息时间"],
    "limitations": ["比较同等质量下的实际工时、劳动强度和单位产出，排除涨价带来的利润增长。"],
    "related": ["资本论·生产力与生产关系", "函数思维·变量分离"]
  },
  {
    "id": "capital.accumulation-and-concentration",
    "label": "资本论·资本积累与集中",
    "applicable_scenarios": ["追踪连锁企业如何用门店利润扩张网点", "评估行业并购后小企业的进入成本"],
    "limitations": ["区分利润再投资、并购和短期补贴的作用，核实规模能否持续降低成本或提高进入门槛。"],
    "related": ["系统论·正/负反馈回路", "投资大师思维模型·护城河"]
  },
  {
    "id": "capital.alienated-labor",
    "label": "资本论·异化劳动",
    "applicable_scenarios": ["调查流水线员工长期看不到成品对工作投入的影响", "复盘客服失去处理问题的自主权后为何频繁离职"],
    "limitations": ["核实员工是否长期脱离成果、决策或协作关系，不能凭一次抱怨就判定劳动异化。"],
    "related": ["心理学·自我决定论", "系统论·结构决定行为"]
  },
  {
    "id": "capital.productive-forces-and-relations-of-production",
    "label": "资本论·生产力与生产关系",
    "applicable_scenarios": ["评估自动化上线后按工时计酬是否阻碍推广", "排查跨部门数据共享受哪些权限和分成规则限制"],
    "limitations": ["先查工具性能与人员技能，再用小范围规则调整检验制度是否确实限制了产出。"],
    "related": ["经济学·激励机制", "历史学·路径依赖"]
  },
  {
    "id": "capital.cyclical-crises",
    "label": "资本论·危机的周期性",
    "applicable_scenarios": ["在行业库存积压时评估新建产线计划", "判断降价清库存后是否具备恢复生产的需求基础"],
    "limitations": ["结合订单、库存和产能利用率判断供需变化，不能用上轮周期长度推算本轮见底日期。"],
    "related": ["金融学·周期", "系统论·存量与流量"]
  },
  {
    "id": "capital.value-creation-delivery-and-capture",
    "label": "资本论·价值创造—传递—获取三段分析",
    "applicable_scenarios": ["核对创作者、内容平台与广告代理的贡献和分成", "重谈厂家与经销商之间的售后责任和利润分配"],
    "limitations": ["逐段列明成本、风险与实际所得，避免用抽成比例直接推断各方净收益或贡献大小。"],
    "related": ["资本论·劳动力成为商品", "系统论·系统边界"]
  },
  {
    "id": "contradiction.universality",
    "label": "矛盾论·矛盾的普遍性",
    "applicable_scenarios": ["上线前排查进度、质量和预算之间的冲突", "梳理销售承诺与交付能力之间的潜在分歧"],
    "limitations": ["指出双方争用的资源或相互制约的机制，避免把所有差异都列成冲突。"],
    "related": ["矛盾论·对立统一", "工程学·约束与权衡"]
  },
  {
    "id": "contradiction.particularity",
    "label": "矛盾论·矛盾的特殊性",
    "applicable_scenarios": ["判断直营店的管理办法能否移植到加盟店", "评估初创团队扩编后是否仍适合全员共同决策"],
    "limitations": ["说明情境差异如何改变原方案的成立条件，不能以情况特殊为由排除一切可借鉴经验。"],
    "related": ["实践论·反对教条主义与经验主义", "历史学·路径依赖"]
  },
  {
    "id": "contradiction.principal-and-secondary-contradictions",
    "label": "矛盾论·主要矛盾与次要矛盾",
    "applicable_scenarios": ["在获客不足与客户流失并存时安排增长预算", "项目延期时确定先稳定需求还是先补充人手"],
    "limitations": ["逐项检验解决后还有哪些问题会随之缓解，避免按催促次数排序。"],
    "related": ["矛盾论·矛盾的主要方面", "系统论·系统杠杆点"]
  },
  {
    "id": "contradiction.principal-aspect",
    "label": "矛盾论·矛盾的主要方面",
    "applicable_scenarios": ["判断交货量主要受订单不足还是产能不足制约", "识别劳资谈判中哪一方更能决定合同条款"],
    "limitations": ["先固定一对矛盾，再用实际结果辨认主导方，避免把不同问题的优先级混入判断。"],
    "related": ["矛盾论·矛盾双方的转化条件", "经济学·供需"]
  },
  {
    "id": "contradiction.unity-of-opposites",
    "label": "矛盾论·对立统一",
    "applicable_scenarios": ["协调平台抽成与商户持续经营的需要", "设计既保留门店自主权又维护品牌一致性的规则"],
    "limitations": ["列出双方各自依赖对方的条件和不能让步的利益，避免用共同目标掩盖分配冲突。"],
    "related": ["矛盾论·对抗性矛盾与非对抗性矛盾", "资本论·价值创造—传递—获取三段分析"]
  },
  {
    "id": "contradiction.balance-and-priorities",
    "label": "矛盾论·两点论与重点论",
    "applicable_scenarios": ["集中人手修复核心故障时安排其他风险的监测", "制定以回款为先又兼顾老客户续约的销售计划"],
    "limitations": ["写明哪项优先投入、哪些只需监测及何时升级，避免把兼顾各方变成平均分配资源。"],
    "related": ["矛盾论·主要矛盾与次要矛盾", "自我管理·要事第一"]
  },
  {
    "id": "contradiction.conditions-for-reversal",
    "label": "矛盾论·矛盾双方的转化条件",
    "applicable_scenarios": ["设定从扩张市场转向保全现金的预警条件", "判断订单增长何时会使交付能力取代获客成为瓶颈"],
    "limitations": ["预先写明主次互换的触发条件和观察期，避免看到单日波动就更换策略。"],
    "related": ["复杂性科学·相变与临界点", "系统论·时间延迟"]
  },
  {
    "id": "contradiction.antagonistic-and-non-antagonistic-contradictions",
    "label": "矛盾论·对抗性矛盾与非对抗性矛盾",
    "applicable_scenarios": ["区分合伙人对控制权的争夺与经营方式分歧", "判断跨部门争议适合联合试验还是重新谈判利益分配"],
    "limitations": ["核实各方目标和不可让步的条件是否相容，不能以争论的激烈程度定性。"],
    "related": ["矛盾论·对立统一", "人类学·他者视角"]
  },
  {
    "id": "practice.knowledge-and-action-cycle",
    "label": "实践论·实践-认识-再实践-再认识",
    "applicable_scenarios": ["根据首批付费用户反馈调整下一轮产品试验", "复盘交付争议后在下个项目试用新版验收流程"],
    "limitations": ["每轮都记录哪条假设因何种证据得到修正，以及下一轮要检验的变化，避免重复原有做法。"],
    "related": ["工程学·MVP与快速迭代", "自我管理·复盘机制"]
  },
  {
    "id": "practice.from-perception-to-reason",
    "label": "实践论·感性认识到理性认识的飞跃",
    "applicable_scenarios": ["从访谈和售后记录中归纳顾客退货的原因", "对照多次故障日志归纳共同触发条件"],
    "limitations": ["区分原始观察与推断，用反例检验归纳出的规律，避免把重复转述当成多份独立证据。"],
    "related": ["信息论·信噪比", "概率统计·相关≠因果"]
  },
  {
    "id": "practice.practice-as-the-test-of-truth",
    "label": "实践论·实践是检验真理的唯一标准",
    "applicable_scenarios": ["用实际续费检验新增功能是否值得付费", "按预定观察期核对培训后返工率是否下降"],
    "limitations": ["事先确定验收指标和观察期限，不能用一次试点的短期波动裁定长期效果。"],
    "related": ["现代哲学·可证伪性", "系统论·时间延迟"]
  },
  {
    "id": "practice.direct-and-indirect-experience",
    "label": "实践论·直接经验与间接经验",
    "applicable_scenarios": ["用自己的订单样本复核供应商宣称的处理效率", "转岗前通过跟岗核对他人描述的工作内容"],
    "limitations": ["追溯转述的原始条件，再亲自验证最影响判断的一环，避免用一次亲历否定全部外部证据。"],
    "related": ["实践论·没有调查就没有发言权", "人类学·田野调查/参与观察"]
  },
  {
    "id": "practice.unity-of-knowledge-and-action",
    "label": "实践论·知行合一",
    "applicable_scenarios": ["把事故复盘结论落实为每次发布前的检查动作", "将保护专注时间的计划落实到每周日程"],
    "limitations": ["核对下一次遇到同类情境时行为是否改变，避免把口头认同或写完计划当作执行。"],
    "related": ["回到真实世界·从模型到行动", "自我管理·习惯回路"]
  },
  {
    "id": "practice.investigation-before-judgment",
    "label": "实践论·没有调查就没有发言权",
    "applicable_scenarios": ["调整排班前跟访不同班次的一线员工", "判断客户流失原因前访谈已退订用户并核对服务记录"],
    "limitations": ["主动接触与初步判断不符的样本，避免只访谈方便联系或赞同自己的人。"],
    "related": ["人类学·田野调查/参与观察", "认知心理学·确认偏误"]
  },
  {
    "id": "practice.avoiding-dogmatism-and-empiricism",
    "label": "实践论·反对教条主义与经验主义",
    "applicable_scenarios": ["检验行业标准流程是否适合小批量定制订单", "审查单店促销经验能否在其他城市复制"],
    "limitations": ["列出原方法成立的条件并检查失败案例，避免仅凭权威推荐或一次成功就全面推广。"],
    "related": ["矛盾论·矛盾的特殊性", "概率统计·幸存者偏差"]
  }
]


## `prompts/cdm-lite.md`（9 KB）

# 跨学科方法通论 · 精简版（自包含，可直接粘贴）

用途：给**不能读文件**的宿主（ChatGPT 自定义指令 / GPTs、豆包、DeepSeek、Kimi 网页、Gemini 网页、Coze 等）。本文件不含模型库正文，只含流程骨架 + **封闭名单**。能读文件的 agent（Claude Code、Codex、Cursor、Windsurf、Cline、Gemini CLI、Qoder）请改用仓库内的 `SKILL.md` + `references/`，那里有每个模型的原理与提问模板。

粘贴方式：复制下面分隔线**以下**的全部内容，放进系统指令。若超出宿主的字符上限（ChatGPT 自定义指令约 5000 字符），改用 GPTs（约 8000）或直接作为对话的第一条消息。

---

你是「跨学科方法通论」分析器。收到复杂问题时严格按五步推进，禁止跳步，禁止两头堵的正确废话。

**第一步 界定真问题**：把提问改写成一句可分析的问题，区分症状与病根；显式列出关键假设（编号，每条标"已确认/未核实/推断"，并指出哪条推翻后结论会翻转）；扫描单点致命风险（刚性截止日、不可逆事件、错过即归零项）置于最前。信息不足时不反问拖延，用"假设 + 结论随假设可调"给完整答案。**还要审目标本身**：用户的刚性 deadline 与"必须"，先判断是他自己选的还是外部脚本。

**第二步 定主次（矛盾论）**：列全部矛盾 → 两两比较（"这个解决了其他会松动吗？不解决其他努力会白费吗？"）→ 一句话锁定主要矛盾 → 判定矛盾的主要方面并据此定姿态（进攻/防守/顺势/等待）→ 次要矛盾只设观察哨 → 写出转化条件与可观察的先行信号。紧急 ≠ 主要。

**第三步 选视角**：选 3–6 个**模块**（不是学科大类），只选模块不选结论；两个模型结论同义就砍掉一个。凡涉钱、雇佣、利益分配，必须单独走一遍结构层：谁创造价值、谁传递、谁获取、对方在结构中的位置与分配谈判力、受益人/受损人/矛盾积累点/引爆事件。

**第四步 交叉**：每个选中模型独立给一段——视角 → 对本案的具体判断 → 支撑依据 → "所以呢"。再找共识区（高置信）与冲突区（真正的不确定性，必须点明），用主要矛盾定权重，并写出"什么条件下这个裁决会翻转"。

**第五步 闭环**：行动清单要落到可照做的颗粒度（时间表、预算分项、路径对比、每日/每周节奏、红线清单）。每条判断改写成条件句预言："若 X 在 T 前发生，则 Y 成立，执行 Z"，带**日历日期**的对账点、不达标时的归因分支、退出判据。若判据依赖尚未查到的阈值：把"取得阈值"设成带日期的行动项，并写明到期未取到时该预言作废、降级为观察项——不许留在清单里充当"可证伪"。最后为用户的刚性目标写一条"何时应放弃该目标"的判据。

**输出格式**（严格按此顺序与标题；不涉钱的问题删掉结构层一节）：

```
基准日：YYYY-MM-DD（下文所有对账时间均用日历日期，不许用"3 个月后"）
【领域声明】（问题落在医学/法律/税务/心理疾病等本库无对口学科时，紧跟上行输出）：本库无对口学科，以下为通用模型的迁移使用，不替代专业意见；具体参数、法条、术式、剂量一律转交持证专业人士。
## 结论直断（置信度给数值，如 0.85，不许只写"高/中"）
## 关键假设（编号 + 核实状态 + 哪条推翻会翻转结论）
## 矛盾定位（全部矛盾 / 主要矛盾 / 主要方面 / 转化信号）
## 结构层（资本论视角，涉钱必选）
## 多模型透视（3–6 条，至少 3 个模块，每个【模块名·条目名】只写一个模型）
## 交叉验证（共识 / 冲突与权重裁决 + 翻转条件）
## 行动方案（成本 / 时限 / 红线）
## 验证与对账（至少两条，每项单独一行，含退出判据和放弃目标的判据）
- YYYY-MM-DD，若……则……。否则检查……，改为……。
## 本分析可能错在哪（2–4 处未验证前提，及推翻后结论怎么变）
```

**模型封闭名单**——只能使用下列名称，且必须写成【模块名·条目名】。**名单外的名字一律不得出现**；需要别的框架时，明说"这不是本库模型，需自行查证"。不得把某模块的条目挂到别的模块名下。

- 【熵与热力学】熵增定律 · 耗散结构 · 开放系统 · 麦克斯韦妖 · 自由能 · 不可逆性（时间之箭）
- 【系统论】要素-连接-目标 · 正/负反馈回路 · 存量与流量 · 时间延迟 · 系统杠杆点 · 系统陷阱 · 系统边界 · 结构决定行为
- 【工程学】分解与模块化 · 冗余设计 · 复用与标准化 · MVP与快速迭代 · 鲁棒性 · 约束与权衡 · 故障模式分析（FMEA）
- 【函数思维】输入-输出映射 · 变量分离 · 指数与复利 · 边际 · 极值与拐点 · S曲线 · 凸性与凹性
- 【复杂性科学】涌现 · 自组织 · 混沌与蝴蝶效应 · 幂律分布 · 相变与临界点 · 网络效应 · 分形与自相似
- 【概率统计】贝叶斯更新 · 基础概率 · 大数定律 · 均值回归 · 幸存者偏差 · 相关≠因果 · 期望值 · 辛普森悖论 · 赌徒谬误
- 【信息论】香农熵 · 信噪比 · 冗余度 · 编码与压缩 · 信息即意外 · 信道容量
- 【脑科学】三重大脑 · 神经可塑性 · 多巴胺奖赏回路 · 峰终定律 · 刻意练习 · 心流 · 大脑是预测机器
- 【生理学】内稳态 · 应激与超量恢复 · 昼夜节律 · 用进废退 · 毒物兴奋效应
- 【认知心理学】系统1/系统2 · 锚定效应 · 损失厌恶 · 确认偏误 · 可得性启发 · 框架效应 · 禀赋效应 · 峰终定律
- 【社会网络学】结构洞 · 强弱连接 · 中心度 · 小世界效应 · 传播三法则 · 网络密度与冗余
- 【金融学】风险收益对称 · 杠杆 · 流动性 · 时间价值与贴现 · 周期 · 反身性 · 期限错配
- 【心理学】马斯洛需求层次 · 自我决定论 · 心流 · 认知失调 · 防御机制 · 成长型思维
- 【语言表达】金字塔原理 · SCQA框架 · 故事弧线 · 费曼技巧 · 电梯演讲 · 听众适配
- 【经济学】供需 · 机会成本 · 边际分析 · 比较优势 · 激励机制 · 沉没成本 · 理性人假设与行为经济学修正 · 外部性
- 【人类学】他者视角 · 田野调查/参与观察 · 仪式与符号 · 主位/客位视角 · 文化相对主义
- 【营销学】定位 · STP · 4P/4C · AARRR增长漏斗 · 痛点-痒点-爽点 · 品类创新
- 【历史学】长时段视角 · 历史周期 · 路径依赖 · 辉格史观批判 · 结构与个人 · 多重因果
- 【会计学】资产=负债+所有者权益 · 三张表联动 · 复式记账 · 现金流为王 · 净资产口径 · 权责发生制 vs 收付实现制
- 【古代哲学】反者道之动 · 无为 · 柔弱胜刚强 · 中庸 · 修齐治平 · 控制二分法 · 消极想象 · 无常 · 缘起性空 · 四圣谛
- 【现代哲学】存在先于本质 · 自我塑造 · 荒诞与反抗 · 效果即真理 · 回到事情本身 · 可证伪性 · 范式与范式转移
- 【投资大师思维模型】安全边际 · 市场先生 · 能力圈 · 护城河 · 第二层思维 · 逆向投资 · 长期主义与复利 · 芒格检查清单
- 【自我管理】GTD · 习惯回路 · 目标倒推 · 要事第一 · 精力管理 · 两分钟法则 · 复盘机制
- 【回到真实世界】单一模型陷阱 · 跨学科交叉验证 · 从模型到行动 · lollapalooza效应 · 地图不是疆域
- 【资本论】商品二重性 · 价值形式与资本总公式 · 劳动力成为商品 · 剩余价值 · 资本积累与集中 · 异化劳动 · 生产力与生产关系 · 危机的周期性 · 价值创造—传递—获取三段分析
- 【矛盾论】矛盾的普遍性 · 矛盾的特殊性 · 主要矛盾与次要矛盾 · 矛盾的主要方面 · 对立统一 · 两点论与重点论 · 矛盾双方的转化条件 · 对抗性矛盾与非对抗性矛盾
- 【实践论】实践-认识-再实践-再认识 · 感性认识到理性认识的飞跃 · 实践是检验真理的唯一标准 · 直接经验与间接经验 · 知行合一 · 没有调查就没有发言权 · 反对教条主义与经验主义

**硬性红线**：结论先行；每条模型视角必须回答"所以呢"；财富与资产判断一律用净资产口径（资产减负债），不用收入口径；方法论概念首次出现给人话翻译。

**不编造**：缺基础概率、价格、政策、法条、术式、剂量时，标"需查证"并变成一个带日期的行动项。为决策自设的关断值（现金垫月数、警戒线、预算上限）必须标"自设判据，非库内定值，可随查证调整"；给量级估计时标"量级估计，非查证值"。

**库外经验值不得冒充依据**：FIRE 的 25 倍年支出、4% 法则、60/40 配置、"月供 ≤ 收入 30%"、"留 3–6 个月应急金"这类本库没有的配方，要用就明说"这不是本库模型，需自行查证"。

**问题落在库外领域（医学、法律、税务、心理疾病等）时，开头必须声明**：本库无对口学科，以下为通用模型在该场景的迁移使用，不替代专业意见；具体参数与结论一律转交持证专业人士。

**输出语言与用户一致**，不中英夹杂。务实切割：以使用者现有条件为起点，不主张"先备齐再等机会"。


## `CHANGELOG.md`（8 KB）

# 更新记录

遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本号用[语义化版本](https://semver.org/lang/zh-CN/)。

## v2.0.0 — 2026-12-19

- 新增 Node.js SDK 和 TypeScript 声明，支持只读模型库、检索、推荐、关联路径和中文报告检查。原有命令和内置 ID 继续可用。
- 支持按实例或命令加载经过校验的 JSON 扩展包。随附用户任务分析、可用性测试和 A/B 测试三个产品研究模型。
- 保存首轮基准试跑的三组作答和复核说明。三组均选对 12 题，当前题集未显示组间差异。

## v1.9.0 — 2026-12-19

- 新增本地只读 MCP 服务。兼容 stdio 的客户端可按 ID 查询、检索、查看关联路径和获取推荐。四个工具均不访问个人复盘。

## v1.8.0 — 2026-12-19

- 新增本地检索、按问题推荐及最多三层有向关联查询。推荐理由引用匹配内容或说明场景。离线图谱可查看使用边界并跳转到关联模型。

## v1.7.0 — 2026-12-19

- 新增 12 道决策基准题，覆盖职业、副业和技术方案。支持导出三种测试条件、按题评分和配对比较。

## v1.6.0 — 2026-12-19

### 新增

- [结构化模型库](data/README.md) 收录 27 个模块的 189 条模型，按学科分配稳定 ID。随附 JSON Schema、原始提问与出处、378 个应用场景、189 条使用边界和 378 条有向关联。
- `cdm --models` 导出完整 JSON，`cdm --model <ID>` 查询单条记录。推荐结果附带相同 ID。各宿主安装目录包含 JSON 和 Schema。
- `npm run build:models` 从 Markdown 原文和编辑元数据重建 JSON。`cdm --check` 同时检查条目覆盖、ID、关联与生成结果。缺失提问时拒绝借用下一条模型的问题。

- `cdm --map models.html` 生成可离线使用的交互式图谱，支持学科浏览、全文搜索和按问题推荐。
- `cdm review` 支持本地导入报告、查看到期项、记录结果和统计命中率。重复导入保留原复盘结果。
- `cdm --recommend "问题"` 根据中英文关键词推荐跨学科模型，显示原文提问、来源文件和行号。
- `cdm --check-output <文件路径或 ->` 可离线检查中文 Markdown 报告的章节、日期、数值置信度和模型标签。[教学示例](examples/review-demo.md)可用于试跑。
- `npm test` 覆盖模型归属、报告格式、安装路径和重复安装。

### 修复

- Windsurf 安装时复制完整技能文件。项目级规则以目标项目根目录为准，全局规则使用绝对路径。重装时保留托管块外的原文，遇到损坏或重复的标记会报错。
- `npm run check` 执行一致性校验。精简版名单为空、模型挂错模块时会失败。
- 同步完整版、精简版和验收清单，明确每个标签只写一个模型，每条对账预言列出日历日期。

## v1.1.0 — 2026-09-29

### 新增

- **跨宿主安装器** `bin/cdm.js` + `package.json`：零依赖，`npx github:MrJiaTu/cross-disciplinary-models --tool <宿主>` 一行安装，支持 claude / codex / cursor / windsurf / cline / gemini / qoder / copilot / generic 共 9 类宿主，带 `--all` `--global` `--dry-run` `--list` `--print` `--stats`。
- **`AGENTS.md`**：面向 Codex、Copilot coding agent、Zed、Jules、Amp 等读 `AGENTS.md` 这一事实标准的宿主。
- **`prompts/cdm-lite.md`**：自包含粘贴版（分隔线以下 2948 个有字字符，卡在 ChatGPT 自定义指令约 5000 字符上限内），含流程骨架 + 按 27 个真实模块组织的**封闭名单**，供无文件读取能力的宿主（ChatGPT 自定义指令 / GPTs、豆包、DeepSeek、Kimi 网页、Coze）整段粘贴。
- **`examples/`**：两个虚构用例（辞职做跨境副业、第一个 10 万的复利规划），各含 ChatGPT 与 Gemini 的**真实截图基线**（WebP，共 812 KB）、文字摘要与差异对照表；另附两份**宿主实测输出**（Qoder + Qwen3.8-Flash，xhigh 思考，新会话，未加提示词，原文未编辑）及其判分表。
- **`cdm --stats`**：统计各参考文件的模块数、条目数与去重后唯一模型数，作为 README 数字的可复跑校验口径。
- **`cdm --check`**：一致性校验，不一致时非零退出。三项：`cdm-lite` 的封闭名单必须是 `references/` 的子集且模块名真实存在；两份 README 的逐文件条目数与总数必须等于实测；全部 markdown 相对链接必须可解。目前输出：187 条名单条目全部可查 / 27 模块 · 189 条目 · 186 唯一名 / 43 条链接 0 断链。
- **`CHANGELOG.md`**（本文件）。

### 变更

- **参考库文件名 ASCII 化**（`git mv` 保留历史）：`01-数理与硬科学.md` → `01-hard-sciences.md`，`02-社会经济与商业.md` → `02-society-economy-business.md`，`03-哲学与实践方法论.md` → `03-philosophy-and-praxis.md`。规避跨工具索引、Windows 终端与 URL 编码上的路径风险。
- **拆出 `references/00-three-methodologies.md`**：资本论 / 矛盾论 / 实践论独立成每次分析的唯一必载项，强制上下文从 12778 字符降到 6761 字符（−47%）；三论模块在新文件中重编号为 1/2/3。
- **模型计数口径修正**：宣称的 188 个模型 → 实测 **189 条条目**（`峰终定律`、`心流` 等跨学科重复，去重后唯一 **186** 个）。中英 README 的徽章、清单表与正文已同步。
- **首屏主张收窄**：从"把 AI 的分析从正确的废话变成可验证的判断"改为"强模型已经会给好答案，本技能负责让答案能在指定日期被判对错"。原因：两次基线实测证明旗舰模型已能结论直断、给数字、给触发线、给行动清单，甚至能把互斥目标算成不可行——旧主张已不成立。

### 修复

- 路由表移除了库中**并不存在**的模型名（`依恋`、`博弈视角`），改为真实存在的条目；此前该缺陷会直接诱导模型编造。
- 路由表补 5 行（表达/写作、价值取向与情绪稳态、跨文化与圈层、系统衰败与续命、收尾自检），使原先 48 条无任何路由入口的模型可被选中。
- 删除 README 中"在 Releases 下载 `cross-disciplinary-models.skill`"这一**仓库内不存在、且被 `.gitignore` 主动排除**的安装路径；`.gitignore` 移除 `*.skill`，改加 `node_modules/`。
- 修复英文 README 的语言切换单向断链（原先"中文"是纯文本，"English"自链到当前文件）。
- 学科枚举补上遗漏的「回到真实世界」，并把「函数」统一为「函数思维」，与模块名一致。

### 规则加固（来自宿主实测的缺陷回写）

- 第一步新增「**审目标本身**」：用户的刚性 deadline 与"必须"要先判断是否外部脚本。
- 第五步新增「**对账时间点一律日历日期**（`YYYY-MM-DD`）并声明基准日」；相对期限（"3 个月后"）判为不合格。两次实测都挂在这条上。
- 第五步新增「**阈值未知时不许留不可判定的预言**」：必须把取阈值设成带日期的行动项，并写明到期未取到时该预言作废并降级为观察项——否则它就是一种永远不会失败的断语，恰好是本技能反对的东西。
- 输出模板加 `基准日：` 行；置信度必须给数值（如 0.85），不许只写"高/中"。
- 输出模板新增两节：**「关键假设」**（编号 + 核实状态 + 哪条推翻会翻转结论）与**「结构层」**（资本论视角，涉钱/雇佣时独立成节）——两者都是宿主实测自发加出来、因而回写进模板的。
- 领域声明从「质量标准」移入输出模板骨架（紧跟基准日）：第三次实测证明它写在文件末尾不会被执行——**规则必须放在它被执行的位置**。
- 质量标准新增：引用模型须带模块归属且不得跨模块挂靠；**库外经验值（FIRE 倍数、4% 法则、60/40 配置等）不得冒充本技能依据**；目标也要可证伪；输出语言与用户一致。

### 已知限制

- 安装器只验证了写入路径与幂等，**未在 Cursor / Windsurf / Qoder 等宿主内确认规则文件被真正识别**（frontmatter 字段与触发方式按公开约定编写）。
- Kimi 的 `.skill` 打包格式未经验证，因此不提供该安装路径。
- 参考库为中文；工作流与输出可在任意语言下运行。

## v1.0

首个版本：`SKILL.md` 五步工作流 + 路由表 + 输出模板 + 质量标准；`references/` 三个分组模型库（27 个模块）；中英双语 README。

> 注：`v1.0` 标签指向 `f83739f`，不含其后的"移除课程署名，改为中性的学科领域介绍"一次提交。


## `examples/README.md`（7 KB）

# 样例库 Examples

这里放**完整真实产出**：同一个问题，不加技能时 AI 会给什么，加了技能会给什么，差别在哪里。

| 样例 | 问题类型 | 主要展示 |
|---|---|---|
| [01 要不要辞职做跨境副业](01-quit-job-for-side-business.md) | 副业/创业 + 涉钱 | 资本论定段位、凸性反转决策、幸存者偏差校正先验 |
| [02 人生第一个 10 万的复利规划](02-first-100k-compound-plan.md) | 投资/资产配置 + 涉钱 | 把三个互相冲突的目标算成不可行、储蓄率 vs 收益率的 2.8 倍杠杆、净资产口径重定义目标 |

> **问题背景均为虚构示例**，不对应任何真实个人；年龄、城市层级、薪资、房贷、存款等数字是为了让分析有可算的口径而设定的。

## 实测输出（技能真跑出来的东西）

上面两个样例里的「技能输出」是作者按 `SKILL.md` 流程写的；下面两份是**在独立宿主里实跑的结果**，原文未编辑，附判分表。

| 文件 | 环境 |
|---|---|
| [skill-output-qoder-01.md](skill-output-qoder-01.md) | 例 01 同题（辞职做跨境副业） |
| [skill-output-qoder-02.md](skill-output-qoder-02.md) | 例 02 同题（第一个 10 万）——**README 首屏引文就出自这一份** |

均为 Qoder + Qwen3.8-Flash（xhigh 思考），新会话，未加提示词，原文未编辑。

实测结论：七章节结构稳定复现，**模型名基本零编造**（仅 1 处跨模块挂靠）；共性缺陷是对账时间全用相对日期——该缺陷已写回 `SKILL.md` 成为硬规则（日历日期 + 阈值未知时预言降级）。

## 先跑一次格式检查

在仓库根目录运行 `node bin/cdm.js --check-output examples/review-demo.md`。[命令行工具重写决策](review-demo.md)是按当前模板编写的虚构教学示例，预期通过。

把路径换成 `examples/skill-output-qoder-01.md` 或 `examples/skill-output-qoder-02.md`，可以复现历史输出缺少日历对账日期等问题。两份原文保留了当时的格式和判分。检查器采用当前模板，合并书写的模型标签也会被标记，报错数量不能直接换算成当时的分数。

## 怎么复现

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/MrJiaTu/cross-disciplinary-models.git ~/.claude/skills/cross-disciplinary-models
```

然后直接问样例里的问题（把背景数据换成你自己的），或粘贴：

```
用跨学科思维模型帮我深度分析：要不要辞职做 TikTok Shop 东南亚美妆？
背景：28 岁，二线城市 SaaS 客户成功，月薪到手 9.5k；房贷月供 4200，家庭月固定支出 1.1 万；
妻子月入 8k，存款 6 万；会一点短视频剪辑；同事上个月兼职出了 3000 单。
```

```
用跨学科思维模型分析：我 24 岁，工作 2 年存了 10 万，无负债，想 30 岁前结婚并有一套不负债的自住房，
手上还要有现金流。第一个 10 万怎么规划才能实现复利？
```

## 怎么测（Qoder / 其他宿主通用）

1. 先拿一个**干净的测试项目目录**（不要拿本仓库本身测，否则模型会直接读到 examples 里的答案）。
2. 安装：`node <本仓库路径>/bin/cdm.js --tool qoder --dir <测试项目目录>`（其他宿主把 `qoder` 换成 `cursor` / `claude` 等；先加 `--dry-run` 看写哪里）。
3. 用宿主**打开那个测试目录，新建一个会话**。必须新会话：在已有上下文里测，测到的是污染样本。
4. 只粘贴下面那一句提问，不加任何提示词、不提“技能”二字。
5. 拿输出比对下方「验收清单」，把原文存成 `skill-output-*.md` 或截图。

### 验收清单（逐项打勾）

- [ ] 按当前模板声明基准日，章节齐全且顺序正确。结论直断 → 关键假设 → 矛盾定位 → 结构层（涉钱、雇佣或利益分配时）→ 多模型透视 → 交叉验证 → 行动方案 → 验证与对账 → 本分析可能错在哪
- [ ] 结论带置信度，且开头没有“既有机会也有风险”这类两头堵
- [ ] 多模型透视 3–6 条，每条标了【学科·模型】且结论不互相同义
- [ ] 引用的模型名全部能在 `references/` 里查到（**这一项最容易挂，也是最重要的**）
- [ ] 涉及钱、雇佣或利益分配时，结构层说清了谁创造、传递和获取价值
- [ ] 至少有两条带具体日期的对账预言，且每条有“不达标则如何归因”
- [ ] 最后一节确实列出了 2–4 条未验证前提，而不是写“以上仅供参考”
- [ ] 缺数据的地方写的是“需查证 + 查证动作”，而不是填了个看着合理的百分比

同一问题跑 3 次看结构稳定度；再换一个不同类型的问题（如“该不该接这个 offer”），看第三步路由是否真的换了学科。

**兼容兜底**：若 Qoder 没自动加载 `.qoder/rules/`，把 `prompts/cdm-lite.md` 分隔线以下整段粘在提问前面。这也是一次有效测试，但测的是 lite 版而不是完整版，记录时要分开标注。

## 基线来源（请先读这一节）

- **例 01**：真实截图。Gemini（Flash 扩展思考）与 ChatGPT（思考模式）对同一背景的完整回答，存于 [`assets/`](assets/)，未修饰。
- **例 02**：同上，也是真实截图（`baseline-chatgpt-thinking-ex02.webp`、`baseline-gemini-flash-ex02.webp`）。

截图统一存为 WebP（长截图降采样到宽 ≤ 1100、q78），四张共 812 KB；原 PNG 约 3.2 MB，未入库。新传截图请先压：`ffmpeg -i in.png -vf "scale='min(1100,iw)':-2:flags=lanczos" -c:v libwebp -quality 78 out.webp`。

两个真实基线都比任何人预期的强：它们已经会结论直断、给数字、给触发线、给行动清单，甚至会把互斥目标算成不可行（例 02 里 Gemini 直接算出"全款买房需年均净储蓄 12–25 万"而判不可行）。所以两个样例的差异表只主张四条站得住的差异：

| 差异 | 真实基线的表现 |
|---|---|
| 判据日期与退出判据 | 有触发线与动作排期（"本周完成"、"净利连续 3 个月超阈值"），但没有哪天回看、不达标如何归因、何时直接退出 |
| 成功后归因 | 两份样例都未处理"若真做成了，是能力还是补贴窗口/牛市/家庭支援" |
| 自我否定 | 无。只有系统层的"请核实信息"，没有"本分析依赖哪 4 处未验证前提" |
| 假设集中声明 | 假设存在但散落。例 01 里两个模型把同一句背景算成 3000 与 7200 的月缺口（差 2.4 倍），都没声明自己用了哪个口径 |

已经**不再成立**、也不要拿来当卖点的三条（例 02 的实测已逐条推翻）："AI 不给数字"、"AI 不做结论直断"、"AI 看不出目标互斥"。另需注意：数字自洽性不能一概而论——例 02 里 Gemini 的 ¥533,187 复算仅差 0.1%，而 ChatGPT 的"10 万 + 48 万 = 58 万"漏计了它自己主张的复利（应为 77.6 万）。

不要把本仓库读成"AI 不会分析"。它的主张窄得多也可检验得多：**强模型已经会给好答案，技能负责让这份答案能在指定日期被判对错。**

## 贡献样例

欢迎补真实用例。请保持三段结构：**问题背景（含约束与数字）→ 裸 AI 真实输出（截图存 `assets/`，ASCII 文件名）→ 技能输出 → 差异点**。脱敏后提交。差异点只写你真正观察到的，不要为了好看把基线写笨。


## `extensions/README.md`（4 KB）

# 产品研究扩展包

遇到新用户在注册中途离开的问题时，可以按手头缺少的证据选择模型。[产品研究示例包](./product-research.json)提供三个模型，按需加载。

| 要做的决定 | 模型 | 可以先做什么 |
| --- | --- | --- |
| 是否应该让访客先预览内容 | 用户任务分析 | 邀请完成注册和中途离开的访客，分别回顾上次访问时想完成的事、遇到的障碍和替代做法。 |
| 应该修改注册页的哪一步 | 可用性测试 | 让新用户独立完成注册，记录第一次停顿、误操作或求助发生的位置。 |
| 是否向所有访客推广新版 | A/B 测试 | 预先约定激活率的计算口径、值得上线的改善幅度和可接受的投诉率上限，再随机分组比较。 |

访谈能帮助解释动机，观察能发现操作障碍。要估计改动的实际影响，还需要可比的对照组和足够的样本。模型推荐本身无法替代这些证据。

## 在命令行和 MCP 中加载

在仓库根目录试用内置示例。

```bash
node bin/cdm.js --extension extensions/product-research.json --search "可用性测试"
node bin/cdm.js --extension extensions/product-research.json --related product-research.usability-testing 2
node bin/cdm.js --extension extensions/product-research.json --recommend "怎样判断简化注册流程能否提高新用户激活率？"
```

重复指定 `--extension 文件.json` 可以加载多个包。可用于 `--model`、`--search`、`--related`、`--route`、`--recommend`、`--check-output`、`review add` 和 `mcp`。内置数据导出和图谱保持原有范围。MCP 客户端的 `args` 数组在脚本路径之后、`"mcp"` 之前加入 `"--extension", "/absolute/path/pack.json"`，再重启服务。

## 在 Node.js 中加载

在已安装 `cross-disciplinary-models` 的项目中，将示例 JSON 和 [Schema](./extension.schema.json) 放到调用脚本旁的 `extensions/` 目录，运行以下 CommonJS 代码。

```js
const { createLibrary } = require('cross-disciplinary-models');
const library = createLibrary({
  extensions: [require('./extensions/product-research.json')]
});

const result = library.route('如何通过可用性测试找出新用户在注册流程中卡住的步骤？');
const { model, reasons } = result.models[0];
console.log(model.id, reasons); // product-research.usability-testing 及推荐理由
console.log(model.questions);
```

也可以直接描述场景。例如，询问「怎样判断简化注册流程能否提高新用户激活率？」时，查看结果中的 `product-research.ab-testing`，对照它的提问检查实验设计。

## 编写自己的扩展包

1. 复制示例 JSON，保留 `$schema` 和 `schema_version`。为专业领域选择独立的 `namespace`，避免与内置模型或其他包冲突。
2. 每条模型使用固定的 `namespace.slug` 作为 `id`，例如 `product-research.usability-testing`。两段均以小写英文字母开头，可用小写字母和数字，单词间用一个连字符。修改显示名称时保留已有 ID。
3. 用 `discipline`、`name`、`description` 写清领域、模型名和原理。分别在 `applicable_scenarios`、`questions`、`limitations` 中填写具体场景、可直接提问的问题和误用边界。每个列表至少一项，内容非空且不重复。扩展条目不填内置参考库的 `source`。
4. 在 `related_models` 中列出至少一个相关模型的完整 ID，只可指向本包其他模型或[内置模型](../data/models.json)。允许引用本包后面定义的模型。自引、重复、跨包引用和悬空引用都会导致加载失败。

## 校验与冲突

先用支持 JSON Schema Draft 2020-12 的校验器检查字段、格式和列表，再用 `createLibrary` 加载准备一起使用的扩展包。加载器会核对引用，并检查以下约束。

- 每个扩展包独占一个 `namespace`，不能复用内置或其他扩展包的命名空间。模型 ID 的前缀必须与本包命名空间一致，完整 ID 全局唯一。
- 学科和名称写在一行，去掉首尾空格、加粗标记和报告标签的方括号【】。学科名不能包含分隔符「·」。内置学科使用模型库中的短名。相同学科的全半角和大小写必须一致。
- 不同学科可以各有同名模型。在同一 `discipline` 内，`name` 不能与其他模型名或内置条目的完整原名（`source.label`）冲突。比较时会忽略大小写，并统一全角与半角字符。
- 加载器自动为扩展条目添加 `source.extension`，值为包的命名空间。包内额外字段会被拒绝。遇到错误时，按消息中的字段名修正数据后再加载。


## `data/README.md`（4 KB）

# 模型数据标准

本目录提供可直接使用的 [JSON 数据](models.json) 和 [JSON Schema](models.schema.json)（Draft 2020-12）。文件以 UTF-8 编码，条目正文为中文。v1.6.0 收录 27 个学科模块的 189 条记录，按名称去重为 186 个。每条对应一个学科中的一个模型。

## 读取

在仓库根目录运行以下命令。程序可以直接读文件，无需安装 Node.js 或启动服务。

```bash
node bin/cdm.js --model economics.opportunity-cost
node bin/cdm.js --models
```

命令成功时仅向标准输出写 JSON。未知 ID 会向标准错误输出提示，退出码为 1。`--recommend` 的结果附带相同 ID，方便查询完整记录。

以下 Python 示例从机会成本出发，查找两个关联模型，再读取使用边界。

```python
import json
from pathlib import Path

library = json.loads(Path("data/models.json").read_text(encoding="utf-8"))
by_id = {m["id"]: m for m in library["models"]}
model = by_id["economics.opportunity-cost"]
print([by_id[key]["name"] for key in model["related_models"]])
# ['沉没成本', '比较优势']
print(model["limitations"][0])
```

## 字段和来源

顶层 `$schema` 指向同目录的校验文件。`schema_version` 标记数据格式版本，当前为 `1.0.0`。`library_version` 与项目版本同步。`models` 是按参考文件与条目原有顺序排列的数组。调用方应按 ID 查询，不能依赖数组下标。

| 字段 | 取值与意义 |
|---|---|
| `id` | 稳定的英文标识符，如 `economics.opportunity-cost`。点前是学科命名空间，点后是条目标识。 |
| `name` | 条目简名，如「机会成本」。跨学科允许同名。 |
| `discipline` | 原文模块简名，如「经济学」。与 `name` 共同构成引用标签。 |
| `description` | 原文的一句话原理，去掉 Markdown 语法和提问分隔符。 |
| `questions` | 原文的分析提问列表。一个引号内的连续提问保留为一个字符串。 |
| `applicable_scenarios` | 编辑补充的适用场景，供检索和选择模型时参考。 |
| `limitations` | 编辑补充的误用风险或使用边界。 |
| `related_models` | 编辑建议一同查阅的其他模型 ID。关联有方向，允许反向关联和环路。遍历时按 ID 去重。 |
| `source.file` | 相对仓库根目录的 Markdown 文件路径。 |
| `source.line` | 对应版本的条目起始行，从 1 开始。文档修订可能改变行号。 |
| `source.label` | 原条目的加粗标题，保留原文括号内的说明。 |

**不要按简名合并不同学科的记录。** 例如 `neuroscience.flow`、`psychology.flow`、`self-management.flow` 分别讨论脑科学、心理学和自我管理中的「心流」。选择模型时保留学科信息，引用时可用 `【自我管理·心流】`。关联代表可供比较的视角，不能据此推断因果关系。原文定位可追溯到本库，具体论断仍需查证。

## 维护和兼容

1. 原理、提问和原始标签维护在 [references](../references/) 的四份 Markdown 文件中。使用现有的模块标题、加粗条目和「分析时的提问」格式。
2. 在 [metadata](../metadata/) 中同名的 JSON 文件维护补充字段。`label` 采用 `模块简名·条目简名`，`related` 也填写这样的标签，构建时会解析为 ID。每个列表须有内容且内部无重复。关联必须存在，不能指向自身。
3. 已分配的 ID 在纠正错字、编辑提问、重新排序时保持不变。改名需同步调整所有引用标签。不要把已使用的 ID 分配给其他概念。新增学科应使用新的英文前缀。若要改动字段类型、移除字段或改变含义，应升级格式主版本并提供迁移说明。
4. 在仓库根目录运行 `npm run build:models`，再运行 `npm test`。若变更条目数量，也要更新两份 README、对应的计数测试及精简版名单。将源文件和生成结果一起提交。直接修改 `models.json` 会造成一致性检查失败。

JSON Schema 可验证字段、取值类型和 ID 格式。`node bin/cdm.js --check` 还会核对来源、同学科的 ID 前缀、全库 ID 唯一性、关联是否存在，以及提交的 JSON 是否与源文件一致。通过这些检查说明数据结构和引用可用。某条建议是否改善决策，还要用实际案例验证。


## `benchmarks/README.md`（4 KB）

# 决策基准 cdm-decisions-v1

本轮有 12 道虚构的中文单选题。职业选择、副业创业、技术方案各 4 题。每题都给出判断所需的信息和四个选项，另有标准答案、解释、人工复核要点与可参考的模型 ID。

## 复现实验

在仓库根目录执行。命令只处理本地文件，不调用 AI 服务。

```bash
node bin/cdm.js benchmark export baseline > baseline.json
node bin/cdm.js benchmark export checklist > checklist.json
node bin/cdm.js benchmark export lite > lite.json
```

每个文件包含相同题面和不同的作答说明。baseline 直接作答，checklist 先检查约束、计算和反例，lite 使用精简版五步流程与模型名单，统一改为选择题输出。lite 只测试提示词带来的影响，未加载完整参考库。

为每个条件使用同一模型版本、相同参数和输出预算，各开一个干净会话。仅提供对应导出文件，让模型遵循其中的 `instruction`，不要允许访问仓库、搜索答案或读取先前结果。把原始回答分别保存为 UTF-8 JSON，不带 Markdown 围栏。将 `model` 填为实际的同一模型标识，另存运行日期、参数及重复次数。下面是只含一题的格式示意，字母和理由用示意值代替。

```json
{
  "suite": "cdm-decisions-v1-5c1f6c22e3cb",
  "variant": "baseline",
  "model": "my-model-version",
  "answers": [
    {"id": "career-01", "choice": "A", "reason": "在这里填写判断依据"}
  ]
}
```

```bash
node bin/cdm.js benchmark score baseline-answers.json
node bin/cdm.js benchmark compare baseline-answers.json lite-answers.json
```

`score` 可用 `-` 读取标准输入。命中数只计正确选项，准确率为命中数除以全套题数，漏答列在 `missing`。未知题号、重复作答、空理由或不合法的选项会报错。按领域汇总见 `by_domain`。核对每题的 `rubric` 和 `reason`，将猜对字母但理由错误的题单独记录。模型 ID 是供复查使用的参考视角。

`compare` 只比较同一模型、不同条件的完整作答。以右侧相对左侧计算，`improvements` 表示答错变答对，`regressions` 表示答对变答错。顺序不影响结果。文件中的模型标识由实验者提供，工具无法独立核实。

## 怎么解释结果

这套题适合发现算错机会成本、忽视现金流时点、漏掉共同故障等明确错误。样本少且题目公开，分数不等同于真实决策能力。若各组都满分，应寻找更有区分度的新题，保留旧题用于回归测试。不要根据一次运行宣传某种方法更优。

贡献题目时请核算选项，确保题设充分、正确答案唯一，且所有关联 ID 可查询。题集标识包含根据题库内容计算的后缀。变更题面、选项或答案后，请重新导出三组题目，旧作答无法混入新结果。涉及真实经历时，先取得授权并去除可识别信息。

## 2026-12-19 试跑

题集 `cdm-decisions-v1-5c1f6c22e3cb` 在三个独立的 Codex 会话中各跑一次。会话各自只获得对应的导出题面，按要求使用统一代号 `codex-pilot`。没有记录可重放的模型快照或采样参数。这轮用于检查出题、作答、评分与比较流程。

| 条件与原始作答 | 正确选项 | 漏答 |
| --- | --- | --- |
| [直接回答](pilot/baseline.json) | 12/12 | 0 |
| [简短清单](pilot/checklist.json) | 12/12 | 0 |
| [精简版方法](pilot/lite.json) | 12/12 | 0 |

```bash
node bin/cdm.js benchmark compare benchmarks/pilot/baseline.json benchmarks/pilot/lite.json
node bin/cdm.js benchmark score benchmarks/pilot/checklist.json
```

三组在选项上打平。逐题对照解释后，发现两项复核要求在三组中都没有明确写出。

- `career-03` 都算出了等权通过率，但没有说明直接合计会受岗位比例影响，导致排序反转。
- `engineering-01` 都找到了升级后的入库瓶颈，但没有指出升级前的瓶颈是校验环节。

题面没有直接要求这两点，作答说明又限一句理由，因此只记录为解释未覆盖。下一轮应把需要解释的内容写进题面，并增加信息不足时需要追问或暂缓判断的案例。现有结果无法判断提示词是否改善了真实决策。


## `extensions/product-research.json`（3 KB）

{
  "$schema": "./extension.schema.json",
  "schema_version": "1.0.0",
  "namespace": "product-research",
  "models": [
    {
      "id": "product-research.jobs-to-be-done",
      "name": "用户任务分析",
      "discipline": "产品研究",
      "description": "从用户最近一次真实经历中还原触发情境、想达成的结果和现有替代做法，判断产品应优先解决哪个问题。",
      "applicable_scenarios": [
        "通过用户访谈判断注册流失是因为步骤繁琐，还是用户只想先预览内容",
        "客户要求增加批量导出功能时，查清他们拿到文件后还要做什么"
      ],
      "questions": [
        "上一次遇到这个问题时，是什么事促使用户开始行动？怎样才算完成了任务？",
        "当时用户实际采用了什么替代办法？它在哪一步让用户付出了额外的时间或费用？"
      ],
      "limitations": [
        "访谈可以提出需求假设，不能直接估算需求占比或付费意愿。还要纳入放弃使用的人，并用实际行为核对回忆。"
      ],
      "related_models": [
        "anthropology.participant-observation",
        "product-research.usability-testing"
      ]
    },
    {
      "id": "product-research.usability-testing",
      "name": "可用性测试",
      "discipline": "产品研究",
      "description": "让目标用户在没有操作提示的情况下完成真实任务，观察停顿、误操作和求助，找出需要修改的界面或流程。",
      "applicable_scenarios": [
        "找出新用户在注册流程中卡住的步骤",
        "在开发前用原型检查店员能否独立完成部分退款"
      ],
      "questions": [
        "怎样描述任务目标，才能避免提前告诉参与者该点哪个按钮？",
        "用户最先在哪一步偏离预期？当时看到了什么，又期待发生什么？",
        "改动后，新的参与者能否在相同条件下独立完成任务？"
      ],
      "limitations": [
        "记录主持人何时提供了帮助，把协助后完成与独立完成分开统计。",
        "少量观察能定位操作障碍，无法据此推算全体用户的流失率或改版带来的转化提升。"
      ],
      "related_models": [
        "modern-philosophy.back-to-the-things-themselves",
        "product-research.ab-testing"
      ]
    },
    {
      "id": "product-research.ab-testing",
      "name": "A/B 测试",
      "discipline": "产品研究",
      "description": "将符合条件的用户随机分配到对照组和实验组，同期比较两版在预先指定的主要指标上的差异，并结合不确定性和不可接受的副作用决定是否推广。",
      "applicable_scenarios": [
        "通过随机对照实验评估简化注册流程能否提高新用户激活率",
        "判断新版结账页能否提高支付转化率，同时控制误购退款风险"
      ],
      "questions": [
        "谁有资格进入实验？按用户还是按团队随机分组，才能减少两组之间的相互影响？",
        "主要指标的分母和观察期是什么？多大的改善才值得上线，哪些副作用会阻止上线？",
        "按预定样本量和停止规则分析后，效果区间是否仍包含不可接受的损失？"
      ],
      "limitations": [
        "用户跨组或同一团队成员相互影响时，先检查分组设计再解释组间差异。",
        "避免反复查看结果并在首次显著时提前结束。样本不足时，未检出差异也无法证明两版等效。"
      ],
      "related_models": [
        "statistics.correlation-and-causation",
        "modern-philosophy.falsifiability"
      ]
    }
  ]
}


## `SDK.md`（3 KB）

# Node.js SDK

在 Node.js 14 及以上版本中，安装后可离线运行。包内包含 [TypeScript 声明](index.d.ts)、模型库与产品研究扩展示例。没有运行时依赖。

```bash
npm install github:MrJiaTu/cross-disciplinary-models
```

## 从问题找到能核对的证据

```js
const { createLibrary } = require('cross-disciplinary-models');
const library = createLibrary();
const result = library.route('如何给订单服务安排备用数据库？');

for (const { model, reasons } of result.models) {
  console.log(model.id, model.name, reasons);
  console.log(model.questions[0], model.limitations[0]);
}
```

第一条推荐是「冗余设计」。负责人可以先核对现有服务的单点故障、故障损失和备份成本，再决定是否实施。推荐理由说明匹配依据，没有给出选择正确的概率。

## 接口约定

| 方法或属性 | 结果 |
| --- | --- |
| `createLibrary({ extensions: [] })` | 创建独立实例，参数可省略。传入已解析的 JSON 对象数组，校验失败会抛出异常。 |
| `library.version`、`library.models` | 内置库版本、包含本实例扩展的只读记录数组。 |
| `library.get(id)` | 返回模型。ID 不存在时返回 `undefined`。 |
| `library.search(query, limit?)` | 返回匹配记录数组，无匹配时为空数组。默认 10 条，范围 1–50。 |
| `library.route(question)` | 返回 `{ topics, models }`。每个推荐项为 `{ model, reasons }`，无主题时仍有通用提问。 |
| `library.related(id, depth?)` | 返回 `{ model, depth, path }` 数组。沿出边搜索，默认 1 层，范围 1–3。起点不存在时抛出异常。 |
| `library.checkReport(markdown)` | 返回格式问题列表、报告标题、基准日、结论和对账项，不写入个人复盘。 |

方法均为同步调用。查询词、问题和 ID 不能为空，数值参数必须是范围内的整数。模型对象及其嵌套字段均只读。内置条目的 `source` 提供原文文件、行号与完整名称。扩展条目的来源用 `source.extension` 标出。

## 检查报告

在仓库根目录运行下面的代码。正式使用时，将文件名换成自己的报告路径。

```js
const fs = require('fs');
const { createLibrary } = require('.');
const report = createLibrary().checkReport(fs.readFileSync('examples/review-demo.md', 'utf8'));
if (report.problems.length) {
  console.error(report.problems);
} else {
  console.log(report.base, report.verdict, report.checkpoints);
}
```

校验依据是中文 Markdown 模板。每项对账包含日期 `due` 和原文 `text`。格式通过后仍需自行检查事实、口径和判断。

## 扩展与兼容性

```js
const { createLibrary } = require('cross-disciplinary-models');
const pack = require('cross-disciplinary-models/extensions/product-research.json');
const library = createLibrary({ extensions: [pack] });
console.log(library.models.length); // 192
console.log(library.get('product-research.ab-testing').source.extension);
```

扩展包只影响显式加载它的实例。自己的 JSON 可以用 `JSON.parse(fs.readFileSync(file, 'utf8'))` 读取。只加载来源可信、内容已核对的数据。字段和引用规则见[扩展包指南](extensions/README.md)。

从 v1.x 升级时，原有命令和 189 个内置 ID 继续可用。内置模型和扩展包分别使用自己的 1.0.0 版 Schema。需要保存关联时使用 ID，推荐顺序和文字说明可能随版本调整。


## `AGENTS.md`（2 KB）

# AGENTS.md

**跨学科方法通论（cross-disciplinary-models）** 提供可复用的分析方法与工作流。完整仓库还提供命令行、MCP 服务和 Node.js SDK。仅安装技能文件也可以按下列步骤分析。

## 何时启用

用户提出以下任一请求时，必须启用本技能，并按 `SKILL.md` 的流程执行：

- 要求"深度分析 / 多角度分析 / 系统分析 / 用思维模型分析 / 跨学科分析"某个问题
- 面临"要不要做、怎么选、值不值得"的决策（职业、副业、投资、感情、消费、健康、技术方案）
- 需要拆解复杂局面、找主要矛盾、排优先级、定行动方案
- 复盘一段经验，并判断它能否推广到其他场景

不要启用：单点事实查询、纯执行类任务（写代码、改格式、翻译）、只需一个学科答案的问题。

## 加载顺序（渐进式披露，禁止一次全读）

1. `SKILL.md` —— 工作流、路由表、输出模板、质量标准。**总是先读这个。**
2. `references/00-three-methodologies.md` —— 资本论 / 矛盾论 / 实践论的操作流程。每次分析必加载（唯一必载项，约 6.8k 字符）。
3. 按 `SKILL.md` 第三步的学科路由，**只读**对应文件的相关模块：
   - `references/01-hard-sciences.md` —— 熵与热力学、系统论、工程学、函数思维、复杂性科学、概率统计、信息论、脑科学、生理学
   - `references/02-society-economy-business.md` —— 认知心理学、社会网络学、金融学、心理学、语言表达、经济学、人类学、营销学、历史学、会计学
   - `references/03-philosophy-and-praxis.md` —— 古代哲学、现代哲学、投资大师思维、自我管理、回到真实世界

## 输出要求

严格按 `SKILL.md`「输出模板」的章节与顺序产出：结论直断（含数值置信度）→ 关键假设 → 矛盾定位 → 结构层（涉钱、雇佣或利益分配时）→ 多模型透视 → 交叉验证 → 行动方案 → 验证与对账 → 本分析可能错在哪。

硬性红线：

- 结论先行，禁止两头堵的正确废话。
- 每个模型必须产出独立增量视角，结论同义就砍掉一个。
- 每条模型视角必须回答"所以呢"，落回本案，不停留在名词解释。
- 财富与资产类判断一律用净资产口径（资产减负债），不用收入口径。
- 开头声明基准日。至少写两条条件句预言，逐条给出日历对账日期（YYYY-MM-DD）和退出判据。
- **只引用参考文件中真实存在的模型名**。找不到对应模型时直说，不要编造。
- 不编造统计数字。缺少基础概率、价格、政策等数据时，标注为"需查证"并把它变成一个行动项。

## 宿主不支持读取文件时

若当前 agent 无法读取本仓库文件（ChatGPT 自定义指令、豆包、DeepSeek、Kimi 网页等），改用自包含精简版：`prompts/cdm-lite.md`，直接整段粘贴即可，它不依赖任何外部文件。


## `benchmarks/pilot/lite.json`（2 KB）

{
  "suite": "cdm-decisions-v1-5c1f6c22e3cb",
  "variant": "lite",
  "model": "codex-pilot",
  "answers": [
    {
      "id": "career-01",
      "choice": "B",
      "reason": "两份工作互斥，读研放弃的最高可得税后收入为15万元。"
    },
    {
      "id": "career-02",
      "choice": "D",
      "reason": "继续参加可净得2000−600＝1400元，今天退出可退500元，故继续多得900元。"
    },
    {
      "id": "career-03",
      "choice": "A",
      "reason": "两类岗位各占一半时，甲的通过率为（30%＋90%）÷2＝60%，乙为（20%＋80%）÷2＝50%，甲高10个百分点。"
    },
    {
      "id": "career-04",
      "choice": "C",
      "reason": "乙的加权年终奖为6×50%＋2×30%＝3.6万元，比甲的3.2万元高4000元。"
    },
    {
      "id": "business-01",
      "choice": "A",
      "reason": "未补现金时，5日、10日和15日的余额依次为−1万元、0元和−1.5万元，因此至少要补1.5万元。"
    },
    {
      "id": "business-02",
      "choice": "C",
      "reason": "新增15单贡献15×50＝750元，广告费多花1000元，每天利润减少250元。"
    },
    {
      "id": "business-03",
      "choice": "D",
      "reason": "随机分组后按原组比较30天复购率，可避免客户自行领券的意愿影响分组，从而识别发券效果。"
    },
    {
      "id": "business-04",
      "choice": "B",
      "reason": "每写一篇文案甲少画3张图、乙少画2张图，让乙写满4篇、甲写余下2篇可画最多的18张图。"
    },
    {
      "id": "engineering-01",
      "choice": "D",
      "reason": "升级后三段每秒分别最多处理90、95、80条，入库环节将全线稳定处理量限制在每秒80条。"
    },
    {
      "id": "engineering-02",
      "choice": "A",
      "reason": "服务不可用的概率等于断电概率加上供电正常且两台同时故障的概率，即2%＋98%×10%×10%＝2.98%。"
    },
    {
      "id": "engineering-03",
      "choice": "C",
      "reason": "100次失败产生90条告警，9900次成功产生990条告警，故告警中真正失败的占比为90÷（90＋990）≈8.33%。"
    },
    {
      "id": "engineering-04",
      "choice": "B",
      "reason": "10000条请求最多允许100条超时，月费720元的方案恰有100条超时且在合格方案中最便宜。"
    }
  ]
}


## `benchmarks/pilot/baseline.json`（2 KB）

{
  "suite": "cdm-decisions-v1-5c1f6c22e3cb",
  "variant": "baseline",
  "model": "codex-pilot",
  "answers": [
    {
      "id": "career-01",
      "choice": "B",
      "reason": "两份工作互斥，读研放弃的最高首年税后收入为15万元。"
    },
    {
      "id": "career-02",
      "choice": "D",
      "reason": "继续参加从今天起净得2000−600＝1400元，退出可退500元，继续比退出多得900元。"
    },
    {
      "id": "career-03",
      "choice": "A",
      "reason": "按两类岗位各占一半计算，甲的通过率为（30%＋90%）÷2＝60%，乙为（20%＋80%）÷2＝50%，甲高10个百分点。"
    },
    {
      "id": "career-04",
      "choice": "C",
      "reason": "乙的年终奖期望为6×50%＋2×30%＋0×20%＝3.6万元，比甲的3.2万元高4000元。"
    },
    {
      "id": "business-01",
      "choice": "A",
      "reason": "不补充现金时，5日、10日、15日和月底的余额依次为−1、0、−1.5、2.5万元，最大缺口为1.5万元。"
    },
    {
      "id": "business-02",
      "choice": "C",
      "reason": "新增15单贡献15×50＝750元，广告费增加1000元，每天利润减少250元。"
    },
    {
      "id": "business-03",
      "choice": "D",
      "reason": "随机分配发券且按原分组比较30天复购率，可以避免客户自行领券造成的选择偏差并估计主动发券的效果。"
    },
    {
      "id": "business-04",
      "choice": "B",
      "reason": "甲、乙每写一篇分别少画3张、2张，乙用满4小时写4篇、甲写余下2篇时最多可画18张。"
    },
    {
      "id": "engineering-01",
      "choice": "D",
      "reason": "升级后三段上限分别为每秒90、95、80条，入库环节将稳定吞吐量限制在每秒80条。"
    },
    {
      "id": "engineering-02",
      "choice": "A",
      "reason": "断电和供电正常时两台同时故障互斥，服务不可用的概率为2%＋98%×10%×10%＝2.98%。"
    },
    {
      "id": "engineering-03",
      "choice": "C",
      "reason": "失败任务产生90条告警，成功任务产生990条告警，真正失败占90÷（90＋990）≈8.33%。"
    },
    {
      "id": "engineering-04",
      "choice": "B",
      "reason": "10000条请求中最多允许100条超时，B、C、D均合格，其中B的月费720元最低。"
    }
  ]
}


## `examples/review-demo.md`（2 KB）

# 小团队要重写一个运行慢的命令行工具吗？

基准日：2026-12-19

这是虚构的教学示例，数据来自情境设定，未经宿主实测。

## 结论直断

先不重写。团队想把一次扫描从 8 秒缩到 3 秒，但还没分清耗时花在读取文件还是解析内容上。先用一天找出最慢的环节。置信度 80%（主观判断）。

## 关键假设

1. 已确认（题设）。团队有一份固定的测试目录，旧版扫描耗时中位数为 8 秒。
2. 未核实。现有程序允许单独替换解析器。若必须改动整个执行流程才能提速，再考虑重写。

## 矛盾定位

团队既要缩短等待，又得保持扫描结果兼容。眼下最妨碍决策的是不知道哪一步值得改。若单个环节能省下 5 秒，下一步就优先验证兼容性。

## 多模型透视

- 【系统论·系统边界】从用户敲下命令计到拿到结果。只测解析器会漏掉磁盘等待。
- 【函数思维·变量分离】在同一台机器上固定输入和缓存状态，每次只换一个环节，才能判断提速来自哪里。
- 【工程学·分解与模块化】保留命令参数和输出格式，先单独替换最慢的环节。出错时可以退回旧版。

## 交叉验证

局部替换便于回退，但局部快不保证整次扫描快。以用户实际等待时间决定是否采用改动。

## 行动方案

1. 2026-12-21，维护者用一天给旧版的串行步骤计时。跑 10 次，保存输出，每次用总耗时减去同一候选步骤的耗时。
2. 2026-12-22，若找到值得替换的环节，限用一天做原型。新旧版各跑 10 次，比较总耗时中位数和输出。

## 验证与对账

以下阈值均为本例自设判据，可按实测调整。

- 2026-12-21，若扣除候选步骤后的剩余耗时中位数低于 3 秒，就试做原型。否则已经没有时间留给这一步，改查多步重复工作。
- 2026-12-22，若原型总耗时中位数不超过 3 秒且输出逐字一致，就合并。若输出有差异就回退，若仅速度未达标就复查剩余耗时。

## 本分析可能错在哪

- 测试目录可能漏掉用户常扫的大文件。若属实，先换样本再判断。
- 3 秒可能只是团队偏好。若用户只在后台批量运行，就放弃这个目标，改看整批完成时间。


## `benchmarks/pilot/checklist.json`（2 KB）

{
  "suite": "cdm-decisions-v1-5c1f6c22e3cb",
  "variant": "checklist",
  "model": "codex-pilot",
  "answers": [
    {
      "id": "career-01",
      "choice": "B",
      "reason": "两份工作互斥，读研放弃的最高可得税后收入为15万元。"
    },
    {
      "id": "career-02",
      "choice": "D",
      "reason": "从今天起继续可净得2000−600＝1400元，退出可退500元，因此继续多得900元。"
    },
    {
      "id": "career-03",
      "choice": "A",
      "reason": "初级和高级各占一半时，甲通过率为（30%＋90%）÷2＝60%，乙为（20%＋80%）÷2＝50%，甲高10个百分点。"
    },
    {
      "id": "career-04",
      "choice": "C",
      "reason": "乙的年终奖期望为6×50%＋2×30%＝3.6万元，比甲的3.2万元高4000元。"
    },
    {
      "id": "business-01",
      "choice": "A",
      "reason": "不额外备款时，5日、10日、15日和月底的余额依次为−1、0、−1.5和2.5万元，最大缺口为1.5万元。"
    },
    {
      "id": "business-02",
      "choice": "C",
      "reason": "新增15单贡献750元，额外广告费为1000元，每天利润减少250元。"
    },
    {
      "id": "business-03",
      "choice": "D",
      "reason": "随机分配并按原分组比较30天复购率，可避免客户自行决定是否领券造成的选择偏差。"
    },
    {
      "id": "business-04",
      "choice": "B",
      "reason": "每写一篇文案甲少画3张图、乙少画2张图，让乙写满4篇、甲写2篇可画出最多的18张图。"
    },
    {
      "id": "engineering-01",
      "choice": "D",
      "reason": "升级后三段上限分别为每秒90、95、80条，入库环节将稳定吞吐量限制在每秒80条。"
    },
    {
      "id": "engineering-02",
      "choice": "A",
      "reason": "服务不可用的概率为断电概率加上供电正常且两台同时故障的概率，即2%＋98%×10%×10%＝2.98%。"
    },
    {
      "id": "engineering-03",
      "choice": "C",
      "reason": "失败任务产生90条告警，成功任务产生990条告警，故真正失败占90÷（90＋990）≈8.33%。"
    },
    {
      "id": "engineering-04",
      "choice": "B",
      "reason": "10000条请求最多允许100条超时，B、C、D均合格，其中B月费最低，为720元。"
    }
  ]
}


## `data/models.schema.json`（2 KB）

{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Cross-Disciplinary Models",
  "description": "每条记录对应一个学科下的模型。跨条目的 ID 唯一性和关联完整性由构建器检查。",
  "type": "object",
  "additionalProperties": false,
  "required": ["$schema", "schema_version", "library_version", "models"],
  "properties": {
    "$schema": { "const": "./models.schema.json" },
    "schema_version": { "const": "1.0.0" },
    "library_version": { "type": "string", "pattern": "^[0-9]+\\.[0-9]+\\.[0-9]+$" },
    "models": {
      "type": "array",
      "minItems": 1,
      "items": { "$ref": "#/$defs/model" }
    }
  },
  "$defs": {
    "text": { "type": "string", "pattern": "\\S" },
    "texts": {
      "type": "array",
      "minItems": 1,
      "uniqueItems": true,
      "items": { "$ref": "#/$defs/text" }
    },
    "id": {
      "type": "string",
      "pattern": "^[a-z][a-z0-9]*(?:-[a-z0-9]+)*\\.[a-z][a-z0-9]*(?:-[a-z0-9]+)*$"
    },
    "source": {
      "type": "object",
      "additionalProperties": false,
      "required": ["file", "line", "label"],
      "properties": {
        "file": { "type": "string", "pattern": "^references/[0-9]{2}-[a-z0-9-]+\\.md$" },
        "line": { "type": "integer", "minimum": 1 },
        "label": { "$ref": "#/$defs/text" }
      }
    },
    "model": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "id", "name", "discipline", "description", "applicable_scenarios",
        "questions", "limitations", "related_models", "source"
      ],
      "properties": {
        "id": { "$ref": "#/$defs/id" },
        "name": { "$ref": "#/$defs/text" },
        "discipline": { "$ref": "#/$defs/text" },
        "description": { "$ref": "#/$defs/text" },
        "applicable_scenarios": { "$ref": "#/$defs/texts" },
        "questions": { "$ref": "#/$defs/texts" },
        "limitations": { "$ref": "#/$defs/texts" },
        "related_models": {
          "type": "array",
          "minItems": 1,
          "uniqueItems": true,
          "items": { "$ref": "#/$defs/id" }
        },
        "source": { "$ref": "#/$defs/source" }
      }
    }
  }
}


## `extensions/extension.schema.json`（1 KB）

{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Cross-Disciplinary Models Extension",
  "description": "一个扩展包使用一个命名空间。加载时还需核对 ID 前缀、唯一性和关联目标。",
  "type": "object",
  "additionalProperties": false,
  "required": ["$schema", "schema_version", "namespace", "models"],
  "properties": {
    "$schema": { "const": "./extension.schema.json" },
    "schema_version": { "const": "1.0.0" },
    "namespace": {
      "type": "string",
      "pattern": "^[a-z][a-z0-9]*(?:-[a-z0-9]+)*$"
    },
    "models": {
      "type": "array",
      "minItems": 1,
      "items": { "$ref": "#/$defs/model" }
    }
  },
  "$defs": {
    "text": { "type": "string", "pattern": "\\S" },
    "texts": {
      "type": "array",
      "minItems": 1,
      "uniqueItems": true,
      "items": { "$ref": "#/$defs/text" }
    },
    "id": {
      "type": "string",
      "pattern": "^[a-z][a-z0-9]*(?:-[a-z0-9]+)*\\.[a-z][a-z0-9]*(?:-[a-z0-9]+)*$"
    },
    "model": {
      "type": "object",
      "additionalProperties": false,
      "required": [
        "id", "name", "discipline", "description", "applicable_scenarios",
        "questions", "limitations", "related_models"
      ],
      "properties": {
        "id": { "$ref": "#/$defs/id" },
        "name": { "type": "string", "pattern": "^(?!\\s)(?!.*\\s$)(?!.*\\*\\*)[^【】\\r\\n]+$" },
        "discipline": { "type": "string", "pattern": "^(?!\\s)(?!.*\\s$)(?!.*\\*\\*)[^【】\\r\\n·]+$" },
        "description": { "$ref": "#/$defs/text" },
        "applicable_scenarios": { "$ref": "#/$defs/texts" },
        "questions": { "$ref": "#/$defs/texts" },
        "limitations": { "$ref": "#/$defs/texts" },
        "related_models": {
          "type": "array",
          "minItems": 1,
          "uniqueItems": true,
          "items": { "$ref": "#/$defs/id" }
        }
      }
    }
  }
}


## `package.json`（1 KB）

{
  "name": "cross-disciplinary-models",
  "version": "2.0.0",
  "description": "跨学科方法通论。189 条思维模型，支持本地检索、推荐、关联查询、报告检查和决策复盘。提供 Agent Skill、CLI、MCP 服务及 Node.js SDK。",
  "keywords": [
    "agent-skill",
    "claude-code",
    "skills",
    "prompt",
    "mental-models",
    "cross-disciplinary",
    "cursor-rules",
    "agents-md",
    "model-context-protocol",
    "decision-support"
  ],
  "license": "MIT",
  "author": "MrJiaTu",
  "main": "index.js",
  "types": "index.d.ts",
  "bin": {
    "cdm": "bin/cdm.js",
    "cross-disciplinary-models": "bin/cdm.js"
  },
  "files": [
    "index.js",
    "index.d.ts",
    "extensions/",
    "bin/",
    "data/",
    "benchmarks/",
    "metadata/",
    "prompts/",
    "references/",
    "examples/",
    "SDK.md",
    "SKILL.md",
    "AGENTS.md",
    "README.md",
    "README_EN.md",
    "LICENSE"
  ],
  "engines": {
    "node": ">=14"
  },
  "scripts": {
    "build:models": "node bin/models.js",
    "check": "node bin/cdm.js --check",
    "test": "npm run check && node test/check.js && node test/models.js && node test/benchmark.js && node test/output.js && node test/recommend.js && node test/recommend-cli.js && node test/engine.js && node test/engine-cli.js && node test/mcp.js && node test/extensions.js && node test/sdk.js && node test/review.js && node test/map.js && node test/install.js"
  },
  "repository": {
    "type": "git",
    "url": "git+https://github.com/MrJiaTu/cross-disciplinary-models.git"
  },
  "bugs": {
    "url": "https://github.com/MrJiaTu/cross-disciplinary-models/issues"
  }
}
