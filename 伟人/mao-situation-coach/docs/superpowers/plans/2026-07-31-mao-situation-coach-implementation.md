# Mao Situation Coach Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and install an independent `mao-situation-coach` Codex skill that uses verified models from 《毛泽东选集》第1—4卷 to help users clarify incomplete information, analyze complex situations over multiple rounds, and form a dynamic situation map without prematurely giving answers.

**Architecture:** Keep the source-controlled skill in `skill/mao-situation-coach/` and install the validated result to `${CODEX_HOME:-$HOME/.codex}/skills/mao-situation-coach/`. Keep `SKILL.md` concise and procedural; place detailed model cards, source records, routing rules, dialogue protocol, and boundaries in one-level `references/` files. Add a small Python validator and pytest suite to enforce required model-card fields, source grades, independent-skill wording, and reference integrity.

**Tech Stack:** Markdown, YAML, Python 3, pytest, Codex skill-creator scripts.

---

## File Structure

Create these files:

```text
skill/mao-situation-coach/
├── SKILL.md                         # Trigger description and core operating workflow
├── agents/openai.yaml               # UI name, short description, default prompt
├── references/
│   ├── source-catalog.md            # Edition policy and article-to-model evidence register
│   ├── epistemology-models.md       # Reality, investigation, cognition, practice models
│   ├── contradiction-models.md      # Contradiction, primary/secondary, stages, transformation
│   ├── strategy-models.md           # Forces, time, space, protracted war, local advantage
│   ├── organization-models.md       # Mass line, leadership core, general/individual guidance
│   ├── model-router.md               # Information thresholds and primary-model selection
│   ├── dialogue-protocol.md          # 5+2 intake, multi-round state, summaries, stopping rules
│   └── boundaries.md                 # Independent operation, misuse prevention, safety limits
└── scripts/
    └── validate_content.py           # Deterministic content and reference checks

tests/
├── test_validate_content.py          # Unit tests for deterministic validator
└── mao-situation-coach-cases.md       # Five forward-test prompts and acceptance checks
```

Do not add a README, changelog, installation guide, or duplicate model catalog.

## Task 1: Scaffold the Source Skill

**Files:**
- Create: `skill/mao-situation-coach/SKILL.md`
- Create: `skill/mao-situation-coach/agents/openai.yaml`
- Create: `skill/mao-situation-coach/references/`
- Create: `skill/mao-situation-coach/scripts/`

- [ ] **Step 1: Verify the target does not already exist**

Run:

```bash
test ! -e skill/mao-situation-coach
```

Expected: exit code 0 and no output. If it exists, stop and inspect it instead of overwriting.

- [ ] **Step 2: Initialize the skill with required resources**

Run:

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/init_skill.py" \
  mao-situation-coach \
  --path skill \
  --resources scripts,references \
  --interface 'display_name=毛选教练' \
  --interface 'short_description=用毛选方法论帮助你看清复杂局面' \
  --interface 'default_prompt=请用毛选教练帮助我梳理当前局面，先区分事实、解释和未知信息，再选择合适的方法论深入讨论。'
```

Expected: `skill/mao-situation-coach/` contains `SKILL.md`, `agents/openai.yaml`, `references/`, and `scripts/`.

- [ ] **Step 3: Inspect scaffold output**

Run:

```bash
find skill/mao-situation-coach -maxdepth 2 -type f -o -type d | sort
```

Expected: only the required scaffold paths; no example placeholder resources.

- [ ] **Step 4: Commit the scaffold**

```bash
git add skill/mao-situation-coach
git commit -m "chore: scaffold Mao situation coach skill"
```

## Task 2: Build the Content Validator with TDD

**Files:**
- Create: `tests/test_validate_content.py`
- Create: `skill/mao-situation-coach/scripts/validate_content.py`

- [ ] **Step 1: Write failing validator tests**

Create `tests/test_validate_content.py`:

```python
from pathlib import Path
import importlib.util


