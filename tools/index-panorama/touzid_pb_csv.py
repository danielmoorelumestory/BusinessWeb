#!/usr/bin/env python3
"""把投资数据网「价值分析」页导出的 PB Excel 转成指数全景「导入 CSV」格式（仅本地自用）。

用法：
    .venv/bin/python touzid_pb_csv.py                     # 默认读 ~/Downloads/*-pb-*.xlsx
    .venv/bin/python touzid_pb_csv.py a.xlsx b.xlsx -o out.csv

- 只取 PB 一列（导入时整列替换该指数的 PB，PE/点位不动）；PE/PS 导出会被拒绝。
- 导出文件的「代码」列（如 sz399673、cs930050、csH30184）去掉前两位后对上指数全景代码。
- 同一指数有多个导出文件时只用最新（修改时间最晚）的那个。
- 输出列：code,name,date,pb。数据只给自己导入页面用，不进仓库、不公开发布。
"""
from __future__ import annotations

import argparse
import csv
import datetime as dt
import glob
import os
import re
import statistics
import sys
import zipfile
import xml.etree.ElementTree as ET

NS = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"
DEFAULT_GLOB = os.path.expanduser("~/Downloads/*-pb-*.xlsx")
DEFAULT_OUT = os.path.expanduser("~/Downloads/指数全景-PB导入.csv")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class ExportError(ValueError):
    """导出文件不能用（格式不对、不是 PB、代码对不上）。"""


def _col_index(ref: str) -> int:
    letters = re.match(r"[A-Z]+", ref).group(0)
    n = 0
    for ch in letters:
        n = n * 26 + (ord(ch) - 64)
    return n - 1


def read_xlsx_rows(path: str) -> list[list[str]]:
    """读第一个工作表为字符串二维表（只用标准库）。"""
    with zipfile.ZipFile(path) as z:
        names = z.namelist()
        shared: list[str] = []
        if "xl/sharedStrings.xml" in names:
            for si in ET.fromstring(z.read("xl/sharedStrings.xml")).iter(NS + "si"):
                shared.append("".join(t.text or "" for t in si.iter(NS + "t")))
        sheets = sorted(n for n in names if re.fullmatch(r"xl/worksheets/sheet\d+\.xml", n))
        if not sheets:
            raise ExportError("不是有效的 Excel 文件（找不到工作表）")
        rows: list[list[str]] = []
        for r in ET.fromstring(z.read(sheets[0])).iter(NS + "row"):
            cells: dict[int, str] = {}
            for c in r.findall(NS + "c"):
                v, inline = c.find(NS + "v"), c.find(NS + "is")
                if v is not None:
                    text = v.text or ""
                    if c.get("t") == "s":
                        text = shared[int(text)]
                elif inline is not None:
                    text = "".join(t.text or "" for t in inline.iter(NS + "t"))
                else:
                    text = ""
                cells[_col_index(c.get("r"))] = text.strip()
            if cells:
                rows.append([cells.get(i, "") for i in range(max(cells) + 1)])
        return rows


def index_lookup() -> dict[str, tuple[str, str]]:
    """6 位（或 H 开头）代码 → (指数全景代码, 名称)。"""
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import fetch_data  # noqa: E402  只读 INDICES 常量，不联网

    out: dict[str, tuple[str, str]] = {}
    for m in fetch_data.INDICES:
        out[m["code"].split(".")[0].upper()] = (m["code"], m["name"])
    return out


