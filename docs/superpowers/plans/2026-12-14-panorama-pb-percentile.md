# 指数全景榜 PB 分位列 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 指数全景榜在「PB(倍)」后加「PB分位·<区间>」列与「按PB分位」排序。

**Architecture:** 只改首页模块 home.js：buildRows 多算一份 pb 的 stats/pctView，pctCell 参数化为同时服务 PE/PB，SORTS 增加 pbpct。不动数据与 analytics.js。

**Tech Stack:** 经典浏览器脚本（ES5 风格）、node:test + vm 渲染测试。

**Spec:** `docs/superpowers/specs/2026-12-14-panorama-pb-percentile-design.md`

## Global Constraints

- `tools/index-panorama/home.js` 与 `public/index-panorama/home.js` 改完后必须逐字节相同。
- 列头文字：`PB分位·` + RANGE_LABEL[区间]；排序按钮文字：`按PB分位`。
- 本地预览、用户确认后才 commit/push（BusinessWeb 规则）。

## Review Focus

- 来源声明 `single` 的 PB（上证指数、国证2000）→ 显示「仅单期·历史样本不足」，不画分位条、不评冷热，按 PB 分位排序时置后。
- 无任何 PB 观测 → 「—」，排序置后。
- PE 分位列行为不变（既有测试保持通过）。
- 周频 PB → n 后标「周频」。

---

### Task 1: PB 分位列 + 排序

**Files:**
- Modify: `tools/index-panorama/home.js`（SORTS、buildRows、sortRows、defaultDir、pctCell、rankHTML 表头与行、口径说明）
- Copy to: `public/index-panorama/home.js`
- Test: `tools/index-panorama/tests/sparse_views.test.cjs`

**Interfaces:**
- Produces: 行对象新增 `pbPct, pbPctKind, pbPctFreq, pbPctN`；`pctCell(kind, pct, n, freq)`（PE/PB 共用）；排序键 `pbpct`。

- [ ] **Step 1: 写失败测试** `首页榜单：PB 分位列与按PB分位排序`：fixture 一只 PB 周频 12 个观测（最新为最高 → 100%/hot、`n=12 周频`）、一只 PB 单期（`仅单期·历史样本不足`、无 pct-bar）、一只无 PB（`—`）；表头含 `PB分位·近10年`；点 `data-key="pbpct"` 后出现 `按PB分位 ↑`，单期/无 PB 行排在有分位行之后。
- [ ] **Step 2: 运行** `node --test tests/sparse_views.test.cjs`，期望新测试 FAIL。
- [ ] **Step 3: 实现**（见 Interfaces）。
- [ ] **Step 4: 运行** `node --test tests/*.cjs`，期望全部 PASS；`cp` 到 public 后 `cmp` 两份一致。
- [ ] **Step 5: 本地预览** 在 `public/` 起 `python3 -m http.server 4399`，用真实数据目测；等用户确认后 commit + push。