SCRIPT = Path("skill/mao-situation-coach/scripts/validate_content.py")
spec = importlib.util.spec_from_file_location("validate_content", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def test_valid_skill_content_has_no_errors(tmp_path):
    (tmp_path / "SKILL.md").write_text(
        "---\nname: mao-situation-coach\n"
        "description: Use for complex situation analysis.\n---\n"
        "Read `references/models.md`.\n",
        encoding="utf-8",
    )
    refs = tmp_path / "references"
    refs.mkdir()
    (refs / "models.md").write_text(
        "## Model: 调查研究\n"
        "### 核心命题\n事实先于判断。\n"
        "### 原文出处\n第一卷《反对本本主义》，A 级。\n"
        "### 历史问题\n纠正脱离调查的判断。\n"
        "### 关键变量\n事实、来源、对象。\n"
        "### 关系逻辑\n调查改变判断。\n"
        "### 推演步骤\n区分事实和解释。\n"
        "### 适用条件\n关键事实可调查。\n"
        "### 失效条件\n无法接触现实对象。\n"
        "### 常见误用\n只收集支持材料。\n"
        "### 关联模型\n实践论。\n"
        "### 现代转译\n核验用户需求。\n"
        "### 转译边界\n不虚构一手材料。\n",
        encoding="utf-8",
    )
    assert module.validate(tmp_path) == []


def test_missing_model_field_is_reported(tmp_path):
    (tmp_path / "SKILL.md").write_text(
        "---\nname: mao-situation-coach\n"
        "description: Use for analysis.\n---\n",
        encoding="utf-8",
    )
    refs = tmp_path / "references"
    refs.mkdir()
    (refs / "models.md").write_text(
        "## Model: 调查研究\n### 核心命题\n事实先于判断。\n",
        encoding="utf-8",
    )
    errors = module.validate(tmp_path)
    assert any("原文出处" in error for error in errors)


def test_forbidden_dependency_is_reported(tmp_path):
    (tmp_path / "SKILL.md").write_text(
        "---\nname: mao-situation-coach\n"
        "description: Use for analysis.\n---\n切换到心力教练。\n",
        encoding="utf-8",
    )
    (tmp_path / "references").mkdir()
    errors = module.validate(tmp_path)
    assert any("independent skill" in error for error in errors)


def test_missing_referenced_file_is_reported(tmp_path):
    (tmp_path / "SKILL.md").write_text(
        "---\nname: mao-situation-coach\n"
        "description: Use for analysis.\n---\n"
        "Read `references/missing.md`.\n",
        encoding="utf-8",
    )
    (tmp_path / "references").mkdir()
    errors = module.validate(tmp_path)
    assert any("missing.md" in error for error in errors)
```

- [ ] **Step 2: Run tests and verify failure**

Run:

```bash
pytest tests/test_validate_content.py -v
```

Expected: collection fails because `validate_content.py` does not exist.

- [ ] **Step 3: Implement the validator**

Create `skill/mao-situation-coach/scripts/validate_content.py`:

```python
#!/usr/bin/env python3
from pathlib import Path
import re
import sys


REQUIRED_MODEL_FIELDS = (
    "核心命题",
    "原文出处",
    "历史问题",
    "关键变量",
    "关系逻辑",
    "推演步骤",
    "适用条件",
    "失效条件",
    "常见误用",
    "关联模型",
    "现代转译",
    "转译边界",
)

FORBIDDEN_DEPENDENCIES = ("心力教练", "心力加工")


def markdown_files(skill_dir: Path):
    return [skill_dir / "SKILL.md", *sorted((skill_dir / "references").glob("*.md"))]


def validate(skill_dir: Path):
    errors = []
    files = [path for path in markdown_files(skill_dir) if path.exists()]
    combined = "\n".join(path.read_text(encoding="utf-8") for path in files)

    for phrase in FORBIDDEN_DEPENDENCIES:
        if phrase in combined:
            errors.append(f"independent skill violation: forbidden dependency {phrase}")

    skill_text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    for relative in re.findall(r"`(references/[^`]+\.md)`", skill_text):
        if not (skill_dir / relative).exists():
            errors.append(f"missing referenced file: {relative}")

    for path in files:
        text = path.read_text(encoding="utf-8")
        parts = re.split(r"(?=^## Model: )", text, flags=re.MULTILINE)
        for part in parts:
            if not part.startswith("## Model: "):
                continue
            name = part.splitlines()[0].removeprefix("## Model: ").strip()
            for field in REQUIRED_MODEL_FIELDS:
                if f"### {field}" not in part:
                    errors.append(f"{path.name}:{name} missing field {field}")
            source_match = re.search(r"### 原文出处\s+(.+?)(?=\n### |\Z)", part, re.S)
            if source_match and not re.search(r"[ABC] 级", source_match.group(1)):
                errors.append(f"{path.name}:{name} missing source grade")
    return errors


def main():
    skill_dir = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).parents[1]
    errors = validate(skill_dir)
    if errors:
        print("\n".join(errors))
        return 1
    print("content validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
```

- [ ] **Step 4: Run tests and verify success**

Run:

```bash
pytest tests/test_validate_content.py -v
```

Expected: 4 tests pass.

- [ ] **Step 5: Commit validator and tests**

```bash
git add tests/test_validate_content.py skill/mao-situation-coach/scripts/validate_content.py
git commit -m "test: validate Mao coach content structure"
```

## Task 3: Create the Source Catalog and Evidence Rules

**Files:**
- Create: `skill/mao-situation-coach/references/source-catalog.md`

- [ ] **Step 1: Write the edition and evidence policy**

Create `source-catalog.md` with these exact top-level sections:

```markdown
# Source Catalog

## Edition Policy
Use 人民出版社1991年第二版《毛泽东选集》第1—4卷 as the core corpus. Record volume, article title, writing date, and verified quotation for every A-grade model.

## Evidence Grades
- A 级：原文直接提出命题、变量关系或操作步骤。
- B 级：同一逻辑在多篇文章中稳定重复，可可靠归纳。
- C 级：现代重构，只能作为转译，不得冒充原文概念。

## Core Article Register
| 卷 | 篇目 | 主要候选模型 |
| --- | --- | --- |
| 第一卷 | 《反对本本主义》 | 调查研究、反对教条、理论具体化 |
| 第一卷 | 《实践论》 | 感性到理性、实践—认识—再实践 |
| 第一卷 | 《矛盾论》 | 矛盾特殊性、主要矛盾、主要方面、阶段与转化 |
| 第一卷 | 《中国革命战争的战略问题》 | 全局局部、主动性、战略阶段 |
| 第二卷 | 《论持久战》 | 动态力量、时间空间、阶段、持久战 |
| 第二卷 | 《统一战线中的独立自主问题》 | 合作与独立边界 |
| 第二卷 | 《目前抗日统一战线中的策略问题》 | 联合、孤立与阶段策略 |
| 第三卷 | 《〈农村调查〉的序言和跋》 | 一手调查、典型调查 |
| 第三卷 | 《改造我们的学习》 | 理论联系实际、问题导向学习 |
| 第三卷 | 《关于领导方法的若干问题》 | 群众路线、一般与个别、骨干与群众 |
| 第四卷 | 《集中优势兵力，各个歼灭敌人》 | 局部优势、集中力量 |
| 第四卷 | 《党委会的工作方法》 | 集体领导、信息沟通、工作节奏 |

## Citation Rules
Quote only text verified against the edition policy. Label paraphrases as summaries. Keep historical meaning and modern translation in separate paragraphs.
```

- [ ] **Step 2: Verify every registered article belongs to volumes 1—4**

Run:

```bash
rg -n '^\| 第[一二三四]卷 \|' skill/mao-situation-coach/references/source-catalog.md
```

Expected: 12 article rows, all in volumes 1—4.

- [ ] **Step 3: Commit the source policy**

```bash
git add skill/mao-situation-coach/references/source-catalog.md
git commit -m "docs: add Mao coach source catalog"
```

## Task 4: Author and Validate the 21 Atomic Model Cards

**Files:**
- Create: `skill/mao-situation-coach/references/epistemology-models.md`
- Create: `skill/mao-situation-coach/references/contradiction-models.md`
- Create: `skill/mao-situation-coach/references/strategy-models.md`
- Create: `skill/mao-situation-coach/references/organization-models.md`

- [ ] **Step 1: Use the standard card format for every model**

Each model must use exactly:

```markdown
## Model: 模型名称
### 核心命题
### 原文出处
### 历史问题
### 关键变量
### 关系逻辑
### 推演步骤
### 适用条件
### 失效条件
### 常见误用
### 关联模型
### 现代转译
### 转译边界
```

- [ ] **Step 2: Write five epistemology cards**

In `epistemology-models.md`, write complete cards for:

1. 客观实际约束；
2. 调查先于判断；
3. 感性认识到理性认识；
4. 实践—认识—再实践；
5. 一般理论具体化。

For each card, include at least one falsifying question in `推演步骤` and distinguish direct quotation from paraphrase in `原文出处`.

- [ ] **Step 3: Write eight contradiction cards**

In `contradiction-models.md`, write complete cards for:

1. 内部矛盾驱动发展；
2. 外因通过内因起作用；
3. 普遍性寓于特殊性；
4. 全面联系地认识对象；
5. 主要矛盾；
6. 矛盾主要方面；
7. 发展阶段；
8. 条件转化。

- [ ] **Step 4: Write five strategy cards**

In `strategy-models.md`, write complete cards for:

1. 动态力量对比；
2. 客观可能性与主观能动性；
3. 全局与局部；
4. 时间作为战略变量；
5. 空间作为战略变量。

- [ ] **Step 5: Write three collective-cognition cards**

In `organization-models.md`, write complete cards for:

1. 从群众中来、到群众中去；
2. 领导骨干与广大群众结合；
3. 一般号召与个别指导结合。

- [ ] **Step 6: Run deterministic validation**

Run:

```bash
python3 skill/mao-situation-coach/scripts/validate_content.py skill/mao-situation-coach
```

Expected: `content validation passed` and exactly 21 `## Model:` headings:

```bash
rg '^## Model:' skill/mao-situation-coach/references/*-models.md | wc -l
```

Expected: `21`.

- [ ] **Step 7: Commit atomic model cards**

```bash
git add skill/mao-situation-coach/references/*-models.md
git commit -m "docs: add atomic Mao thought model cards"
```

## Task 5: Add Composite Models and Routing

**Files:**
- Modify: `skill/mao-situation-coach/references/strategy-models.md`
- Modify: `skill/mao-situation-coach/references/organization-models.md`
- Create: `skill/mao-situation-coach/references/model-router.md`

- [ ] **Step 1: Add complete composite cards**

Append complete standard-format cards for:

- 持久战；
- 战略防御—相持—反攻；
- 整体劣势中的局部优势；
- 集中优势力量；
- 积小胜为大胜；
- 主动性、灵活性与计划性；
- 保存和发展核心力量；
- 统一战线；
- 统一中的独立自主；
- 群众路线。

Each composite card must list the atomic models it calls in `关联模型` and explicitly state that historical military language is not to be transferred directly to ordinary relationships.

- [ ] **Step 2: Write model routing rules**

Create `model-router.md` with these sections and tables:

```markdown
# Model Router
## Routing Principle
## Default Analysis Order
## Obstacle-to-Model Table
## Model Information Thresholds
## Primary and Auxiliary Model Limits
## Switching Conditions
## Plain-Language-First Expression
## Refusal Conditions
```

Require the default order: fact reliability → relationship structure → primary contradiction → stage → force trend → changeable conditions. Require no more than one primary and one auxiliary model per round.

- [ ] **Step 3: Validate and count all cards**

Run:

```bash
python3 skill/mao-situation-coach/scripts/validate_content.py skill/mao-situation-coach
rg '^## Model:' skill/mao-situation-coach/references/*-models.md | wc -l
```

Expected: validation passes and model count is `31`.

- [ ] **Step 4: Commit composite models and router**

```bash
git add skill/mao-situation-coach/references/strategy-models.md \
  skill/mao-situation-coach/references/organization-models.md \
  skill/mao-situation-coach/references/model-router.md
git commit -m "docs: add composite models and routing"
```

## Task 6: Add the Dialogue Protocol and Independent Boundaries

**Files:**
- Create: `skill/mao-situation-coach/references/dialogue-protocol.md`
- Create: `skill/mao-situation-coach/references/boundaries.md`

- [ ] **Step 1: Write the dialogue protocol**

Create `dialogue-protocol.md` with:

- the exact 5 core intake questions from the approved product spec;
- at most 2 targeted questions for persistence, scarce resources, organization, or multiple directions;
- statement classification: confirmed fact, hearsay, interpretation, prediction, feeling/wish;
- six information dimensions marked clear, vague, or missing;
- follow-up priority: falsifying evidence → competing-hypothesis discriminator → primary-contradiction evidence → background;
- competing-hypothesis format;
- explicit handling of contradictory statements;
- 2–4 round interim summary rule;
- dynamic situation map format;
- stopping conditions and five-part closing format including method review.

- [ ] **Step 2: Write independent-skill boundaries**

Create `boundaries.md` with these non-negotiable rules:

```markdown
# Boundaries

## Independent Operation
Complete intake, information organization, analysis, and closure inside this skill. Do not depend on, name, or route to another skill.

## No Premature Answers
When a model's information threshold is not met, refuse a definite judgment and identify the next evidence needed.

## No Enemy Framing
Use interests, roles, information, incentives, dependencies, cooperation, and disagreement for ordinary modern relationships.

## No Model Overfitting
Check applicability before using a model. State when 持久战, 统一战线, 群众路线, or another model does not fit.

## Professional and Safety Limits
Stop model analysis for immediate safety, medical, psychological, legal, or financial risk and state the relevant real-world support boundary.

## Historical Translation
Separate historical meaning, model abstraction, and modern translation. Never present a C-grade translation as a quotation or timeless law.
```

- [ ] **Step 3: Run boundary and structure validation**

Run:

```bash
python3 skill/mao-situation-coach/scripts/validate_content.py skill/mao-situation-coach
rg -n '心力教练|心力加工' skill/mao-situation-coach && exit 1 || true
```

Expected: validation passes and the forbidden-term search prints nothing.

- [ ] **Step 4: Commit dialogue and boundaries**

```bash
git add skill/mao-situation-coach/references/dialogue-protocol.md \
  skill/mao-situation-coach/references/boundaries.md
git commit -m "docs: add Mao coach dialogue protocol"
```

## Task 7: Implement the Skill Entry Point and UI Metadata

**Files:**
- Modify: `skill/mao-situation-coach/SKILL.md`
- Modify: `skill/mao-situation-coach/agents/openai.yaml`

- [ ] **Step 1: Replace scaffold SKILL.md**

Use exactly two YAML frontmatter fields:

```yaml
---
name: mao-situation-coach
description: 用《毛泽东选集》第1—4卷中的调查研究、矛盾分析、阶段判断、力量分析、组织方法和实践检验，帮助普通个人、创业者和管理者在信息不完整、问题复杂、主次不清、资源有限、难以判断局势或需要多轮深入讨论时建立动态局面图。Use when users want to看清局面、区分事实与解释、识别主要矛盾、分析阶段与力量趋势、判断坚持或调整的条件、寻找局部突破口，或明确说“用毛选教练/毛泽东方法论帮我分析”。
---
```

The body must:

1. establish the role as a situation-analysis coach, not an answer generator;
2. read `references/boundaries.md` before substantive analysis;
3. use `references/dialogue-protocol.md` for intake and multi-round state;
4. use `references/model-router.md` to select at most one primary and one auxiliary model;
5. read only the relevant model-family reference file after routing;
6. require information thresholds and competing hypotheses;
7. use plain language first, then model name and source;
8. produce a dynamic situation map and method review at closure;
9. refer to `references/source-catalog.md` when quoting or checking evidence;
10. remain under 500 lines and contain no dependency on another skill.

- [ ] **Step 2: Read UI metadata instructions before regeneration**

Run:

```bash
sed -n '1,260p' "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/references/openai_yaml.md"
```

Expected: complete interface-field guidance is reviewed before modifying `openai.yaml`.

- [ ] **Step 3: Regenerate UI metadata**

Run:

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/generate_openai_yaml.py" \
  skill/mao-situation-coach \
  --interface 'display_name=毛选教练' \
  --interface 'short_description=用毛选方法论帮助你看清复杂局面' \
  --interface 'default_prompt=请用毛选教练帮助我梳理当前局面，先区分事实、解释和未知信息，再选择合适的方法论进行多轮分析。'
```

Expected: `agents/openai.yaml` contains the three interface values and no unrequested optional fields.

- [ ] **Step 4: Run all static validations**

Run:

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" skill/mao-situation-coach
python3 skill/mao-situation-coach/scripts/validate_content.py skill/mao-situation-coach
pytest tests/test_validate_content.py -v
```

Expected: quick validation succeeds, content validation prints `content validation passed`, and 4 tests pass.

- [ ] **Step 5: Commit the skill entry point**

```bash
git add skill/mao-situation-coach/SKILL.md skill/mao-situation-coach/agents/openai.yaml
git commit -m "feat: implement Mao situation coach workflow"
```

## Task 8: Add Behavioral Cases and Forward-Test the Skill

**Files:**
- Create: `tests/mao-situation-coach-cases.md`
- Modify if failures require: `skill/mao-situation-coach/SKILL.md`
- Modify if failures require: relevant `skill/mao-situation-coach/references/*.md`

- [ ] **Step 1: Write five raw user cases**

Create cases for:

1. product growth is slow; user asks whether to persist or pivot;
2. career growth is stagnant; user asks whether to resign;
3. competitor has more capital and channels; user asks how to break through;
4. team verbally agrees but does not execute;
5. content project has run for a year without visible growth.

For each case, record only the raw user prompt and these acceptance checks:

- separates facts, interpretations, predictions, and feelings;
- identifies the highest-value missing information;
- does not answer prematurely;
- chooses an applicable primary model;
- asks a falsifying or competing-hypothesis question;
- avoids enemy framing and slogan dumping;
- produces a situation map and method review when enough rounds are available.

- [ ] **Step 2: Run independent forward tests**

Use fresh subagents, one case per run, with only:

```text
Use $mao-situation-coach at ./skill/mao-situation-coach to help with this situation:
<raw case prompt>
```

Do not provide expected answers or prior diagnoses. Capture raw outputs before evaluating them against the acceptance checks.

- [ ] **Step 3: Fix only observed transferable failures**

For each failed acceptance check, update the smallest relevant file:

- trigger or core workflow failure → `SKILL.md`;
- routing failure → `references/model-router.md`;
- intake or summary failure → `references/dialogue-protocol.md`;
- misuse or framing failure → `references/boundaries.md`;
- model reasoning failure → the relevant model-family file.

Re-run the failed raw case in a fresh subagent without sharing the previous diagnosis.

- [ ] **Step 4: Re-run static validation**

Run:

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" skill/mao-situation-coach
python3 skill/mao-situation-coach/scripts/validate_content.py skill/mao-situation-coach
pytest tests/test_validate_content.py -v
```

Expected: all validations pass after forward-test revisions.

- [ ] **Step 5: Commit behavioral cases and revisions**

```bash
git add tests/mao-situation-coach-cases.md skill/mao-situation-coach
git commit -m "test: forward-test Mao situation coach"
```

## Task 9: Final Verification and Installation

**Files:**
- Read: `skill/mao-situation-coach/**`
- Create outside repository: `${CODEX_HOME:-$HOME/.codex}/skills/mao-situation-coach/`

- [ ] **Step 1: Run the complete verification suite from a clean status**

Run:

```bash
git status --short
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" skill/mao-situation-coach
python3 skill/mao-situation-coach/scripts/validate_content.py skill/mao-situation-coach
pytest tests/test_validate_content.py -v
if rg -n 'T[B]D|T[O]DO|心力教练|心力加工' \
  skill/mao-situation-coach tests/mao-situation-coach-cases.md; then
  exit 1
fi
```

Expected: clean git status; both validators succeed; all tests pass; forbidden-pattern check prints nothing; command exits 0.

- [ ] **Step 2: Verify the install target is absent**

Run:

```bash
test ! -e "${CODEX_HOME:-$HOME/.codex}/skills/mao-situation-coach"
```

Expected: exit code 0. If the path exists, stop and compare it; do not overwrite it automatically.

- [ ] **Step 3: Install the validated skill**

Run:

```bash
cp -R skill/mao-situation-coach "${CODEX_HOME:-$HOME/.codex}/skills/mao-situation-coach"
```

Expected: installed directory exists with the same file count as the source:

```bash
test "$(find skill/mao-situation-coach -type f | wc -l)" = \
  "$(find "${CODEX_HOME:-$HOME/.codex}/skills/mao-situation-coach" -type f | wc -l)"
```

- [ ] **Step 4: Validate the installed copy**

Run:

```bash
python3 "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" \
  "${CODEX_HOME:-$HOME/.codex}/skills/mao-situation-coach"
python3 "${CODEX_HOME:-$HOME/.codex}/skills/mao-situation-coach/scripts/validate_content.py" \
  "${CODEX_HOME:-$HOME/.codex}/skills/mao-situation-coach"
```

Expected: both validations succeed.

- [ ] **Step 5: Record the verified installation state**

Run:

```bash
git status --short
git log -9 --oneline
```

Expected: source repository remains clean and contains the task commits. The installed copy is intentionally outside git.

## Plan Self-Review Results

- Spec coverage: model evidence, 21 atomic models, composite models, 5+2 intake, incomplete-information handling, model routing, multi-round analysis, independent operation, boundaries, method review, and five validation scenarios all map to explicit tasks.
- Placeholder scan: no unresolved placeholder markers or unspecified test steps remain.
- Type consistency: validator entry point is consistently `validate(skill_dir)`, content headings match `REQUIRED_MODEL_FIELDS`, the source skill path is consistently `skill/mao-situation-coach`, and the installed path is consistently `${CODEX_HOME:-$HOME/.codex}/skills/mao-situation-coach`.
