# Mao Situation Coach GitHub Publication Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Publish the completed Mao Situation Coach project to a private GitHub repository with a complete Chinese README and future-public installation instructions.

**Architecture:** Keep the installable Skill under `skill/mao-situation-coach/` as the single source of truth. Add repository-level documentation and licensing only at the root, validate every documented path and count against the real files, then create and push the private GitHub repository after local verification.

**Tech Stack:** Markdown, Git, GitHub CLI, Python/pytest, Codex Skill validators.

---

### Task 1: Write the Complete Repository README

**Files:**
- Create: `README.md`
- Read: `skill/mao-situation-coach/SKILL.md`
- Read: `skill/mao-situation-coach/references/*.md`
- Read: `tests/mao-situation-coach-cases.md`

- [ ] **Step 1: Record the README acceptance checks before writing it**

Run this command while `README.md` is absent:

```bash
python3 - <<'PY'
from pathlib import Path

path = Path("README.md")
assert path.exists(), "README.md is missing"
PY
```

Expected: failure with `README.md is missing`.

- [ ] **Step 2: Write `README.md` in Chinese**

Use this exact top-level section structure:

```markdown
# 毛选教练（Mao Situation Coach）

> 帮助使用者看清复杂现实局面，而不是替使用者给答案。

## 它解决什么问题
## 核心原则
## 方法论结构
## 一次讨论如何进行
## 输出长什么样
## 适用场景
## 不适用与安全边界
## 使用示例
## 安装
### 方式一：让 Codex 从 GitHub 安装
### 方式二：手动安装
## 验证安装
## 更新
## 卸载
## 仓库结构
## 开发与测试
## 证据与引用原则
## 当前状态
## License
```

The content must state:

- the outcome is a dynamic situation map, not a verdict;
- the intake is five core questions plus at most two targeted questions;
- statements are separated into confirmed facts, hearsay, interpretation, prediction/hypothesis, and feelings/wishes;
- each round uses no more than one primary and one auxiliary model;
- model switching requires an explanation and user confirmation;
- action suggestions are optional and require both an explicit request and satisfied information thresholds;
- the four model families and all 31 model names are summarized without duplicating full model-card text;
- the router contains 10 obstacle branches;
- A/B/C evidence strength is separate from direct quotation/sourced paraphrase/modern translation;
- ordinary modern relationships never inherit enemy, elimination, or war framing;
- the Skill is independent and has no dependency on another Skill;
- the current validated count is 31 models, 10 routes, and 16 tests;
- private-repository installation requires repository access and GitHub authentication;
- future public installation uses `https://github.com/jingshao1992/mao-situation-coach` and the subdirectory `skill/mao-situation-coach`.

Include this natural-language Codex installation request:

```text
请从 https://github.com/jingshao1992/mao-situation-coach 的 skill/mao-situation-coach 子目录安装这个 Skill。
```

Include a safe manual installation flow that refuses silent overwrite:

```bash
git clone https://github.com/jingshao1992/mao-situation-coach.git
cd mao-situation-coach
CODEX_ROOT="${CODEX_HOME:-$HOME/.codex}"
TARGET="$CODEX_ROOT/skills/mao-situation-coach"
if [ -e "$TARGET" ]; then
  echo "installation target already exists: $TARGET" >&2
  exit 1
fi
mkdir -p "$(dirname "$TARGET")"
cp -R skill/mao-situation-coach "$TARGET"
```

Link to the actual Skill entry point, router, dialogue protocol, source catalog, boundaries, behavioral cases, and validator using relative Markdown links.

- [ ] **Step 3: Run README structure and path validation**

Run:

```bash
python3 - <<'PY'
from pathlib import Path

readme = Path("README.md").read_text(encoding="utf-8")
required = [
    "## 它解决什么问题",
    "## 核心原则",
    "## 方法论结构",
    "## 一次讨论如何进行",
    "## 输出长什么样",
    "## 安装",
    "## 验证安装",
    "## 更新",
    "## 卸载",
    "## 证据与引用原则",
    "## License",
    "https://github.com/jingshao1992/mao-situation-coach",
    "skill/mao-situation-coach",
]
missing = [item for item in required if item not in readme]
assert not missing, missing

for path in [
    "skill/mao-situation-coach/SKILL.md",
    "skill/mao-situation-coach/references/model-router.md",
    "skill/mao-situation-coach/references/dialogue-protocol.md",
    "skill/mao-situation-coach/references/source-catalog.md",
    "skill/mao-situation-coach/references/boundaries.md",
    "tests/mao-situation-coach-cases.md",
    "skill/mao-situation-coach/scripts/validate_content.py",
]:
    assert Path(path).is_file(), path
PY
```

Expected: exit code 0.

- [ ] **Step 4: Commit the README**

```bash
git add README.md
git commit -m "docs: add complete Mao coach guide"
```

### Task 2: Add the Public-Ready License

**Files:**
- Create: `LICENSE`

- [ ] **Step 1: Verify the license is absent**

Run:

