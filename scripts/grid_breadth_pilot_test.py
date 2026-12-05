"""grid_breadth_pilot.py 单元测试：python3 -m unittest scripts/grid_breadth_pilot_test.py"""
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import grid_b20 as G  # noqa: E402
import grid_breadth_pilot as P  # noqa: E402

XML = b"""<?xml version="1.0" encoding="UTF-8"?>
<ETFDefinition><Version>1</Version><FundInstrumentID>588000</FundInstrumentID><UnderlyingIndex>000688</UnderlyingIndex>
<TradingDay>20261204</TradingDay><PreTradingDay>20261203</PreTradingDay><RecordNumber>{n}</RecordNumber><ComponentList>
<Component><InstrumentID>688981</InstrumentID><InstrumentName>A</InstrumentName><Quantity>100</Quantity><SubstitutionFlag>1</SubstitutionFlag></Component>
<Component><InstrumentID>688041</InstrumentID><InstrumentName>B</InstrumentName><Quantity>0</Quantity><SubstitutionFlag>2</SubstitutionFlag></Component>
<Component><InstrumentID>159900</InstrumentID><InstrumentName>CASH</InstrumentName><Quantity>0</Quantity><SubstitutionFlag>2</SubstitutionFlag></Component>
</ComponentList></ETFDefinition>"""


class AmcPcf(unittest.TestCase):
    def test_parse_and_verify(self):
        x = P.parse_amc_xml(XML.replace(b"{n}", b"3"))
        bk, why = P.verify_amc(x, "588000", "000688", "2026-12-04")
        self.assertIsNone(why)
        # 现金占位剔除；零股数、必须现金替代的股票仍是成员
        self.assertEqual(bk["codes"], ["688041", "688981"])
        self.assertEqual((bk["declared"], bk["qty0"], bk["must_cash"]), (3, 2, 2))

    def test_reject(self):
        good = P.parse_amc_xml(XML.replace(b"{n}", b"3"))
        self.assertIn("成分数", P.verify_amc(P.parse_amc_xml(XML.replace(b"{n}", b"4")), "588000", "000688", "2026-12-04")[1])
        self.assertIn("文件日期", P.verify_amc(good, "588000", "000688", "2026-12-03")[1])   # 不能拿别的日子的清单
        self.assertIn("目标指数", P.verify_amc(good, "588000", "000852", "2026-12-04")[1])
        self.assertIn("基金代码", P.verify_amc(good, "588080", "000688", "2026-12-04")[1])
        self.assertIn("根节点", P.verify_amc({**good, "root": "SSEPortfolioCompositionFile"}, "588000", "000688", "2026-12-04")[1])


D = [f"2026-03-{d:02d}" for d in range(2, 12)]  # 10 个合成交易日


def day_rows(seq):
    """seq: [(收盘, 涨跌幅%)] 按 D 对齐；None = 当日无行。"""
    return {d: ({"X": list(r)} if r else {}) for d, r in zip(D, seq)}


class Series(unittest.TestCase):
    def test_flat_runs_are_suspected_unless_tencent_traded(self):
        seq = [(10, 0), (10, 0), (10, 0), (10.5, 5), (10.5, 0), (11, 4.761904761905), (11, 0), (11, 0), (11.2, 1.818181818182), (11.2, 0)]
        S = P.build_series("X", D, day_rows(seq), {})
        # 连续两天及以上平盘（含首日之后的 D[1], D[2]；D[6], D[7]）记疑似停牌缺失；孤立一天（D[4], D[9]）按平盘计
        self.assertEqual(S["suspected"], [D[1], D[2], D[6], D[7]])
        self.assertNotIn(D[1], S["adj"]); self.assertIn(D[4], S["adj"]); self.assertIn(D[9], S["adj"])
        # 腾讯有成交且收盘一致 → 真实平盘；收盘不一致 → 仍缺失
        T = P.build_series("X", D, day_rows(seq), {}, traded={D[1]: 10.0, D[2]: 10.0, D[6]: 11.0, D[7]: 11.01})
        self.assertEqual(T["flat_ok"], [D[1], D[2], D[6]]); self.assertEqual(T["suspected"], [D[7]])
        self.assertEqual(P.tx_traded([[D[0], "1", "10.0", "1", "1", "0.000"], [D[1], "1", "10.0", "1", "1", "5.000"]]), {D[1]: 10.0})

    def test_event_check_and_back_adjust(self):
        # D[3] 除息 1 元：交易所前收 9 = 10 − 1，与东财事件一致 → 照常计入，后复权连续
        seq = [(10, 1), (10.2, 2), (10, -1.960784313725), (9.18, 2), (9.27, 0.980392156863)] + [None] * 5
        S = P.build_series("X", D, day_rows(seq), {"X": {D[3]: (1.0, 0.0)}})
        self.assertEqual(S["bad_ev"], []); self.assertEqual(S["diff_div"], [])
        self.assertAlmostEqual(S["adj"][D[3]] / S["adj"][D[2]], 1.02)
        # 没有事件却前收 ≠ 前一日收盘 → 未核实
        self.assertEqual(P.build_series("X", D, day_rows(seq), {})["bad_ev"], [D[3]])
        # 差异化分红：名义派 1 元，交易所隐含派现 0.97（90%~100%）→ 照计并标注；隐含 0.5 → 未核实
        seq2 = [(10, 1), (10.2, 2), (10, -1.960784313725), (9.21, 1.993355481728)] + [None] * 6
        S2 = P.build_series("X", D, day_rows(seq2), {"X": {D[3]: (1.0, 0.0)}})
        self.assertEqual((S2["bad_ev"], S2["diff_div"]), ([], [D[3]]))
        seq3 = [(10, 1), (10.2, 2), (10, -1.960784313725), (9.69, 2)] + [None] * 6
        self.assertEqual(P.build_series("X", D, day_rows(seq3), {"X": {D[3]: (1.0, 0.0)}})["bad_ev"], [D[3]])
        # 送转不走差异化分红例外：10 送 10，前收应为 5，给 5.2 → 未核实
        seq4 = [(10, 1), (10.2, 2), (10, -1.960784313725), (5.304, 2)] + [None] * 6
        self.assertEqual(P.build_series("X", D, day_rows(seq4), {"X": {D[3]: (0.0, 1.0)}})["bad_ev"], [D[3]])

    def test_missing_rows_and_unknown_member(self):
        seq = [(10, 1), None, (10.1, 1)] + [None] * 7
        S = P.build_series("X", D, day_rows(seq), {})
        self.assertIn(D[1], S["missing"]); self.assertIsNone(P.build_series("Y", D, day_rows(seq), {}))


class Breadth(unittest.TestCase):
    def test_observation_version_has_no_lm_gate(self):
        cal = [f"2026-01-{d:02d}" for d in range(1, 31)]
        stocks = {c: {"adj": {d: 1.0 + i / 100 + k for i, d in enumerate(cal)}, "bad_ev": []} for k, c in enumerate(["A", "B"])}
        t = cal[-1]
        strict, _ = G.compute_rows([t], {t: ["A", "B"]}, {}, {t: "2026-01-30 09:30:00"}, stocks, cal, 5)
        obs, _ = G.compute_rows([t], {t: ["A", "B"]}, {}, {}, stocks, cal, 5, gate=False)
        self.assertEqual(strict[0][5], "lm_late")
        self.assertEqual(obs[0][1:6], [1.0, 2, 2, 2, None])


if __name__ == "__main__":
    unittest.main()
