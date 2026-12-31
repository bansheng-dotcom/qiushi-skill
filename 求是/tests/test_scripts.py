# -*- coding: utf-8 -*-
"""脚本单元测试（纯标准库 unittest，32 条）。

用法：python tests/test_scripts.py
"""
import os
import sys
import json
import tempfile
import unittest

SKILL = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sys.path.insert(0, os.path.join(SKILL, "scripts"))
import corpus            # noqa: E402
import corpus_search as CS   # noqa: E402
import archive_search as AS  # noqa: E402
import search_all as SA      # noqa: E402
import qiushi as QS          # noqa: E402

REF = os.path.join(SKILL, "references")


class TestCorpusResolve(unittest.TestCase):
    def test_01_resolve_finds_corpus(self):
        d = corpus.resolve()
        self.assertTrue(d and os.path.isfile(os.path.join(d, "index.json")))
        self.assertTrue(os.path.isdir(os.path.join(d, "volumes")))

    def test_02_is_corpus_marker(self):
        with tempfile.TemporaryDirectory() as td:
            self.assertFalse(corpus._is_corpus(td))
            os.makedirs(os.path.join(td, "volumes"))
            open(os.path.join(td, "index.json"), "w").write("{}")
            self.assertTrue(corpus._is_corpus(td))

    def test_03_env_override_priority(self):
        old = os.environ.get("QIUSHI_CORPUS")
        try:
            with tempfile.TemporaryDirectory() as td:
                os.makedirs(os.path.join(td, "volumes"))
                open(os.path.join(td, "index.json"), "w").write('{"articles":[]}')
                os.environ["QIUSHI_CORPUS"] = td
                self.assertEqual(os.path.abspath(corpus.resolve()), os.path.abspath(td))
        finally:
            if old is None:
                os.environ.pop("QIUSHI_CORPUS", None)
            else:
                os.environ["QIUSHI_CORPUS"] = old


class TestCorpusSearch(unittest.TestCase):
    def test_04_index_loaded(self):
        idx = CS.load_index()
        self.assertGreaterEqual(len(idx["articles"]), 380)
        self.assertIn("矛盾论", idx["articles"])

    def test_05_search_multi_terms(self):
        hits = CS.search(["没有调查", "发言权"], limit=5)
        self.assertTrue(any(h["id"].startswith("反对本本主义:") for h in hits))

    def test_06_search_volume_filter(self):
        hits = CS.search(["集中优势兵力"], volume="第四卷", limit=5)
        self.assertTrue(hits)
        self.assertTrue(all("第四卷" in h["volume"] for h in hits))

    def test_07_passage_valid(self):
        p = CS.passage("矛盾论:1")
        self.assertIsNotNone(p)
        self.assertIn("矛盾论", p["text"])
        self.assertIn("edition", p["meta"])

    def test_08_passage_invalid(self):
        self.assertIsNone(CS.passage("矛盾论:999999"))
        self.assertIsNone(CS.passage("不存在的篇名:1"))
        self.assertIsNone(CS.passage("badformat"))

    def test_09_quote_punctuation_insensitive(self):
        hits = CS.quote_check("你要知道梨子的滋味，你就得变革梨子，亲口吃一吃")
        self.assertTrue(any(h["slug"] == "实践论" for h in hits))

    def test_10_quote_ellipsis_segments(self):
        hits = CS.quote_check("实践、认识、再实践、再认识……循环往复以至无穷")
        self.assertTrue(hits)

    def test_11_quote_misattributed_rejected(self):
        self.assertEqual(CS.quote_check("把朋友搞得多多的，把敌人搞得少少的"), [])

    def test_12_quote_hit_has_volume_edition(self):
        hits = CS.quote_check("没有调查，没有发言权")
        self.assertTrue(hits)
        self.assertIn("volume", hits[0])
        self.assertIn("edition", hits[0])

    def test_13_clean_normalization(self):
        self.assertEqual(CS._clean("‘那末’ 没有〔1〕标点！"), "那么没有标点")
        self.assertEqual(CS._clean("甚麽"), "什么")

    def test_14_validate_ok(self):
        r = CS.validate()
        self.assertTrue(r["ok"], r["issues"])


