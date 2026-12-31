# -*- coding: utf-8 -*-
"""定位《毛泽东著作》原文库（独立于技能目录，供检索与核对引用）。

原文库默认放在技能同级目录：<技能目录>/../求是原文库
（内含 index.json + volumes/）。

解析顺序：
1. 环境变量 QIUSHI_CORPUS 指向的目录（最高优先级）
2. 技能目录的上级 / 上上级 / 当前工作目录及其上级下的 求是原文库
3. 技能目录内的 corpus/（兼容把语料一并打包的情况）

可选环境变量：
- QIUSHI_CORPUS_REPO  语料仓库地址；找不到本地语料时尝试浅克隆到缓存目录
- QIUSHI_CACHE        克隆缓存目录（默认 ~/.cache/求是原文库）

直接运行本脚本会打印解析到的语料目录，便于排查：
  python scripts/corpus.py
"""
import os
import sys

_MARKER = "index.json"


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


def resolve():
    for c in _candidates():
        if _is_corpus(c):
            return os.path.abspath(c)
    # 可选：按需浅克隆到缓存
    repo = os.environ.get("QIUSHI_CORPUS_REPO", "").strip()
    if repo:
        cache = os.environ.get("QIUSHI_CACHE") or os.path.join(
            os.path.expanduser("~"), ".cache", "求是原文库")
        if _is_corpus(cache):
            return os.path.abspath(cache)
        try:
            import subprocess
            os.makedirs(os.path.dirname(cache) or ".", exist_ok=True)
            subprocess.run(["git", "clone", "--depth", "1", repo, cache], check=True)
            if _is_corpus(cache):
                return os.path.abspath(cache)
        except Exception as e:  # 克隆失败不致命，交由调用方提示
            sys.stderr.write(f"[corpus] 克隆原文库失败：{e}\n")
    return None


def require():
    d = resolve()
    if d:
        return d
    sys.stderr.write(
        "未找到原文库 求是原文库。\n"
        "请确认原文库位于技能同级目录，或设置环境变量 QIUSHI_CORPUS 指向它。\n")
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
