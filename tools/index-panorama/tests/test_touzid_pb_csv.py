"""投资数据网 PB 导出 → 导入 CSV 转换（无网络）：python -m unittest tests/test_touzid_pb_csv.py"""
import csv
import os
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import touzid_pb_csv as T  # noqa: E402

LOOKUP = {"399673": ("399673.SZ", "创业板50"), "H30184": ("H30184.CSI", "全指半导体"), "000906": ("000906.SH", "中证800")}


def make_xlsx(path, header, rows, inline=False):
    """生成与投资数据网导出同结构的最小 xlsx（共享字符串或行内字符串两种写法）。"""
    strings, cells_xml = [], []
    all_rows = [header] + rows
    for ri, row in enumerate(all_rows, 1):
        cs = []
        for ci, val in enumerate(row):
            ref = chr(65 + ci) + str(ri)
            if inline:
                cs.append('<c r="%s" t="inlineStr"><is><t>%s</t></is></c>' % (ref, val))
            else:
                strings.append(val)
                cs.append('<c r="%s" t="s"><v>%d</v></c>' % (ref, len(strings) - 1))
        cells_xml.append('<row r="%d">%s</row>' % (ri, "".join(cs)))
    ns = 'xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main"'
    with zipfile.ZipFile(path, "w") as z:
        z.writestr("xl/worksheets/sheet1.xml", '<worksheet %s><sheetData>%s</sheetData></worksheet>' % (ns, "".join(cells_xml)))
        if not inline:
            z.writestr("xl/sharedStrings.xml", '<sst %s>%s</sst>' % (ns, "".join("<si><t>%s</t></si>" % s for s in strings)))


HEADER = ["日期", "代码", "股票名称", "PB-S", "危险值", "中位值", "机会值", "收盘点位", "分位点"]


def row(d, sym, pb):
    return [d, sym, "x", pb, "8", "5", "4", "2000", "0.1"]


class Convert(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = self.tmp.name

    def tearDown(self):
        self.tmp.cleanup()

    def p(self, name):
        return os.path.join(self.dir, name)

    def test_daily_export_maps_code_and_keeps_only_pb(self):
        make_xlsx(self.p("a.xlsx"), HEADER, [row("2026-12-14", "sz399673", "3.79"), row("2026-12-11", "sz399673", "3.68")])
        e = T.parse_export(self.p("a.xlsx"), LOOKUP)
        self.assertEqual((e["code"], e["name"]), ("399673.SZ", "创业板50"))
        self.assertEqual(e["obs"], {"2026-12-11": 3.68, "2026-12-14": 3.79})
        out = self.p("out.csv")
        self.assertEqual(T.write_csv([e], out), 2)
        with open(out, encoding="utf-8") as f:
            rows = list(csv.reader(f))
        self.assertEqual(rows[0], ["code", "name", "date", "pb"])
        self.assertEqual(rows[1], ["399673.SZ", "创业板50", "2026-12-11", "3.68"])

    def test_csi_h_code_and_inline_strings(self):
        make_xlsx(self.p("h.xlsx"), HEADER, [row("2026-12-14", "csH30184", "5.1")], inline=True)
        self.assertEqual(T.parse_export(self.p("h.xlsx"), LOOKUP)["code"], "H30184.CSI")

    def test_pe_export_rejected_with_hint(self):
        hdr = ["日期", "代码", "股票名称", "PE-TTM-S", "危险值", "中位值", "机会值", "收盘点位", "分位点"]
        make_xlsx(self.p("pe.xlsx"), hdr, [row("2026-12-14", "sz399673", "20.7")])
        with self.assertRaisesRegex(T.ExportError, "PE-TTM-S"):
            T.parse_export(self.p("pe.xlsx"), LOOKUP)

    def test_unknown_code_and_bad_values(self):
        make_xlsx(self.p("u.xlsx"), HEADER, [row("2026-12-14", "sh000999", "1.2")])
        with self.assertRaisesRegex(T.ExportError, "sh000999"):
            T.parse_export(self.p("u.xlsx"), LOOKUP)
        make_xlsx(self.p("b.xlsx"), HEADER, [row("2026-12-14", "sh000906", ""), row("2026-12-13", "sh000906", "-"),
                                              row("bad", "sh000906", "1.5"), row("2026-12-12", "sh000906", "0"),
                                              row("2026-12-11", "sh000906", "1.4")])
        e = T.parse_export(self.p("b.xlsx"), LOOKUP)
        self.assertEqual((e["obs"], e["skipped"]), ({"2026-12-11": 1.4}, 4))

    def test_newest_file_wins_and_bad_file_reported(self):
        make_xlsx(self.p("old.xlsx"), HEADER, [row("2026-12-11", "sz399673", "3.0")])
        make_xlsx(self.p("new.xlsx"), HEADER, [row("2026-12-14", "sz399673", "3.79")])
        os.utime(self.p("old.xlsx"), (1, 1))
        with open(self.p("junk.xlsx"), "wb") as f:
            f.write(b"not a zip")
        exports, older, errors = T.build([self.p("new.xlsx"), self.p("old.xlsx"), self.p("junk.xlsx")], LOOKUP)
        self.assertEqual([e["path"] for e in exports], [self.p("new.xlsx")])
        self.assertEqual([e["path"] for e in older], [self.p("old.xlsx")])
        self.assertEqual([p for p, _ in errors], [self.p("junk.xlsx")])

    def test_weekly_gap_detected(self):
        make_xlsx(self.p("w.xlsx"), HEADER, [row("2026-12-11", "sz399673", "3.6"), row("2026-12-04", "sz399673", "3.7"),
                                              row("2026-11-27", "sz399673", "3.8")])
        self.assertEqual(T.parse_export(self.p("w.xlsx"), LOOKUP)["median_gap"], 7)

    def test_lookup_covers_bundle_codes(self):
        lk = T.index_lookup()
        self.assertEqual(lk["399673"], ("399673.SZ", "创业板50"))
        self.assertEqual(lk["H30184"][0], "H30184.CSI")


if __name__ == "__main__":
    unittest.main()