class TestArchiveAndSemantic(unittest.TestCase):
    def test_15_archive_scopes_exist(self):
        for sc in ("patterns", "method-cards", "mzt", "product", "wisdom", "cross"):
            self.assertIn(sc, AS.SCOPES)
            self.assertTrue(AS._scope_paths([sc]))

    def test_16_archive_search_hits(self):
        hits = AS.search(["集中兵力"], ["patterns"], limit=3)
        self.assertTrue(hits)
        self.assertTrue(hits[0]["file"].endswith(".md"))
        self.assertGreater(hits[0]["line"], 0)

    def test_17_archive_titles_hits(self):
        hits = AS.titles(["矛盾"], ["method-cards"], limit=5)
        self.assertTrue(hits)

    def test_18_search_all_corpus(self):
        hits = SA.search("没有调查 发言权", scope="corpus", top=5)
        self.assertTrue(hits)
        self.assertTrue(any("求是原文库" in h["file"] for h in hits))

    def test_19_search_all_patterns(self):
        hits = SA.search("集中兵力", scope="patterns", top=3)
        self.assertTrue(hits)
        self.assertTrue(any("patterns" in h["file"] for h in hits))


class TestIndexes(unittest.TestCase):
    def test_20_generated_indexes(self):
        checks = [
            ("modules/产品决策.md", ["PB-INDEX", "36 个产品场景手册索引"]),
            ("modules/创业顾问-条目索引.md", ["109 条", "mx-1-01"]),
            ("modules/跨学科模型-速查表.md", ["189 条速查表", "学科分布"]),
            ("methods/00-方法索引.md", ["45 条方法条目", "核心问句", "详解文件"]),
            ("methods/01-认识与事实.md", ["事实·认识论", "做法", "实事求是核查表"]),
            ("methods/02-矛盾与定性.md", ["矛盾分析法", "核心问句"]),
            ("methods/90-MZT专论23篇.md", ["矛盾分析法", "从关系和运动理解事物"]),
            ("knowledge/产品-36场景手册.md", ["36 场景", "需求分析与优先级"]),
            ("knowledge/创业-109条详解.md", ["mx-1-01", "中国社会各阶级的分析"]),
            ("knowledge/跨学科-189模型与理论根基.md", ["商品二重性", "189"]),
            ("knowledge/多专家-10位专家.md", ["张小龙", "芒格"]),
            ("patterns/DZ.md", ["DZ-04", "集中兵力"]),
            ("routing/深库导航.md", ["methods", "knowledge", "patterns"]),
            ("routing/口径统一表.md", ["跨库口径统一表", "引不引原文"]),
            ("routing/原文库地图.md", ["399 篇", "什么不在库里", "致徐特立同志的信"]),
            ("core/11-思维引擎与决策工作流.md", ["十二个动作", "做预判的 10 步", "13 问"]),
            ("core/12-名篇推理链.md", ["《论持久战》", "搬到今天", "《论十大关系》"]),
            ("routing/思维模式卡速查.md", ["393 张", "按处境选卡", "DZ-04"]),
            ("routing/终身参谋方法卡28.md", ["实践—认识循环", "定关节与最低目标", "根据地与波浪式推进"]),
            ("routing/决策案例速查.md", ["辽沈战役", "可搬用机制", "十二个案例反复出现的机制"]),
            ("modules/多专家会诊-专家卡速查.md", ["张小龙", "芒格", "对撞"]),
            ("templates/写作样例.md", ["示例一", "反例", "可复用检查表"]),
            ("routing/库外引文清单.md", ["《毛泽东年谱》", "库外引文一律不加引号", "未核原文"]),
            ("modules/多专家会诊.md", ["ZH-INDEX", "问题类型 → 专家匹配速查"]),
        ]
        for rel, needles in checks:
            p = os.path.join(REF, rel)
            self.assertTrue(os.path.exists(p), rel)
            with open(p, encoding="utf-8") as _fp:
                text = _fp.read()
            for n in needles:
                self.assertIn(n, text, f"{rel} 缺少 {n}")