```bash
test ! -e LICENSE
```

Expected: exit code 0.

- [ ] **Step 2: Add the standard MIT License**

Create `LICENSE` with the standard MIT License text and this copyright line:

```text
Copyright (c) 2026 jingshao1992
```

- [ ] **Step 3: Verify the license identity**

Run:

```bash
rg -n '^MIT License$|^Copyright \(c\) 2026 jingshao1992$|THE SOFTWARE IS PROVIDED "AS IS"' LICENSE
```

Expected: all three lines are found.

- [ ] **Step 4: Commit the license**

```bash
git add LICENSE
git commit -m "docs: add MIT license"
```

### Task 3: Validate the Publishable Repository

**Files:**
- Read: `README.md`
- Read: `LICENSE`
- Read: `skill/mao-situation-coach/**`
- Read: `tests/**`

- [ ] **Step 1: Run the Skill validators and unit tests**

Run with the existing test virtual environment, recreating a temporary one with `pytest` and `pyyaml` only if it is unavailable:

```bash
/tmp/mao-coach-venv.FyoSsr/bin/python \
  "${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py" \
  skill/mao-situation-coach
/tmp/mao-coach-venv.FyoSsr/bin/python \
  skill/mao-situation-coach/scripts/validate_content.py \
  skill/mao-situation-coach
/tmp/mao-coach-venv.FyoSsr/bin/python -m pytest tests/test_validate_content.py -v
```

Expected: `Skill is valid!`, `content validation passed`, and 16 tests pass.

- [ ] **Step 2: Verify README facts against the source**

Run:

```bash
python3 - <<'PY'
from pathlib import Path
import re

readme = Path("README.md").read_text(encoding="utf-8")
models = sum(
    len(re.findall(r"^## Model:", path.read_text(encoding="utf-8"), re.MULTILINE))
    for path in Path("skill/mao-situation-coach/references").glob("*-models.md")
)
assert models == 31
assert "31 个" in readme or "31个" in readme
assert "10 条" in readme or "10条" in readme
assert "16 项" in readme or "16项" in readme
PY
```

Expected: exit code 0.

- [ ] **Step 3: Scan for placeholders, secrets, and invalid formatting**

Run:

```bash
if rg -n 'T[B]D|T[O]DO|gho_|github_pat_|BEGIN (RSA|OPENSSH|EC) PRIVATE KEY' \
  README.md LICENSE skill tests docs/superpowers/specs/2026-08-01-mao-situation-coach-github-publication-design.md; then
  exit 1
fi
git diff --check
git status --short
```

Expected: no matches, no diff errors, and a clean status.

### Task 4: Create and Push the Private GitHub Repository

**Files:**
- Modify external state: GitHub repository `jingshao1992/mao-situation-coach`
- Modify local Git config: add remote `origin`

- [ ] **Step 1: Confirm GitHub authentication and target absence**

Run:

```bash
gh auth status
if gh repo view jingshao1992/mao-situation-coach >/dev/null 2>&1; then
  echo "repository already exists; stop and inspect before changing it"
  exit 1
fi
test -z "$(git remote)"
```

Expected: authenticated as `jingshao1992`, repository absent, and no local remotes.

- [ ] **Step 2: Create the private repository and add `origin`**

Run:

```bash
gh repo create jingshao1992/mao-situation-coach \
  --private \
  --source=. \
  --remote=origin \
  --description "基于《毛泽东选集》方法论的复杂局面分析与多轮思考 Skill"
```

Expected: repository URL is returned and `origin` points to `https://github.com/jingshao1992/mao-situation-coach.git`.

- [ ] **Step 3: Push the reviewed current commit as remote `main`**

Run:

```bash
git push origin HEAD:main
```

Expected: push succeeds and creates remote `main` at the reviewed current `HEAD`. This does not force-update the remote or configure the feature branch to track `origin/main`.

- [ ] **Step 4: Verify the remote publication state**

Run:

```bash
gh repo view jingshao1992/mao-situation-coach \
  --json nameWithOwner,visibility,defaultBranchRef,url
git fetch origin main
test "$(git rev-parse HEAD)" = "$(git rev-parse origin/main)"
git status --short --branch
```

Expected:

- `nameWithOwner` is `jingshao1992/mao-situation-coach`;
- `visibility` is `PRIVATE`;
- `defaultBranchRef.name` is `main`;
- the current reviewed `HEAD` and fetched `origin/main` SHAs are identical;
- the current feature worktree is clean.

The local `main` branch remains unchanged during publication. Fast-forward it and configure its `origin/main` tracking relationship during final branch integration, after reviewing the remote publication state.

## Plan Self-Review Results

- Spec coverage: README scope, installation, validation, MIT License, private visibility, remote creation, push, and remote verification each map to an explicit task.
- Placeholder scan: no unresolved placeholders or unspecified implementation steps remain.
- Path consistency: the installable source is always `skill/mao-situation-coach`, the GitHub owner/repository is always `jingshao1992/mao-situation-coach`, and the default branch is always `main`.
