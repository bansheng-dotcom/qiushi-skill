# -*- coding: utf-8 -*-
"""求是 · 连续性档案与训练 CLI（离线、零依赖、纯标准库）。

覆盖：用户档案 / 决策日志 / 复盘记录 / 训练进度 / 索引构建。

用法（在技能根目录执行）：
  python scripts/qiushi.py context
  python scripts/qiushi.py profile show
  python scripts/qiushi.py profile set --goal "..." --constraints "..." --preference "..." --stage "..."
  python scripts/qiushi.py decision add --question "..." --verdict "有条件可行" --action "..." --assumption "..." --review-date 2026-01-15
  python scripts/qiushi.py decision list --top 10
  python scripts/qiushi.py review add --decision-id D-20260101-001 --outcome "..." --root-cause "..." --next "..."
  python scripts/qiushi.py review list --top 10
  python scripts/qiushi.py train status
  python scripts/qiushi.py train start --week 1
  python scripts/qiushi.py train complete --week 1 --note "..."
  python scripts/qiushi.py index build
  python scripts/qiushi.py check

数据根：环境变量 QIUSHI_FLOW_ROOT；未设置时用 ~/.qiushi-flow
（见 references/protocols/continuity.md）。
"""
import argparse
import datetime
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SKILL_ROOT = os.path.abspath(os.path.join(HERE, ".."))
REF = os.path.join(SKILL_ROOT, "references")

VERDICTS = ("可行", "有条件可行", "暂不可行", "不可行")


def _reconf():
    for s in (sys.stdout, sys.stderr):
        try:
            s.reconfigure(encoding="utf-8")
        except Exception:
            pass


def today():
    return datetime.date.today().strftime("%Y-%m-%d")


def flow_root():
    r = os.environ.get("QIUSHI_FLOW_ROOT")
    if r:
        return os.path.abspath(r)
    return os.path.join(os.path.expanduser("~"), ".qiushi-flow")


def _p(name):
    return os.path.join(flow_root(), name)


