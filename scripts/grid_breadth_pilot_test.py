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
    def test_listed_days_from_suspension_records(self):
        recs = [{"SECURITY_CODE": "X", "SUSPEND_START_TIME": f"{D[1]} 09:30:00", "SUSPEND_END_TIME": f"{D[2]} 15:00:00", "SUSPEND_EXPIRE": "连续停牌"},
                {"SECURITY_CODE": "Y", "SUSPEND_START_TIME": f"{D[4]} 09:30:00", "SUSPEND_END_TIME": f"{D[4]} 15:00:00", "SUSPEND_EXPIRE": "停牌一天"},
                {"SECURITY_CODE": "Z", "SUSPEND_START_TIME": f"{D[5]} 10:30:00", "SUSPEND_END_TIME": f"{D[5]} 11:30:00", "SUSPEND_EXPIRE": "盘中停牌"},
                {"SECURITY_CODE": "W", "SUSPEND_START_TIME": f"{D[6]} 13:00:00", "SUSPEND_END_TIME": f"{D[7]} 15:00:00", "SUSPEND_EXPIRE": "连续停牌"},
                {"SECURITY_CODE": "V", "SUSPEND_START_TIME": f"{D[8]} 09:30:00", "SUSPEND_END_TIME": None, "SUSPEND_EXPIRE": "连续停牌"}]
        self.assertEqual(P.listed_days(recs, D), {"X": {D[1], D[2]}, "Y": {D[4]}, "W": {D[7]}, "V": {D[8], D[9]}})

    def test_suspension_list_and_flat_runs(self):
        seq = [(10, 0), (10, 0), (10, 0), (10.5, 5), (10.5, 0), (11, 4.761904761905), (11, 0), (11, 0), (11.2, 1.818181818182), (11.2, 0)]
        # 列表停牌的日子一律缺失，含孤立一天（D[4] 单日停牌）
        S = P.build_series("X", D, day_rows(seq), {}, listed={D[1], D[2], D[4]})
        self.assertEqual(S["listed"], [D[1], D[2], D[4]])
        for d in (D[1], D[2], D[4]): self.assertNotIn(d, S["adj"])
        # 列表没列的连续平盘 D[6], D[7]：没有腾讯复核 → 按列表判平盘（run_unchecked）；孤立平盘 D[9] → 平盘
        self.assertEqual(S["run_unchecked"], [D[6], D[7]]); self.assertIn(D[6], S["adj"]); self.assertIn(D[9], S["adj"])
        # 有腾讯复核：有成交且收盘一致 → 平盘；腾讯无行 → 缺失（与列表冲突）
        T = P.build_series("X", D, day_rows(seq), {}, listed={D[1], D[2]}, traded={D[6]: 11.0})
        self.assertEqual((T["flat_ok"], T["suspected"], T["run_unchecked"]), ([D[6]], [D[7]], []))
        self.assertNotIn(D[7], T["adj"])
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
        # 送转的差异化分配：10 送 10，名义前收 5；k ∈ [0.9, 1] 对应 5.00~5.26，给 5.2 → 认可；给 5.5 → 未核实
        seq4 = [(10, 1), (10.2, 2), (10, -1.960784313725), (5.304, 2)] + [None] * 6
        self.assertEqual(P.build_series("X", D, day_rows(seq4), {"X": {D[3]: (0.0, 1.0)}})["diff_div"], [D[3]])
        seq5 = [(10, 1), (10.2, 2), (10, -1.960784313725), (5.61, 2)] + [None] * 6
        self.assertEqual(P.build_series("X", D, day_rows(seq5), {"X": {D[3]: (0.0, 1.0)}})["bad_ev"], [D[3]])
        # 真实样例：尚太科技 2026-07-03 10转4股派8元，前收盘 87.76，交易所前收 62.19（名义 62.11）→ 差异化认可
        self.assertTrue(P.diff_ref_ok(87.76, 62.19, [(0.8, 0.4)])); self.assertFalse(P.diff_ref_ok(87.76, 66.0, [(0.8, 0.4)]))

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
