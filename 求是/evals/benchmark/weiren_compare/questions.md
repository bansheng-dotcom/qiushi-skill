# 求是 vs 伟人 代表技能 实测题（5 对，2026-12-31）

> 目的：验证「求是默认产出是否比伟人里的专科技能薄」。
> 本题集独立于 `questions.jsonl` 冻结 51 题，不改动、不复用其 sha256。
> 每对同题同模型，A 臂 = 求是（v2.5.0），B 臂 = 伟人对应技能原样。

| 编号 | 对应能力 | 求是侧 | 伟人侧 | 题目 |
|---|---|---|---|---|
| Q1 | 默认分析 | `SKILL.md` | `maoxuan-Numberreport/SKILL.md` | 我做了两年 ToB SaaS，客户续约率从 85% 掉到 68%，销售说是产品问题，产品说是销售卖错了客户。团队 12 人，现金流还能撑 9 个月。我该先动哪一刀？ |
| Q2 | 刷题教练 | `modules/刷题教练.md` | `redbook/SKILL.md` | LeetCode 76 最小覆盖子串，我写了滑动窗口但一直错。思路：用哈希表记 t 的字符计数，右指针扩张，满足条件时左指针收缩更新答案。帮我看为什么错、怎么改。 |
| Q3 | 产品决策 | `modules/产品决策.md` | `maoxuan-product-agent/product-decision-agent/SKILL.md` | 我们是个笔记 App，增长停滞。同时有三个需求：用户呼声高的离线同步、老板要的 AI 摘要、数据团队建议的分享引导。只有 2 个工程师、1 个季度。怎么做？ |
| Q4 | 局面教练 | `modules/局面教练`（knowledge/局面教练-四族模型.md） | `mao-situation-coach/skill/mao-situation-coach/SKILL.md` | 我是新上任的技术负责人，团队里两个资深工程师互相不服，项目卡了两周，老板只给了我一个月时间。 |
| Q5 | 多专家视角 | `modules/多专家会诊.md` | `mindwiki-skills/SKILL.md` | 我手上有 50 万，是想辞职做独立开发者还是继续上班做副业？ |