def parse_export(path: str, lookup: dict[str, tuple[str, str]]) -> dict:
    rows = read_xlsx_rows(path)
    if not rows:
        raise ExportError("文件为空")
    header = rows[0]
    if "日期" not in header or "代码" not in header:
        raise ExportError("表头没有「日期」「代码」列，不像投资数据网价值分析导出")
    pb_cols = [i for i, h in enumerate(header) if h == "PB" or h.startswith("PB-")]
    if not pb_cols:
        other = [h for h in header if h.startswith(("PE", "PS"))]
        hint = "（这是 " + "/".join(other) + " 导出，请在「市净率(PB)」图上点导出EXCEL）" if other else ""
        raise ExportError("没有 PB 列" + hint)
    i_date, i_code, i_pb = header.index("日期"), header.index("代码"), pb_cols[0]
    symbols = {r[i_code] for r in rows[1:] if i_code < len(r) and r[i_code]}
    if len(symbols) != 1:
        raise ExportError("「代码」列应只有一只指数，实际 %d 个：%s" % (len(symbols), ", ".join(sorted(symbols)[:5])))
    symbol = symbols.pop()
    key = symbol[2:].upper()
    if key not in lookup:
        raise ExportError("代码 %s 不在指数全景的指数清单里" % symbol)
    code, name = lookup[key]
    obs: dict[str, float] = {}
    skipped = 0
    for r in rows[1:]:
        d = r[i_date] if i_date < len(r) else ""
        raw = r[i_pb] if i_pb < len(r) else ""
        try:
            v = float(raw)
        except ValueError:
            skipped += 1
            continue
        if not DATE_RE.match(d) or not (v > 0) or v != v:
            skipped += 1
            continue
        obs[d] = v
    if not obs:
        raise ExportError("没有有效的 PB 数值")
    dates = sorted(obs)
    gaps = [(dt.date.fromisoformat(b) - dt.date.fromisoformat(a)).days for a, b in zip(dates, dates[1:])]
    return {
        "path": path, "symbol": symbol, "code": code, "name": name, "obs": obs, "skipped": skipped,
        "first": dates[0], "last": dates[-1], "median_gap": statistics.median(gaps) if gaps else 0,
        "mtime": os.path.getmtime(path),
    }


def build(paths: list[str], lookup: dict[str, tuple[str, str]]):
    """返回 (按代码选定的导出列表, 被跳过的较旧文件, 错误列表)。"""
    parsed, errors = [], []
    for p in paths:
        try:
            parsed.append(parse_export(p, lookup))
        except (ExportError, zipfile.BadZipFile, ET.ParseError, KeyError, IndexError) as e:
            errors.append((p, str(e) or e.__class__.__name__))
    chosen: dict[str, dict] = {}
    older: list[dict] = []
    for e in sorted(parsed, key=lambda e: e["mtime"]):
        if e["code"] in chosen:
            older.append(chosen[e["code"]])
        chosen[e["code"]] = e
    return [chosen[c] for c in sorted(chosen)], older, errors


def write_csv(exports: list[dict], out: str) -> int:
    n = 0
    tmp = out + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["code", "name", "date", "pb"])
        for e in exports:
            for d in sorted(e["obs"]):
                w.writerow([e["code"], e["name"], d, repr(e["obs"][d])])
                n += 1
    os.replace(tmp, out)
    return n


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("files", nargs="*", help="导出的 xlsx；省略时读 " + DEFAULT_GLOB)
    ap.add_argument("-o", "--out", default=DEFAULT_OUT)
    a = ap.parse_args(argv)
    paths = a.files or sorted(glob.glob(DEFAULT_GLOB))
    if not paths:
        print("没找到导出文件（%s）" % DEFAULT_GLOB, file=sys.stderr)
        return 2
    exports, older, errors = build(paths, index_lookup())
    for p, msg in errors:
        print("跳过 %s：%s" % (os.path.basename(p), msg), file=sys.stderr)
    for e in older:
        print("跳过 %s：%s 有更新的导出文件" % (os.path.basename(e["path"]), e["name"]), file=sys.stderr)
    if not exports:
        print("没有可用的 PB 导出", file=sys.stderr)
        return 1
    today = dt.date.today()
    for e in exports:
        years = (today - dt.date.fromisoformat(e["first"])).days / 365.25
        notes = []
        if e["median_gap"] > 3:
            notes.append("非按日（中位间隔 %g 天），建议选「日」重新导出" % e["median_gap"])
        if years < 10:
            notes.append("不足 10 年（%.1f 年）" % years)
        if e["skipped"]:
            notes.append("跳过 %d 行空值" % e["skipped"])
        print("%-11s %-8s %5d 行  %s ~ %s  最新 PB %s  %s" % (
            e["code"], e["name"], len(e["obs"]), e["first"], e["last"], e["obs"][e["last"]], "；".join(notes)))
    n = write_csv(exports, a.out)
    print("已写出 %s：%d 只指数，%d 行" % (a.out, len(exports), n))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main())