def _load(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def _save(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def _read_jsonl(path):
    out = []
    if not os.path.exists(path):
        return out
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                out.append(json.loads(line))
            except Exception:
                continue
    return out


def _append_jsonl(path, rec):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------- profile
def get_profile():
    return _load(_p("user.json"), {})


def set_profile(goal=None, constraints=None, preference=None, stage=None, note=None):
    prof = get_profile()
    if goal is not None:
        prof["goal"] = goal
    if constraints is not None:
        prof["constraints"] = constraints
    if preference is not None:
        prof["preference"] = preference
    if stage is not None:
        prof["stage"] = stage
    if note is not None:
        prof["note"] = note
    prof["updated"] = today()
    _save(_p("user.json"), prof)
    return prof


# ---------------------------------------------------------------- decisions
def add_decision(question, verdict, action, assumption="", review_date=""):
    path = _p("decisions.jsonl")
    day = today().replace("-", "")
    seq = sum(1 for r in _read_jsonl(path) if r.get("id", "").startswith(f"D-{day}-")) + 1
    rec = {
        "id": f"D-{day}-{seq:03d}",
        "date": today(),
        "question": question,
        "verdict": verdict,
        "assumption": assumption,
        "action": action,
        "review_date": review_date,
    }
    _append_jsonl(path, rec)
    state = _load(_p("state.json"), {})
    state["last_decision"] = rec["id"]
    state["updated"] = today()
    _save(_p("state.json"), state)
    return rec


def list_decisions(top=10):
    return _read_jsonl(_p("decisions.jsonl"))[-top:]


# ---------------------------------------------------------------- reviews
def add_review(outcome, root_cause, next_step="", decision_id=""):
    path = _p("reviews.jsonl")
    day = today().replace("-", "")
    seq = sum(1 for r in _read_jsonl(path) if r.get("id", "").startswith(f"R-{day}-")) + 1
    rec = {
        "id": f"R-{day}-{seq:03d}",
        "date": today(),
        "decision_id": decision_id,
        "outcome": outcome,
        "root_cause": root_cause,
        "next": next_step,
    }
    _append_jsonl(path, rec)
    state = _load(_p("state.json"), {})
    state["last_review"] = rec["id"]
    state["updated"] = today()
    _save(_p("state.json"), state)
    return rec


def list_reviews(top=10):
    return _read_jsonl(_p("reviews.jsonl"))[-top:]


# ---------------------------------------------------------------- training
def train_status():
    return _load(_p("training.json"), {"level": "L0", "current_week": 0,
                                       "completed_weeks": [], "log": []})


def train_start(week):
    st = train_status()
    st["current_week"] = int(week)
    st.setdefault("log", []).append({"date": today(), "week": int(week), "event": "start", "note": ""})
    _save(_p("training.json"), st)
    return st


def train_complete(week, note=""):
    st = train_status()
    w = int(week)
    if w not in st.setdefault("completed_weeks", []):
        st["completed_weeks"].append(w)
    st["completed_weeks"].sort()
    st["level"] = "L0" if not st["completed_weeks"] else f"L{min(4, (len(st['completed_weeks']) + 1) // 2)}"
    st.setdefault("log", []).append({"date": today(), "week": w, "event": "complete", "note": note})
    _save(_p("training.json"), st)
    return st


# ---------------------------------------------------------------- context
def context():
    prof = get_profile()
    decisions = list_decisions(5)
    reviews = list_reviews(5)
    st = train_status()
    state = _load(_p("state.json"), {})
    return {"profile": prof, "recent_decisions": decisions,
            "recent_reviews": reviews, "training": st, "state": state}


def render_context(c):
    lines = ["==== 求是 · 档案摘要 ===="]
    p = c.get("profile", {})
    if p:
        lines.append(f"目标：{p.get('goal', '（未填）')}")
        lines.append(f"约束：{p.get('constraints', '（未填）')}")
        lines.append(f"偏好：{p.get('preference', '（未填）')}")
        lines.append(f"阶段：{p.get('stage', '（未填）')}")
    else:
        lines.append("（还没有用户档案：可先问「最想解决的那件事是什么」）")
    st = c.get("training", {})
    lines.append(f"训练：级别 {st.get('level', 'L0')}；当前周 {st.get('current_week', 0)}；已完成 {st.get('completed_weeks', [])}")
    ds = c.get("recent_decisions", [])
    lines.append(f"最近决策：{len(ds)} 条")
    for d in ds[-3:]:
        lines.append(f"  - {d.get('id')} [{d.get('verdict')}] {d.get('question')}")
    rs = c.get("recent_reviews", [])
    lines.append(f"最近复盘：{len(rs)} 条")
    for r in rs[-3:]:
        lines.append(f"  - {r.get('id')} 结果：{r.get('outcome')}｜根因：{r.get('root_cause')}")
    return "\n".join(lines)


# ---------------------------------------------------------------- index
def _parse_frontmatter(text):
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if not m:
        return {}
    out = {}
    for line in m.group(1).splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        k, v = k.strip(), v.strip()
        if v.startswith("[") and v.endswith("]"):
            inner = v[1:-1].strip()
            if "（" in inner:  # 括号里含逗号的单条说明
                out[k] = [inner]
            else:
                out[k] = [x.strip() for x in inner.split(",") if x.strip()]
        elif v.isdigit():
            out[k] = int(v)
        else:
            out[k] = v
    return out


def build_index():
    idx_dir = os.path.join(REF, "index")
    os.makedirs(idx_dir, exist_ok=True)

    # 1) module_catalog.json
    kinds = ["core", "methods", "knowledge", "modules", "patterns", "protocols",
             "routing", "decision_trees", "templates", "schemas"]
    items, counts = [], {}
    for kind in kinds:
        base = os.path.join(REF, kind)
        if not os.path.isdir(base):
            continue
        n = 0
        for f in sorted(os.listdir(base)):
            fp = os.path.join(base, f)
            if not os.path.isfile(fp):
                continue
            n += 1
            rel = os.path.relpath(fp, REF).replace(os.sep, "/")
            try:
                raw = open(fp, encoding="utf-8").read()
                lines = len(raw.splitlines())
            except Exception:
                lines = 0
            items.append({"path": rel, "kind": kind, "name": os.path.splitext(f)[0],
                          "bytes": os.path.getsize(fp), "lines": lines})
        counts[kind] = n
    catalog = {"generated": today(), "counts": counts, "total": len(items), "items": items}
    _save(os.path.join(idx_dir, "module_catalog.json"), catalog)

    # 2) trigger_map.json（来自 protocols 的 frontmatter）
    tmap = {}
    pdir = os.path.join(REF, "protocols")
    if os.path.isdir(pdir):
        for f in sorted(os.listdir(pdir)):
            if not f.endswith(".md") or f.startswith("00-"):
                continue
            t = open(os.path.join(pdir, f), encoding="utf-8").read()
            fm = _parse_frontmatter(t)
            pid = fm.get("protocol_id")
            if pid:
                tmap[pid] = {"file": f"protocols/{f}", "title": fm.get("title", ""),
                             "priority": fm.get("priority", 0), "load_when": fm.get("load_when", ""),
                             "triggers": fm.get("triggers", [])}
    _save(os.path.join(idx_dir, "trigger_map.json"), {"generated": today(), "protocols": tmap})

    # 3) coverage 索引已移除（不再维护来源对照）
    return {"module_catalog": len(items), "trigger_map": len(tmap)}


def check_layer():
    """轻量自检：协议 / schema / index / training 是否齐。返回问题列表。"""
    issues = []
    pdir = os.path.join(REF, "protocols")
    n = 0
    if not os.path.isdir(pdir):
        issues.append("缺少 references/protocols/")
    else:
        for f in sorted(os.listdir(pdir)):
            if not f.endswith(".md") or f.startswith("00-"):
                continue
            t = open(os.path.join(pdir, f), encoding="utf-8").read()
            fm = _parse_frontmatter(t)
            for k in ("protocol_id", "title", "triggers", "priority", "load_when"):
                if k not in fm:
                    issues.append(f"protocols/{f} frontmatter 缺 {k}")
            if "## 契约" not in t or "失败条件" not in t:
                issues.append(f"protocols/{f} 缺契约/失败条件")
            n += 1
    if n < 10:
        issues.append(f"协议数量偏少：{n}")
    sdir = os.path.join(REF, "schemas")
    if not os.path.isdir(sdir):
        issues.append("缺少 references/schemas/")
    else:
        for f in sorted(os.listdir(sdir)):
            if f.endswith(".json"):
                try:
                    json.load(open(os.path.join(sdir, f), encoding="utf-8"))
                except Exception as e:
                    issues.append(f"schemas/{f} JSON 无效：{e}")
    idir = os.path.join(REF, "index")
    for f in ("module_catalog.json", "trigger_map.json"):
        fp = os.path.join(idir, f)
        if not os.path.exists(fp):
            issues.append(f"缺少 references/index/{f}（运行 qiushi.py index build）")
        else:
            try:
                json.load(open(fp, encoding="utf-8"))
            except Exception as e:
                issues.append(f"index/{f} JSON 无效：{e}")
    tdir = os.path.join(SKILL_ROOT, "training")
    if not os.path.isdir(tdir):
        issues.append("缺少 training/")
    else:
        for i in range(1, 9):
            if not any(fn.startswith(f"第0{i}周") for fn in os.listdir(tdir)):
                issues.append(f"training/ 缺少第 {i} 周周包")
    return issues


# ---------------------------------------------------------------- CLI
def main(argv=None):
    _reconf()
    ap = argparse.ArgumentParser(prog="qiushi")
    sub = ap.add_subparsers(dest="cmd")

    sub.add_parser("context")

    p_prof = sub.add_parser("profile")
    p_prof.add_argument("action", choices=["show", "set"])
    p_prof.add_argument("--goal"); p_prof.add_argument("--constraints")
    p_prof.add_argument("--preference"); p_prof.add_argument("--stage"); p_prof.add_argument("--note")

    p_dec = sub.add_parser("decision")
    p_dec.add_argument("action", choices=["add", "list"])
    p_dec.add_argument("--question"); p_dec.add_argument("--verdict", choices=VERDICTS)
    p_dec.add_argument("--action_text", dest="act"); p_dec.add_argument("--assumption")
    p_dec.add_argument("--review-date", dest="review_date", default="")
    p_dec.add_argument("--top", type=int, default=10)

    p_rev = sub.add_parser("review")
    p_rev.add_argument("action", choices=["add", "list"])
    p_rev.add_argument("--decision-id", dest="decision_id", default="")
    p_rev.add_argument("--outcome"); p_rev.add_argument("--root-cause", dest="root_cause")
    p_rev.add_argument("--next", dest="next_"); p_rev.add_argument("--top", type=int, default=10)

    p_tr = sub.add_parser("train")
    p_tr.add_argument("action", choices=["status", "start", "complete"])
    p_tr.add_argument("--week", type=int); p_tr.add_argument("--note", default="")

    p_idx = sub.add_parser("index")
    p_idx.add_argument("action", choices=["build"])

    sub.add_parser("check")

    a = ap.parse_args(argv)

    if a.cmd == "context":
        print(render_context(context()))
    elif a.cmd == "profile":
        if a.action == "show":
            print(json.dumps(get_profile(), ensure_ascii=False, indent=1))
        else:
            prof = set_profile(goal=a.goal, constraints=a.constraints, preference=a.preference,
                               stage=a.stage, note=a.note)
            print("[档案] 已保存 →", _p("user.json"))
            print(json.dumps(prof, ensure_ascii=False))
    elif a.cmd == "decision":
        if a.action == "add":
            if not (a.question and a.verdict and a.act):
                raise SystemExit("decision add 需要 --question --verdict --action")
            rec = add_decision(a.question, a.verdict, a.act, a.assumption or "", a.review_date or "")
            print("[决策] 已记录：", rec["id"])
            print(json.dumps(rec, ensure_ascii=False))
        else:
            for r in list_decisions(a.top):
                print(f"{r.get('id')}  {r.get('date')}  [{r.get('verdict')}]  {r.get('question')}")
    elif a.cmd == "review":
        if a.action == "add":
            if not (a.outcome and a.root_cause):
                raise SystemExit("review add 需要 --outcome --root-cause（可加 --decision-id --next）")
            rec = add_review(a.outcome, a.root_cause, a.next_ or "", a.decision_id or "")
            print("[复盘] 已记录：", rec["id"])
            print(json.dumps(rec, ensure_ascii=False))
        else:
            for r in list_reviews(a.top):
                print(f"{r.get('id')}  {r.get('date')}  {r.get('outcome')} ｜ {r.get('root_cause')}")
    elif a.cmd == "train":
        if a.action == "status":
            st = train_status()
            print(f"级别 {st.get('level', 'L0')}｜当前周 {st.get('current_week', 0)}｜已完成 {st.get('completed_weeks', [])}")
        elif a.action == "start":
            if not a.week:
                raise SystemExit("train start 需要 --week N")
            st = train_start(a.week)
            print(f"[训练] 开始第 {a.week} 周（当前周 {st['current_week']}）")
        else:
            if not a.week:
                raise SystemExit("train complete 需要 --week N")
            st = train_complete(a.week, a.note or "")
            print(f"[训练] 第 {a.week} 周已完成（级别 {st['level']}）")
    elif a.cmd == "index":
        r = build_index()
        print(f"[索引] module_catalog={r['module_catalog']}｜trigger_map={r['trigger_map']}")
    elif a.cmd == "check":
        issues = check_layer()
        if issues:
            print(f"[自检] 未通过（{len(issues)} 项）")
            for i in issues:
                print("  ✗", i)
            sys.exit(1)
        print("[自检] 协议层 / schemas / index / training 齐全 ✓")
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
