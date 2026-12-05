"""申赎篮子宽度试点：B55（159845 中证1000ETF华夏、588000 科创50ETF华夏），只用 Python 标准库。

口径与 159593 的 B20 / B55 / B120（scripts/grid_b20.py）相同，只换了取数方式以免逐股刷上千次请求：
- t 日篮子 = 当日官方申赎清单的全部股票（不含现金占位 159900，零股数与必须现金替代仍算），每天只用当天的篮子，不回填。
  · 159845：深交所 ETF15984520YYMMDD.txt，核验日期 / 基金代码 / 目标指数 000852 / 申明只数，保留 Last-Modified 门槛
    （“严格”只指篮子可得性门槛，不代表行情另有逐笔核实）。
  · 588000：华夏基金官网的公开历史下载（tradeList → etfDownload，得到基金公司的 ETFDefinition XML），核验
    FundInstrumentID / UnderlyingIndex 000688 / TradingDay / RecordNumber。2026-12-04 一份已与上交所官方当日文件
    （query.sse.com.cn downloadETF2Bulletin）逐项比对一致；上交所只给当日文件，历史日期只能用基金公司下载。
    两处都没有可核验的 Last-Modified，所以 588000 是“观察版”：不套 09:00 门槛，页面写明。网页表格是“辅助参考材料”，不用。
- 个股日线：东财数据中心按交易日的全市场报表（RPT_VALUEANALYSIS_DET，一个交易日一次请求），取收盘价与全精度涨跌幅；
  交易所前收（除权参考价）= 收盘 ÷ (1 + 涨跌幅)。三个来源共用同一份按日缓存，多只 ETF 共享、去重。
- 后复权：比例链 adj_t = adj_前一交易日 × 收盘_t ÷ 基准_t。基准 = 无事件时前一交易日收盘；有事件且与交易所前收一致时用名义事件推算的
  参考价（与 159593 的事件链相同）；差异化分配用交易所前收（交易所前收 = 收盘 ÷ (1 + 涨跌幅)）。每个交易日都核对：
  · 东财分红送配（RPT_SHAREBONUS_DET，按除权日区间批量查，“实施分配”）在 (前一交易日, t] 有事件 → 事件推出的参考价须与交易所前收一致；
  · 没有事件 → 交易所前收须等于前一交易日收盘。
  例外：差异化分配（回购专户股份不参与分配，交易所按虚拟派现 / 虚拟转增算参考价）：存在 k ∈ [0.9, 1]
  （回购专户上限为总股本 10%）使 (前一交易日收盘 − k × 每股派现) ÷ (1 + k × 每股送转) 与交易所前收相差 ≤ 0.011
  → 记 diff_div 照常计入，该日因子用交易所前收。
  其余不一致的日子记为未核实（配股、遗漏事件等），窗口跨越它的周期该成员未知。
- 停牌：按日报表会把停牌日填成前一日收盘、涨跌幅 0，报表里没有成交量，无法与真实平盘区分。规则：
  · 东财停复牌列表（RPT_CUSTOM_SUSPEND_DATA_INTERFACE，filter 必须带 DATETIME）对日历内每个交易日各查一次、取并集
    （单次查询返回当日在停与近期将停的记录，含“停牌一天”），按起止时间展开成整日停牌日（盘中停牌不算）；这些日子一律记缺失。
  · 连续两天及以上“收盘不变且涨跌幅 0”但列表没列的日子，再取腾讯不复权日线复核（腾讯停牌日不出行）：有成交 → 平盘；
    无行 → 记缺失并计入冲突；腾讯取不到 → 按列表判平盘（run_unchecked，溯源里列出）。孤立一天平盘且列表没列 → 平盘。
  · 2026-12-05 验证（08-13~12-04）：腾讯确认停牌的 73 个成员×日列表全部收录、0 漏；9089 个腾讯有成交的日子列表 0 误报；
    列表整日停牌且行情有行的 571 个成员×日全部是平盘；孤立平盘新浪抽查 179 个全部有成交。残余风险：列表漏登的单日停牌会按平盘计。
- B55：成员 adj_t 严格高于此前 55 个交易日（不含 t）均值；t 与这 55 日任一缺失或跨未核实事件 → 未知；有效 / 篮子 < 95% 留空。
- 清单自 PCF_FROM 起（之前已收录的日期保留），个股日线只取这些日子及此前 55 日；不回填上市以来。

写盘保护沿用 grid_b20.commit_outputs：任何来源 403/429 或拉取 / 解析 / 核验失败 → 两份产物都不动（退出码 2）；
过去有数的日期被重算成缺失 → 不动（退出码 3）；无变化不写。
用法：python3 scripts/grid_breadth_pilot.py update --code 159845   （build = 只用本地缓存重算）
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import urllib.parse
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import grid_b20 as G  # noqa: E402

WINDOW = 55
PCF_FROM = "2026-06-01"   # 试点清单起点（约 6 个月）；个股日线自其前 56 个交易日起
CAL_FROM = "2026-01-15"   # 日历查询起点，须早于 PCF_FROM 之前第 56 个交易日
SUSP_REFRESH = 3          # 最近几个交易日的停复牌列表每次在线运行都重取（补登）
PILOTS = {
    "159845": {"name": "中证1000ETF华夏", "index": "000852", "pcf": "szse"},
    "588000": {"name": "科创50ETF华夏", "index": "000688", "pcf": "amc"},
}
CACHE = Path(os.environ.get("GRID_BREADTH_CACHE", G.ROOT / ".local" / "grid-breadth"))
EM = "https://datacenter-web.eastmoney.com/api/data/v1/get?"
AMC_LIST = "https://www.chinaamc.com/front/front/out/etf/tradeList"
AMC_FILE = "https://www.chinaamc.com/front/front/out/etf/query/etfDownload"
CAL_CODES = ("000001", "600000", "601318")  # 日历 = 这几只的交易日并集（按日报表只在交易日有数据）
GAPS = {"pcf": 1.0, "em": 1.5, "amc": 2.0}
MIN_DAILY_ROWS = 4000   # 全市场按日报表少于此数视为不完整
REF_TOL = 0.006         # 非事件日：交易所前收 vs 前一交易日收盘（价格最小变动 0.01）
EV_TOL = 0.011          # 事件日：东财事件推出的除权参考价 vs 交易所前收（参考价按 0.01 舍入）


def em_url(**kw) -> str:
    return EM + urllib.parse.urlencode(kw)


def em_json(src: G.Source, url: str) -> tuple[dict, dict]:
    status, b, _ = src.get(url)
    x = json.loads(b)
    if not x.get("success"): raise OSError(f"东财接口错误 {x.get('code')} {x.get('message')}")
    return x.get("result") or {}, {"url": url, "status": status, "bytes": len(b), "sha256": G.sha256(b), "fetched_at": G.now_iso()}


def em_all(src: G.Source, page_size: int, **kw) -> tuple[list, list]:
    """分页取齐；返回 (全部行, 每页溯源)。总数对不上视为失败。"""
    rows, metas, page = [], [], 1
    while True:
        r, m = em_json(src, em_url(pageNumber=page, pageSize=page_size, **kw))
        rows += r.get("data") or []; metas.append(m)
        if page >= (r.get("pages") or 1): break
        page += 1
    count = (r.get("count") if rows else 0) or 0
    if len(rows) != count: raise OSError(f"东财分页不完整：{len(rows)} / {count}")
    return rows, metas


# ---------------------------------------------------------------- 申赎清单
def parse_amc_xml(b: bytes) -> dict:
    r = ET.fromstring(b); f = lambda k: (r.findtext(k) or "").strip()  # noqa: E731
    td = f("TradingDay")
    comp = [{"code": (c.findtext("InstrumentID") or "").strip(), "name": (c.findtext("InstrumentName") or "").strip(),
             "qty": float(c.findtext("Quantity") or 0), "flag": (c.findtext("SubstitutionFlag") or "").strip()} for c in r.iter("Component")]
    return {"root": r.tag, "fund_id": f("FundInstrumentID"), "index": f("UnderlyingIndex"), "date": f"{td[:4]}-{td[4:6]}-{td[6:]}" if len(td) == 8 else td,
            "record": f("RecordNumber"), "components": comp}


def verify_amc(x: dict, code: str, index: str, d: str) -> tuple[dict | None, str | None]:
    """与 grid_b20.verify_pcf 同样的返回结构。SubstitutionFlag 2 = 必须现金替代。"""
    if x["root"] != "ETFDefinition": return None, f"根节点 {x['root']}"
    if x["fund_id"] != code: return None, f"基金代码 {x['fund_id']}"
    if x["index"] != index: return None, f"目标指数 {x['index']}"
    if x["date"] != d: return None, f"文件日期 {x['date']}"
    comp = x["components"]
    if not comp or str(len(comp)) != x["record"]: return None, f"成分数 {len(comp)} ≠ 申明 {x['record']}"
    codes = [c["code"] for c in comp]
    if any(not re.fullmatch(r"\d{6}", c) for c in codes) or len(set(codes)) != len(codes): return None, "成分代码异常"
    codes = [c for c in codes if c != "159900"]
    return {"codes": sorted(codes), "declared": int(x["record"]), "qty0": sum(c["qty"] == 0 for c in comp),
            "must_cash": sum(c["flag"] == "2" for c in comp), "names": {c["code"]: c["name"] for c in comp}}, None


# ---------------------------------------------------------------- 日线、停牌、事件
def events_by_code(rows: list) -> dict:
    out: dict = {}
    for r in rows:
        if r.get("ASSIGN_PROGRESS") != "实施分配" or not r.get("EX_DIVIDEND_DATE"): continue
        d = r["EX_DIVIDEND_DATE"][:10]; a, b = G.parse_fh(r.get("IMPL_PLAN_PROFILE"))
        o = out.setdefault(r["SECURITY_CODE"], {}).get(d, (0.0, 0.0)); out[r["SECURITY_CODE"]][d] = (o[0] + a, o[1] + b)
    return out


def suspected_days(seen: list) -> set:
    """seen = [(日期, [收盘, 涨跌幅])]（该股有行的交易日，按日期）。连续两天及以上“收盘不变且涨跌幅 0”→ 这些日子都记疑似停牌。"""
    flat = [i for i in range(1, len(seen)) if seen[i][1][1] == 0 and seen[i][1][0] == seen[i - 1][1][0]]
    fs = set(flat)
    return {seen[i][0] for i in flat if i - 1 in fs or i + 1 in fs}


def tx_traded(rows: list) -> dict:
    """腾讯不复权日线 → {日期: 收盘}，只留成交量 > 0 的行（腾讯停牌日不出行）。"""
    return {r[0]: float(r[2]) for r in rows if len(r) > 5 and float(r[5]) > 0}


def listed_days(records: list, cal: list) -> dict:
    """停复牌列表记录 → {代码: 整日停牌的交易日集合}。盘中停牌不算；开始日 09:30 后起停、结束日 15:00 前复牌的那天不算整日；
    没有结束时间视为至今。"""
    out: dict = {}
    for r in records:
        if r.get("SUSPEND_EXPIRE") == "盘中停牌": continue
        st, en = r.get("SUSPEND_START_TIME") or "", r.get("SUSPEND_END_TIME") or ""
        if not st: continue
        sd, ed = st[:10], (en[:10] if en else "9999-12-31")
        for d in cal:
            if d < sd or d > ed: continue
            if d == sd and st[11:16] > "09:30": continue
            if en and d == ed and en[11:16] < "15:00": continue
            out.setdefault(r["SECURITY_CODE"], set()).add(d)
    return out


def diff_ref_ok(pc: float, ref: float, evs: list, k_min: float = 0.9) -> bool:
    """差异化分配：参考价随 k 单调，k ∈ [k_min, 1] 两端的参考价夹住交易所前收（±EV_TOL）即认可。"""
    if not any(c > 0 or b > 0 for c, b in evs): return False
    def at(k):
        x = pc
        for cash, bonus in evs: x = (x - k * cash) / (1 + k * bonus)
        return x
    lo, hi = sorted((at(k_min), at(1.0)))
    return lo - EV_TOL <= ref <= hi + EV_TOL


def build_series(code: str, dates: list, daily: dict, events: dict, listed: set | frozenset = frozenset(), traded: dict | None = None) -> dict | None:
    """比例后复权链 + 逐日核对。返回 {adj, bad_ev, listed, suspected, flat_ok, run_unchecked, diff_div, missing}，或 None（这些日子都没有该股数据）。
    listed = 停复牌列表中该股整日停牌的日子：一律记缺失。连续两天及以上平盘且列表没列：traded（tx_traded(腾讯日线)）有成交且收盘一致
    → 平盘（flat_ok）；腾讯无该日 → 缺失（suspected，与列表冲突）；traded 为 None → 按列表判平盘（run_unchecked）。"""
    seen = [(d, daily[d][code]) for d in dates if code in daily[d]]
    if not seen: return None
    ev = events.get(code, {})
    row = dict(seen)
    flat_ok: list = []; suspected: list = []; unchecked: list = []
    for d in sorted(suspected_days(seen) - set(listed)):
        if traded is None: unchecked.append(d)
        elif d in traded and abs(traded[d] - row[d][0]) < 1e-9: flat_ok.append(d)
        else: suspected.append(d)
    skip = set(listed) | set(suspected)
    adj: dict = {}; bad: list = []; diff_div: list = []; a = None; pc = pd = None
    for d, (close, chg) in seen:
        if d in skip or close is None or chg is None: continue
        ref = close / (1 + chg / 100)
        if pc is None: a = close
        else:
            evs = sorted(e for e in ev if pd < e <= d)
            # 因子分母（前一日收盘在今天的等价价）：与 159593 的事件链一致——无事件用前一日收盘，事件与交易所前收一致时用名义事件推算值；
            # 只有差异化分配（虚拟派现 / 转增无法精确得知）和未核实时用交易所前收
            if evs:
                expect = pc
                for e in evs: cash, bonus = ev[e]; expect = (expect - cash) / (1 + bonus)
                ok = abs(expect - ref) <= EV_TOL; base = expect
                if not ok and diff_ref_ok(pc, ref, [ev[e] for e in evs]):
                    ok = True; diff_div.append(d); base = ref
            else: ok = abs(ref - pc) <= REF_TOL; base = pc
            if not ok: bad.append(d); base = ref
            a = a * close / base
        adj[d] = a; pc, pd = close, d
    missing = [d for d in dates if d >= seen[0][0] and d not in adj]
    return {"adj": adj, "bad_ev": bad, "listed": sorted(d for d in listed if d in row), "suspected": suspected, "flat_ok": flat_ok,
            "run_unchecked": unchecked, "diff_div": diff_div, "missing": missing}


# ---------------------------------------------------------------- 主流程
def update(code: str, offline: bool, log=print, allow_regress: bool = False, now: dt.datetime | None = None) -> dict:
    cfg = PILOTS[code]
    page_path, prov_path = G.outputs(code)
    prov = G.read_json(prov_path) or {}
    pcf_man: dict = json.loads(json.dumps(prov.get("pcf", {})))
    shared, own = CACHE / "shared", CACHE / code
    for p in (shared / "daily", own / "pcf"): p.mkdir(parents=True, exist_ok=True)
    em, pcf_src, amc = G.Source("东财数据中心", GAPS["em"]), G.Source("深交所 PCF", GAPS["pcf"]), G.Source("华夏基金 PCF", GAPS["amc"])
    failures: list = []
    now = now or dt.datetime.now(G.BJ)

    def fail(msg):
        failures.append(msg); log(f"失败：{msg}")

    def cached(name, fetch):
        p = shared / name
        if not offline:
            try: obj = fetch()
            except (G.Blocked, OSError, json.JSONDecodeError, KeyError) as e: raise G.UpdateFailed(f"{name}：{e}") from e
            p.write_text(json.dumps(obj, ensure_ascii=False), "utf-8")
        x = G.read_json(p)
        if x is None: raise G.UpdateFailed(f"缺少本地缓存 {p}")
        return x

    # 1) 日历（几只大盘股交易日并集）
    start = CAL_FROM
    try:
        cal_x = cached("calendar.json", lambda: (lambda r: {"dates": sorted({z["TRADE_DATE"][:10] for z in r[0]}), "meta": r[1]})(
            em_all(em, 2000, reportName="RPT_VALUEANALYSIS_DET", columns="SECURITY_CODE,TRADE_DATE", sortColumns="TRADE_DATE", sortTypes=1,
                   filter=f'(SECURITY_CODE in ({",".join(chr(34) + c + chr(34) for c in CAL_CODES)}))(TRADE_DATE>=\'{start}\')')))
    except G.UpdateFailed as e:
        fail(str(e)); return {"written": False, "status": "failed", "failures": failures, "regressions": [], "changes": []}
    cal_all = [d for d in cal_x["dates"] if d >= start]
    through = G.settle_through(cal_all, cal_all, now)
    cal_all = [d for d in cal_all if d <= through]
    pcf_dates = sorted({d for d in cal_all if d >= PCF_FROM} | {d for d in pcf_man if d <= through})
    prev_through = prov.get("through")
    ahead = [d for d in pcf_dates if not prev_through or d > prev_through]
    backfill = [d for d in pcf_dates if prev_through and d <= prev_through and d not in pcf_man]
    log(("离线 build：只用本地缓存重算，不取任何新数据；" if offline else "在线 update：") +
        f"日历最新交易日 {through}，上次快照截至 {prev_through or '—'}；"
        + (f"前进 {len(ahead)} 个交易日" if ahead else "没有新交易日，截止日不会前进")
        + (f"；回补更早的清单日 {len(backfill)} 个" if backfill else ""))
    first = pcf_dates[0]
    if cal_all.index(first) < WINDOW + 1: fail(f"日历不足：{first} 之前只有 {cal_all.index(first)} 个交易日")
    cal = cal_all[max(0, cal_all.index(first) - WINDOW - 1):]
    log(f"日历 {cal[0]}~{cal[-1]}（{len(cal)} 日），清单日期 {pcf_dates[0]}~{pcf_dates[-1]}（{len(pcf_dates)} 日），截至 {through}")

    # 2) 申赎清单
    baskets: dict = {}; issues: dict = {}
    versions: dict = json.loads(json.dumps(prov.get("baskets", {}))); names: dict = dict(prov.get("names", {}))
    vid_of = {tuple(v): k for k, v in versions.items()}
    for d in pcf_dates:
        if failures: break
        ymd = d.replace("-", ""); rec = pcf_man.get(d)
        ext = "txt" if cfg["pcf"] == "szse" else "xml"; p = own / "pcf" / f"{code}_{ymd}.{ext}"
        need = rec is None or "error" in rec or (rec.get("status") == 404 and d in pcf_dates[-5:])
        if need and offline: fail(f"PCF {d}：离线模式下没有记录"); break
        if need:
            try:
                if cfg["pcf"] == "szse":
                    url = G.PCF_URL.format(code=code, ymd=ymd)
                    status, b, h = pcf_src.get(url)
                    rec = {"url": url, "status": status, "fetched_at": G.now_iso()}
                    if status == 200: rec.update(last_modified=h.get("Last-Modified"), last_modified_bj=G.lm_beijing(h.get("Last-Modified")))
                else:
                    _, lb, _ = amc.get(AMC_LIST, data=urllib.parse.urlencode({"fundCode": code, "queryDate": d}).encode())
                    lx = json.loads(lb); ld = lx.get("data") if isinstance(lx.get("data"), dict) else {}
                    if lx.get("status") != 1: raise OSError(f"华夏 tradeList status {lx.get('status')}")
                    rec = {"url": AMC_LIST, "query": {"fundCode": code, "queryDate": d}, "list_sha256": G.sha256(lb), "fetched_at": G.now_iso()}
                    if ld.get("secondDate") != d or not ld.get("fileName"):
                        rec["status"] = 404; rec["note"] = f"该日无清单（secondDate={ld.get('secondDate')}）"; b = b""
                    else:
                        form = {"fileName": ld["fileName"], "year": ld["year"], "fundCode": code}
                        status, b, _ = amc.get(AMC_FILE, data=urllib.parse.urlencode(form).encode())
                        rec.update(status=status, file=AMC_FILE, form=form, last_modified=None)
                if rec["status"] == 200:
                    p.write_bytes(b); rec.update(bytes=len(b), sha256=G.sha256(b))
            except G.Blocked as e: fail(str(e)); break
            except (OSError, json.JSONDecodeError) as e: fail(f"PCF {d} 请求失败：{e}"); break
            pcf_man[d] = rec
        if rec.get("status") == 404: issues[d] = "PCF 404"; continue
        if p.exists():
            b = p.read_bytes()
            if G.sha256(b) != rec.get("sha256"): fail(f"PCF {d}：本地原文与清单 sha256 不符"); break
            try:
                bk, why = (G.verify_pcf(G.parse_szse_pcf(b.decode("gbk", errors="replace")), code, cfg["index"], d) if cfg["pcf"] == "szse"
                           else verify_amc(parse_amc_xml(b), code, cfg["index"], d))
            except ET.ParseError as e: bk, why = None, f"XML 解析失败 {e}"
            if bk is None: fail(f"PCF {d} 核验失败：{why}"); break
            key = tuple(bk["codes"])
            if key not in vid_of: vid = f"v{len(versions) + 1}"; versions[vid] = list(key); vid_of[key] = vid
            rec.update(declared=bk["declared"], qty0=bk["qty0"], must_cash=bk["must_cash"], members=vid_of[key])
            names.update(bk["names"]); baskets[d] = bk["codes"]
        elif rec.get("members") in versions: baskets[d] = versions[rec["members"]]
        else: fail(f"PCF {d}：缺少原文件与成员记录"); break
    log(f"PCF 有效 {len(baskets)} / {len(pcf_dates)} 日，404 {len(issues)}，失败 {len(failures)}")

    # 3) 全市场按日收盘（共享缓存，已有的交易日不重取）、停牌列表、分红事件
    daily: dict = {}; daily_meta: dict = {}
    for d in cal:
        if failures: break
        p = shared / "daily" / f"{d}.json"
        x = G.read_json(p)
        if x is None and not offline:
            try:
                rows, metas = em_all(em, 6000, reportName="RPT_VALUEANALYSIS_DET", columns="SECURITY_CODE,TRADE_DATE,CLOSE_PRICE,CHANGE_RATE",
                                     sortColumns="SECURITY_CODE", sortTypes=1, filter=f"(TRADE_DATE='{d}')")
            except (G.Blocked, OSError, json.JSONDecodeError) as e: fail(f"东财按日行情 {d}：{e}"); break
            if any(r["TRADE_DATE"][:10] != d for r in rows): fail(f"东财按日行情 {d}：日期不符"); break
            if len(rows) < MIN_DAILY_ROWS: fail(f"东财按日行情 {d}：只有 {len(rows)} 行，视为未发布或不完整"); break
            x = {"date": d, "rows": {r["SECURITY_CODE"]: [r["CLOSE_PRICE"], r["CHANGE_RATE"]] for r in rows}, "meta": metas}
            p.write_text(json.dumps(x, ensure_ascii=False, separators=(",", ":")), "utf-8")
        if x is None: fail(f"东财按日行情 {d}：缺少本地缓存"); break
        daily[d] = x["rows"]; daily_meta[d] = {"rows": len(x["rows"]), "pages": x["meta"]}
    log(f"按日行情 {len(daily)} / {len(cal)} 日")
    ev: dict = {}; ev_meta = None
    if not failures:
        try:
            ex = cached(f"events_{cal[0]}.json", lambda: (lambda r: {"rows": r[0], "meta": r[1]})(
                em_all(em, 500, reportName="RPT_SHAREBONUS_DET", columns="SECURITY_CODE,EX_DIVIDEND_DATE,ASSIGN_PROGRESS,IMPL_PLAN_PROFILE",
                       sortColumns="EX_DIVIDEND_DATE", sortTypes=1, filter=f"(EX_DIVIDEND_DATE>='{cal[0]}')(EX_DIVIDEND_DATE<='{through}')")))
            ev = events_by_code(ex["rows"]); ev_meta = {"pages": ex["meta"], "records": len(ex["rows"])}
        except G.UpdateFailed as e: fail(str(e))

    # 停复牌列表：每个交易日一次查询，取并集（已有日期用缓存，最近 SUSP_REFRESH 个交易日在线时重取）
    susp_records: dict = {}; susp_meta: dict = {}; sdir = shared / "suspend"; sdir.mkdir(exist_ok=True)
    for d in cal:
        if failures: break
        p = sdir / f"{d}.json"; x = G.read_json(p)
        if not offline and (x is None or d in cal[-SUSP_REFRESH:]):
            try:
                rows_s, metas = em_all(em, 500, reportName="RPT_CUSTOM_SUSPEND_DATA_INTERFACE", columns="ALL", sortColumns="SUSPEND_START_DATE",
                                       sortTypes=1, filter=f'(MARKET="全部")(DATETIME=\'{d}\')')
            except (G.Blocked, OSError, json.JSONDecodeError) as e: fail(f"东财停复牌列表 {d}：{e}"); break
            x = {"date": d, "rows": rows_s, "meta": metas}; p.write_text(json.dumps(x, ensure_ascii=False), "utf-8")
        if x is None: fail(f"东财停复牌列表 {d}：缺少本地缓存"); break
        for r in x["rows"]: susp_records[(r["SECURITY_CODE"], r.get("SUSPEND_START_TIME"), r.get("SUSPEND_END_TIME"), r.get("SUSPEND_EXPIRE"))] = r
        susp_meta[d] = {"records": len(x["rows"]), "sha256": [m["sha256"] for m in x["meta"]]}
    listed = listed_days(list(susp_records.values()), cal) if not failures else {}

    # 4) 成员序列与逐日 B55
    union = sorted({c for v in baskets.values() for c in v})
    # 列表没列的连续平盘逐只用腾讯不复权日线复核（缓存覆盖到最后一个疑似日就复用）；取不到不算失败，按列表判平盘并在溯源列出
    traded: dict = {}; tx_meta: dict = {}; tx_src = G.Source("腾讯日线", 1.0); tx_dir = shared / "tx"; tx_dir.mkdir(exist_ok=True)
    need_tx = {} if failures else {c: max(sd) for c in union
                                   if (sd := suspected_days([(d, daily[d][c]) for d in cal if c in daily[d]]) - listed.get(c, set()))}
    for c, last_sd in sorted(need_tx.items()):
        p = tx_dir / f"{c}.json"; x = G.read_json(p)
        if (x is None or x["from"] > cal[0] or x["to"] < last_sd) and not offline:
            try:
                rows_tx, m = G.fetch_tx(tx_src, G.prefix(c) + c, cal[0], through, "", "day")
                x = {"from": cal[0], "to": through, "rows": rows_tx, "meta": m}; p.write_text(json.dumps(x, ensure_ascii=False), "utf-8")
            except G.Blocked as e: log(f"腾讯日线被拒，停止核实：{e}"); break
            except (OSError, json.JSONDecodeError) as e: log(f"腾讯日线 {c} 取不到（这些日子按停复牌列表判平盘）：{e}"); continue
        if x is not None and x["from"] <= cal[0] and x["to"] >= last_sd:
            traded[c] = tx_traded(x["rows"]); tx_meta[c] = x["meta"]
    log(f"停复牌列表记录 {len(susp_records)} 条；列表没列的连续平盘成员 {len(need_tx)}，腾讯复核 {len(traded)}")
    stocks = {c: build_series(c, cal, daily, ev, listed.get(c, set()), traded.get(c)) for c in union} if not failures else {}
    # 列表与行情的一致性：列表整日停牌但行情不是平盘（列表可能误登，该日仍记缺失）
    def is_flat(c, d):
        i = cal.index(d); return i == 0 or c in daily[d] and i > 0 and c in daily[cal[i - 1]] and daily[d][c][1] == 0 and daily[d][c][0] == daily[cal[i - 1]][c][0]
    list_conflict = sorted((c, d) for c in union for d in listed.get(c, set()) if c in daily.get(d, {}) and not is_flat(c, d)) if not failures else []
    audit = {"listed_member_days": sum(len(s["listed"]) for s in stocks.values() if s),
             "run_flat_tencent_ok": sum(len(s["flat_ok"]) for s in stocks.values() if s),
             "run_tencent_suspended_not_listed": sum(len(s["suspected"]) for s in stocks.values() if s),
             "run_unchecked": sum(len(s["run_unchecked"]) for s in stocks.values() if s),
             "listed_but_not_flat": [list(x) for x in list_conflict]}
    log(f"停牌核对：列表整日停牌 {audit['listed_member_days']} 成员×日；连续平盘腾讯确认有成交 {audit['run_flat_tencent_ok']}，"
        f"腾讯无行而列表未列 {audit['run_tencent_suspended_not_listed']}，未复核 {audit['run_unchecked']}；列表停牌但行情非平盘 {len(list_conflict)}")
    rows, counts = G.compute_rows(pcf_dates, baskets, issues, {d: (r or {}).get("last_modified_bj") for d, r in pcf_man.items()},
                                  stocks, cal, WINDOW, gate=cfg["pcf"] == "szse")
    last = next((r for r in reversed(rows) if r[1] is not None), None)
    strict = cfg["pcf"] == "szse"
    pcf_note = (f"深交所官方 PCF（ETF{code}YYYYMMDD.txt），保留 Last-Modified 晚于当日 09:00:00 留空的篮子可得性门槛（“严格”只指这一项，不代表行情另有逐笔核实）" if strict else
                "华夏基金官网公开历史下载的 ETFDefinition XML（2026-12-04 一份与上交所官方当日文件逐项一致）；"
                "两处都没有可核验的 Last-Modified，本页为观察版：不套 09:00 门槛，不能证明历史上开盘前可得")
    page = {
        "version": 2, "code": code, "name": cfg["name"], "index": cfg["index"], "through": through, "generatedAt": G.now_iso(),
        "windows": [WINDOW], "calendarFrom": cal[0], "fields": G.FIELDS,
        "reasons": {"pcf": "当日 PCF 缺失（404）", "coverage": "有效成员覆盖率低于 95%", "warmup": "此前 N 个交易日不在已取历史内（预热不足）",
                    **({"lm_late": "PCF 的 Last-Modified 晚于当日 09:00:00（严格版留空；服务器元数据，不等于实际发布时间）",
                        "lm_missing": "PCF 缺 Last-Modified，无法套用可得性门槛"} if strict else {})},
        "summary": {"days": len(pcf_dates), "members": len(union), "baskets": len(versions)},
        "series": {str(WINDOW): {"summary": {**counts, "firstValid": next((r[0] for r in rows if r[1] is not None), None), "lastValid": last[0] if last else None,
                                             "warmupFrom": None, "warmupTo": None}, "rows": rows}},
        "pilot": {"availability": "strict" if strict else "observation", "pcfFrom": pcf_dates[0], "pcfTo": pcf_dates[-1], "pcfDays": len(pcf_dates),
                  "pcfSource": pcf_note,
                  "priceSource": "东财数据中心全市场按日报表（收盘价、全精度涨跌幅 → 交易所前收），每个交易日一次请求",
                  "adjustment": "比例后复权（无事件按前一日收盘、事件按东财“实施分配”名义金额，与 159593 相同）；每天核对交易所前收，差异化分配（回购专户不参与，参与比例 90%~100%）按交易所前收照计，其余不一致记未核实",
                  "suspension": "东财停复牌列表逐日查询取并集，整日停牌日记缺失、不填充；列表没列的连续平盘再用腾讯不复权日线复核",
                  "limits": "行情没有成交量字段：列表漏登的单日停牌会按平盘计。停牌核验（2026-12-05）：08-13~12-04 腾讯确认的 73 个停牌成员×日列表 0 漏、"
                            "9089 个有成交成员×日 0 误报；03-09~12-04 列表没列的连续平盘经腾讯复核 284 个成员×日全部有成交；孤立平盘新浪抽查 179 个全部有成交。"
                            "复权依赖交易所前收与东财分红表，未经过原研究冻结与独立复核。"},
        "method": f"B55 = 当日官方申赎清单股票成员中，后复权收盘严格高于此前 55 个 A 股交易日（不含当天）均值的成员数 ÷ 有效成员数；"
                  f"t 与此前 55 日全部有已核实收盘、窗口内不跨未核实除权才有效；覆盖率 < 95% 留空；每天只用当天的篮子；试点只覆盖 {pcf_dates[0]} 起 {len(pcf_dates)} 个清单日。",
    }
    issues_by_stock = {c: {k: v for k, v in s.items() if k in ("bad_ev", "listed", "suspected", "flat_ok", "run_unchecked", "diff_div") and v} for c, s in stocks.items()
                       if s and any(s[k] for k in ("bad_ev", "listed", "suspected", "flat_ok", "run_unchecked", "diff_div"))}
    prov_out = {
        "code": code, "name": cfg["name"], "index": cfg["index"], "through": through, "generatedAt": page["generatedAt"],
        "script": "scripts/grid_breadth_pilot.py", "windows": [WINDOW], "pcf_from": PCF_FROM, "availability": page["pilot"]["availability"],
        "calendar": {"codes": CAL_CODES, "from": cal[0], "to": cal[-1], "meta": cal_x.get("meta")},
        "daily": daily_meta, "events": ev_meta, "suspensions": {"per_date": susp_meta, "records": len(susp_records)},
        "suspension_audit": audit, "tencent_check": tx_meta,
        "baskets": versions, "names": dict(sorted(names.items())), "pcf": dict(sorted(pcf_man.items())),
        "stock_issues": issues_by_stock, "no_data": sorted(c for c, s in stocks.items() if s is None),
    }
    res = G.commit_outputs(page_path, prov_path, page, prov_out, failures, allow_regress, log)
    log(f"B{WINDOW}：{counts}；末个有效日 {last}；结果 {res['status']}；失败 {len(failures)}；成员 {len(union)}，"
        f"未核实事件成员 {sum(1 for s in issues_by_stock.values() if s.get('bad_ev'))}，列表停牌成员 {sum(1 for s in issues_by_stock.values() if s.get('listed'))}")
    return {**res, "page": page, "stocks": stocks, "baskets": baskets, "cal": cal, "daily": daily}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("command", choices=["update", "build"])
    ap.add_argument("--code", required=True, choices=sorted(PILOTS))
    ap.add_argument("--offline", action="store_true")
    ap.add_argument("--allow-regress", action="store_true")
    a = ap.parse_args(argv)
    res = update(a.code, offline=a.offline or a.command == "build", log=print, allow_regress=a.allow_regress)
    return G.EXIT[res["status"]]


if __name__ == "__main__":
    sys.exit(main())