class TestQiushiFlow(unittest.TestCase):
    """v2.1.0 新增：连续性档案 / 训练进度 / 协议层自检。"""

    def _set_root(self, td):
        old = os.environ.get("QIUSHI_FLOW_ROOT")
        os.environ["QIUSHI_FLOW_ROOT"] = td

        def restore():
            if old is None:
                os.environ.pop("QIUSHI_FLOW_ROOT", None)
            else:
                os.environ["QIUSHI_FLOW_ROOT"] = old
        self.addCleanup(restore)

    def test_21_flow_root_env(self):
        with tempfile.TemporaryDirectory() as td:
            self._set_root(td)
            self.assertEqual(os.path.abspath(QS.flow_root()), os.path.abspath(td))

    def test_22_profile_set_get(self):
        with tempfile.TemporaryDirectory() as td:
            self._set_root(td)
            QS.set_profile(goal="测试目标", constraints="每周5小时", preference="直接")
            p = QS.get_profile()
            self.assertEqual(p["goal"], "测试目标")
            self.assertEqual(p["constraints"], "每周5小时")

    def test_23_decision_review_roundtrip(self):
        with tempfile.TemporaryDirectory() as td:
            self._set_root(td)
            d = QS.add_decision("要不要做", "有条件可行", "先试点", "假设X", "2026-02-01")
            self.assertTrue(d["id"].startswith("D-"))
            self.assertEqual(len(QS.list_decisions()), 1)
            r = QS.add_review("试点达到指标", "判断层：预期偏高", "降目标", d["id"])
            self.assertTrue(r["id"].startswith("R-"))
            self.assertEqual(len(QS.list_reviews()), 1)
            c = QS.context()
            self.assertEqual(c["recent_decisions"][0]["id"], d["id"])

    def test_24_training_progress(self):
        with tempfile.TemporaryDirectory() as td:
            self._set_root(td)
            QS.train_start(1)
            st = QS.train_complete(1, "完成")
            self.assertIn(1, st["completed_weeks"])
            self.assertEqual(QS.train_status()["current_week"], 1)

    def test_25_protocol_layer_ok(self):
        self.assertEqual(QS.check_layer(), [])

    def test_26_schemas_loadable(self):
        sdir = os.path.join(REF, "schemas")
        files = [f for f in os.listdir(sdir) if f.endswith(".json")]
        self.assertGreaterEqual(len(files), 5)
        for f in files:
            json.load(open(os.path.join(sdir, f), encoding="utf-8"))

    def test_27_index_files_valid(self):
        for f in ("module_catalog.json", "trigger_map.json"):
            d = json.load(open(os.path.join(REF, "index", f), encoding="utf-8"))
            self.assertIsInstance(d, dict)

    def test_31_full_layer(self):
        fdir = os.path.join(REF, "full")
        self.assertTrue(os.path.isdir(fdir))
        files = [f for f in os.listdir(fdir) if f.endswith(".md") and not f.startswith("00-")]
        self.assertGreaterEqual(len(files), 27)
        d = json.load(open(os.path.join(REF, "index", "full_absorb.json"), encoding="utf-8"))
        self.assertGreaterEqual(d["total"]["out_kb"], d["total"]["know_kb"])
        bad = [r["repo"] for r in d["repos"] if r.get("ratio") is not None and r["ratio"] < 1.0]
        self.assertEqual(bad, [])

    def test_32_converge(self):
        d = json.load(open(os.path.join(REF, "index", "converge_map.json"), encoding="utf-8"))
        self.assertGreaterEqual(d["generated_methods"], 45)
        self.assertEqual(len(d["methods"]), 45)
        tbl = os.path.join(REF, "routing", "求同存异表.md")
        self.assertTrue(os.path.exists(tbl))
        self.assertIn("取异规则", open(tbl, encoding="utf-8").read())


if __name__ == "__main__":
    unittest.main(verbosity=2)
