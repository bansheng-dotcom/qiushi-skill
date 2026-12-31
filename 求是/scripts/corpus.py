# -*- coding: utf-8 -*-
"""定位《毛泽东著作》原文库（独立于技能目录，供检索与核对引用）。

原文库放在 GitHub 仓库 `bansheng-dotcom/qiushi-skill` 的 `求是原文库/` 目录
（内含 index.json + volumes/）。找不到本地副本时，按需稀疏克隆到本地缓存
（默认 ~/.cache/求是原文库），之后每次检索直接读缓存。

解析顺序：
1. 环境变量 QIUSHI_CORPUS 指向的本地目录（最高优先级）
2. 远端仓库（默认 bansheng-dotcom/qiushi-skill 的 求是原文库/）；
   已缓存则直接用缓存，未缓存则拉取
3. 本地兜底：技能目录的上级 / 上上级 / 当前工作目录及其上级下的 求是原文库
4. 技能目录内的 corpus/（兼容把语料一并打包的情况）

可选环境变量：
- QIUSHI_CORPUS_REPO   语料仓库地址（默认 https://github.com/bansheng-dotcom/qiushi-skill.git；
                       设为 off 可禁用远端、只用本地）
- QIUSHI_CORPUS_SUBDIR 原文库在仓库里的子目录名（默认 求是原文库）
- QIUSHI_CORPUS_UPDATE 设为 1 时，先从远端更新缓存再返回
- QIUSHI_CACHE         缓存目录（默认 ~/.cache/求是原文库）

直接运行本脚本会打印解析到的语料目录，便于排查：
  python scripts/corpus.py
"""
import os
import sys

_MARKER = "index.json"

DEFAULT_CORPUS_REPO = "https://github.com/bansheng-dotcom/qiushi-skill.git"
DEFAULT_CORPUS_SUBDIR = "求是原文库"


def _is_corpus(path):
    if not path or not os.path.isdir(path):
        return False
    return os.path.isfile(os.path.join(path, _MARKER)) and os.path.isdir(os.path.join(path, "volumes"))


def skill_root():
    return os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def _candidates():
    env = os.environ.get("QIUSHI_CORPUS", "").strip()
    if env:
        yield env
    root = skill_root()
    parent = os.path.dirname(root)
    grand = os.path.dirname(parent)
    cwd = os.getcwd()
    for base in (parent, grand, cwd, os.path.dirname(cwd), root):
        yield os.path.join(base, "求是原文库")
        yield os.path.join(base, "corpus")


def _cache_dir():
    return os.environ.get("QIUSHI_CACHE", "").strip() or os.path.join(
        os.path.expanduser("~"), ".cache", "求是原文库")


def _git_env():
    """让 git 子进程走系统代理（环境变量优先，其次系统/注册表代理）。"""
    env = dict(os.environ)
    env.setdefault("GIT_TERMINAL_PROMPT", "0")
    try:
        import urllib.request
        proxies = urllib.request.getproxies() or {}
    except Exception:
        proxies = {}
    for scheme in ("http", "https"):
        url = proxies.get(scheme)
        if url and not env.get(scheme + "_proxy") and not env.get(scheme.upper() + "_PROXY"):
            env[scheme + "_proxy"] = url
    return env


def _run(cmd, env, timeout=600):
    import subprocess
    return subprocess.run(cmd, check=True, env=env, timeout=timeout,
                          stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)


def _remote_corpus():
    """从远端仓库按需拉取原文库（稀疏检出子目录）到本地缓存。"""
    repo = os.environ.get("QIUSHI_CORPUS_REPO")
    if repo is None:
        repo = DEFAULT_CORPUS_REPO
    repo = repo.strip()
    if repo.lower() in ("", "0", "none", "off"):
        return None
    subdir = os.environ.get("QIUSHI_CORPUS_SUBDIR", "").strip() or DEFAULT_CORPUS_SUBDIR
    cache = _cache_dir()
    # 兼容：缓存仓库本身就是原文库（repo 直接指向原文库仓库）
    if _is_corpus(cache):
        return os.path.abspath(cache)
    target = os.path.join(cache, subdir)
    env = _git_env()
    update = os.environ.get("QIUSHI_CORPUS_UPDATE", "").strip() in ("1", "true", "yes")
    try:
        os.makedirs(os.path.dirname(cache) or ".", exist_ok=True)
        if os.path.isdir(os.path.join(cache, ".git")):
            if not _is_corpus(target):
                _run(["git", "-C", cache, "sparse-checkout", "set", subdir], env, timeout=300)
                if not _is_corpus(target):
                    _run(["git", "-C", cache, "pull", "--ff-only"], env)
            elif update:
                _run(["git", "-C", cache, "pull", "--ff-only"], env)
        else:
            _run(["git", "clone", "--depth", "1", "--filter=blob:none", "--sparse",
                  repo, cache], env)
            _run(["git", "-C", cache, "sparse-checkout", "set", subdir], env, timeout=300)
    except Exception as e:
        sys.stderr.write(f"[corpus] 从仓库拉取原文库失败：{e}\n")
    if _is_corpus(target):
        return os.path.abspath(target)
    if _is_corpus(cache):
        return os.path.abspath(cache)
    return None


def resolve():
    # 1) 显式指定的本地目录
    env = os.environ.get("QIUSHI_CORPUS", "").strip()
    if env and _is_corpus(env):
        return os.path.abspath(env)
    # 2) 远端仓库（默认 GitHub 上的 bansheng-dotcom/qiushi-skill → 求是原文库/）
    d = _remote_corpus()
    if d:
        return d
    # 3) 本地同级目录兜底
    for c in _candidates():
        if _is_corpus(c):
            return os.path.abspath(c)
    return None


def require():
    d = resolve()
    if d:
        return d
    sys.stderr.write(
        "未找到原文库 求是原文库。\n"
        "请确认能访问仓库 " + DEFAULT_CORPUS_REPO + "，"
        "或用环境变量 QIUSHI_CORPUS 指向本地原文库目录。\n")
    return None


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8")
        except Exception:
            pass
    d = resolve()
    if d:
        print(d)
        print("语料可用：index.json + volumes/ 就位")
    else:
        print("未找到 求是原文库")
        print("候选路径：")
        for c in _candidates():
            print("  -", os.path.abspath(c))
