# 指数全景刷新报告

- 结果：**部分成功：验证通过并已发布，但有来源沿用旧缓存或未联网（见下表），不代表全部最新**（退出码 10）
- 模式：online；开始 2026-12-29T20:21:48Z（北京 2026-12-30T04:21:48+08:00），结束 2026-12-29T20:41:55Z
- 数据包 asOf：2026-12-29（上一版 2026-12-29）。**生成时间不等于数据时间**，各字段日期见下表
- 已发布：是；备份：data/refresh-backups/20261229T202148Z；失败现场：data/refresh-work/20261229T202148Z

## 各步骤

| 步骤 | 状态 | 说明 | 秒 |
|---|---|---|---|
| 行情/中证 fetch_data | 失败→沿用旧缓存 | 31 处失败已保留旧数据；丢弃生产中不存在的新中证 store ['data/store/indicator_930050_CSI.csv', 'data/store/indicator_930606_CSI.csv', 'data/store/indicator_930651_CSI.csv', 'data/store/indicator_930653_CSI.csv', 'data/store/indicator_930697_CSI.csv', 'data/store/indicator_930713_CSI.csv', 'data/store/indicator_930743_CSI.csv', 'data/store/indicator_931066_CSI.csv', 'data/store/indicator_931079_CSI.csv', 'data/store/indicator_931151_CSI.csv', 'data/store/indicator_931152_CSI.csv', 'data/store/indicator_931160_CSI.csv', 'data/store/indicator_931643_CSI.csv', 'data/store/indicator_931719_CSI.csv', 'data/store/indicator_931775_CSI.csv', 'data/store/indicator_932000_CSI.csv', 'data/store/indicator_990001_CSI.csv', 'data/store/indicator_H30184_CSI.csv', 'data/store/indicator_H30199_CSI.csv', 'data/store/indicator_H30202_CSI.csv', 'data/store/indicator_H30269_CSI.csv', 'data/store/indicator_H30590_CSI.csv']（保持既有选源） | 672.2 |
| provider domestic | 成功 | 修订 0 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw） | 337.2 |
| provider supplemental | 部分成功 | 修订 0 个旧观测值；新字段 0；20 个请求错误（这些接口沿用上一份有效 raw） | 60.0 |
| 原站 EPS | 失败→沿用旧缓存 | 抓取失败，保留旧 raw：Error: Page.evaluate: Error: index panel unavailable
    at https://lishenqi.vip/:26615:21
    at async eval (eval at evaluate (:291:30), <anonymous>:9:13)
    at async <anonymous>:317:30 | 4.3 |
| provider constituent_fin | 成功 | 修订 0 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw） | 25.1 |
| 最终数据包 enrich-only | 成功 | 四个 provider 缓存统一生成 | 9.7 |
| 数据包门禁 | 成功 | 结构/观测/末日/选源/EPS 一一对应通过；manager_audit 通过；修订 0 个旧值 | 98.0 |
| 发布 | 成功 | 原子替换 58 个文件；备份 data/refresh-backups/20261229T202148Z | 0.3 |

## 问题明细（前 40 条）

- 行情/中证 fetch_data: s1_tencent 801010.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801010&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801030.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801030&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801040.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801040&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801050.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801050&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801080.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801080&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801110.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801110&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801120.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801120&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801130.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801140.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801150.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801160.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801170.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801180.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801200.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801210.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801230.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801710.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801720.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801730.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801740.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801750.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801760.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801770.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801780.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801790.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801880.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801890.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801950.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801960.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801970.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过

## 各指数字段真实最新日期（样本数·来源）

| 代码 | 名称 | 价格 | PE | PB | 股息率 | EPS | ROE |
|---|---|---|---|---|---|---|---|
| 000001.SH | 上证指数 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3700·domestic） | 2026-12-29（30·domestic） | 2026-12-29（54·domestic） | 2026-12-15（1067·original_eps） | — |
| 399001.SZ | 深证成指 | 2026-12-29（5341·tencent） | 2026-12-29（517·domestic） | 2026-12-29（517·domestic） | 2026-12-29（29·domestic） | 2026-12-15（1067·original_eps） | 2026-12-29（371·domestic） |
| 399006.SZ | 创业板指 | 2026-12-29（4027·cache+tencent） | 2026-12-29（517·domestic） | 2026-12-29（517·domestic） | 2026-12-29（29·domestic） | 2026-12-15（804·original_eps） | 2026-12-29（371·domestic） |
| 000688.SH | 科创50 | 2026-12-29（1695·cache+tencent） | 2026-12-29（1575·domestic） | 2026-12-29（362·domestic） | 2026-12-29（54·domestic） | 2026-12-15（311·original_eps） | 2026-12-29（362·domestic） |
| 000016.SH | 上证50 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3702·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | 2026-12-15（1067·original_eps） | 2026-12-29（372·domestic） |
| 000300.SH | 沪深300 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3702·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | 2026-12-15（1054·original_eps） | 2026-12-29（369·domestic） |
| 000905.SH | 中证500 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3702·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | 2026-12-15（969·original_eps） | 2026-12-29（371·domestic） |
| 000852.SH | 中证1000 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3522·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | 2026-12-15（592·original_eps） | 2026-12-29（371·domestic） |
| 000903.SH | 中证A100 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3702·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | 2026-12-15（1000·original_eps） | 2026-12-29（372·domestic） |
| 000906.SH | 中证800 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（54·domestic） | 2026-12-15（969·original_eps） | — |
| 000985.SH | 中证全指 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（54·domestic） | — | — |
| 399303.SZ | 国证2000 | 2026-12-29（3102·tencent） | 2026-12-28（26·domestic） | 2026-12-28（26·domestic） | — | — | — |
| 932000.CSI | 中证2000 | 2026-12-29（3160·csi） | 2026-12-29（861·csi） | — | 2026-12-29（54·domestic） | — | — |
| 000010.SH | 上证180 | 2026-12-29（5341·tencent） | 2026-12-29（3702·csi） | — | 2026-12-29（37·csi_indicator） | — | — |
| 000009.SH | 上证380 | 2026-12-29（3909·tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（37·csi_indicator） | — | — |
| 399004.SZ | 深证100R | 2026-12-29（5341·tencent） | — | — | — | — | — |
| 399005.SZ | 中小100 | 2026-12-29（4965·tencent） | — | — | — | — | — |
| 399106.SZ | 深证综指 | 2026-12-29（5341·tencent） | — | — | — | — | — |
| 399330.SZ | 深证100 | 2026-12-29（5085·tencent） | — | — | — | — | — |
| 399101.SZ | 中小综指 | 2026-12-29（5242·tencent） | — | — | — | — | — |
| 000510.SH | 中证A500 | 2026-12-29（5341·tencent） | 2026-12-29（562·domestic） | — | 2026-12-29（31·domestic） | — | — |
| 930050.CSI | 中证A50 | 2026-12-29（2915·csi） | 2026-12-29（727·csi） | — | 2026-12-29（31·domestic） | — | — |
| 000904.SH | 中证200 | 2026-12-29（5341·tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（31·domestic） | — | — |
| 000698.SH | 科创100 | 2026-12-29（1696·tencent） | 2026-12-29（845·domestic） | — | 2026-12-29（31·domestic） | — | — |
| 000680.SH | 科创综指 | 2026-12-29（1696·tencent） | 2026-12-29（511·domestic） | — | 2026-12-29（31·domestic） | — | — |
| 931643.CSI | 科创创业50 | 2026-12-29（1696·csi） | 2026-12-29（1367·csi） | — | 2026-12-29（31·domestic） | — | — |
| 399673.SZ | 创业板50 | 2026-12-29（3049·tencent） | 2026-12-28（12·domestic） | 2026-12-28（12·domestic） | — | — | — |
| 399850.SZ | 深证50 | 2026-12-29（778·tencent） | 2026-12-28（12·domestic） | 2026-12-28（12·domestic） | — | — | — |
| 000922.CSI | 中证红利 | 2026-12-29（5341·tencent） | 2026-12-29（3702·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | 2026-12-15（903·original_eps） | 2026-12-29（372·domestic） |
| 000932.SH | 中证消费 | 2026-12-29（4250·tencent） | 2026-12-29（3702·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | — | 2026-12-29（371·domestic） |
| 399967.SZ | 中证军工 | 2026-12-29（2766·tencent） | 2026-12-29（3100·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | 2026-12-15（631·original_eps） | 2026-12-29（371·domestic） |
| 399975.SZ | 证券公司 | 2026-12-29（2766·tencent） | 2026-12-29（2826·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | 2026-12-15（653·original_eps） | 2026-12-29（371·domestic） |
| 399986.SZ | 中证银行 | 2026-12-29（2766·tencent） | 2026-12-29（2826·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | 2026-12-15（653·original_eps） | 2026-12-29（372·domestic） |
| 399971.SZ | 中证传媒 | 2026-12-29（2766·tencent） | 2026-12-29（2954·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | — | 2026-12-29（372·domestic） |
| 000827.SH | 中证环保 | 2026-12-29（3640·tencent） | 2026-12-29（3702·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | 2026-12-15（691·original_eps） | 2026-12-29（371·domestic） |
| 000986.SH | 全指能源 | 2026-12-29（4126·cache+tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（54·domestic） | — | — |
| 000987.SH | 全指材料 | 2026-12-29（4126·cache+tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（54·domestic） | — | — |
| 000988.SH | 全指工业 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（54·domestic） | — | — |
| 000989.SH | 全指可选 | 2026-12-29（4126·cache+tencent） | 2026-12-29（3702·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | — | 2026-12-29（372·domestic） |
| 000990.SH | 全指消费 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（54·domestic） | — | — |
| 000991.SH | 全指医药 | 2026-12-29（4126·cache+tencent） | 2026-12-29（3702·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | — | 2026-12-29（371·domestic） |
| 000992.SH | 全指金融 | 2026-12-29（4126·cache+tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（54·domestic） | — | — |
| 000993.SH | 全指信息 | 2026-12-29（4126·cache+tencent） | 2026-12-29（3702·domestic） | 2026-12-29（517·domestic） | 2026-12-29（54·domestic） | — | 2026-12-29（391·domestic） |
| 000994.SH | 全指通信 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（54·domestic） | — | — |
| 000995.SH | 全指公用 | 2026-12-29（5341·cache+tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（54·domestic） | — | — |
| H30184.CSI | 全指半导体 | 2026-12-29（5339·csi） | 2026-12-29（3285·domestic） | — | 2026-12-29（52·domestic） | — | — |
| H30202.CSI | 全指软件 | 2026-12-29（5339·csi） | 2026-12-29（3285·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 931160.CSI | 全指通信设备 | 2026-12-29（1908·csi） | 2026-12-29（1908·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 931775.CSI | 全指房地产 | 2026-12-29（5341·csi） | 2026-12-29（1295·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 930697.CSI | 全指家电 | 2026-12-29（5341·csi） | 2026-12-29（2803·domestic） | — | 2026-12-29（52·domestic） | — | — |
| H30199.CSI | 全指电力 | 2026-12-29（5339·csi） | 2026-12-29（3285·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 990001.CSI | 半导体芯片 | 2026-12-29（1661·csi） | 2026-12-29（1662·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 930651.CSI | 中证计算机 | 2026-12-29（5341·csi） | 2026-12-29（2824·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 930713.CSI | 人工智能 | 2026-12-29（3523·csi） | 2026-12-29（2784·domestic） | — | 2026-12-29（52·domestic） | — | — |
| H30590.CSI | 机器人 | 2026-12-29（3884·csi） | 2026-12-29（2902·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 931079.CSI | 5G通信 | 2026-12-29（2671·csi） | 2026-12-29（1869·domestic） | 2026-12-29（397·domestic） | 2026-12-29（52·domestic） | — | 2026-12-29（397·domestic） |
| 931151.CSI | 光伏产业 | 2026-12-29（3398·csi） | 2026-12-29（1872·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 399976.SZ | 新能源车 | 2026-12-29（2771·tencent） | 2026-12-29（2826·csi） | — | 2026-12-29（52·domestic） | — | — |
| 931719.CSI | 电池 | 2026-12-29（2915·csi） | 2026-12-29（1381·domestic） | — | 2026-12-29（52·domestic） | — | 2026-09-30（24·constituent_fin） |
| 399989.SZ | 中证医疗 | 2026-12-29（2771·tencent） | 2026-12-29（2826·csi） | 2026-12-29（517·domestic） | 2026-12-29（52·domestic） | — | 2026-12-29（517·domestic） |
| 931152.CSI | 创新药 | 2026-12-29（2915·csi） | 2026-12-29（1872·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 930743.CSI | 生物科技 | 2026-12-29（3640·csi） | 2026-12-29（2767·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 399997.SZ | 中证白酒 | 2026-12-29（2805·tencent） | 2026-12-29（2805·csi） | 2026-12-29（517·domestic） | 2026-12-29（52·domestic） | — | 2026-12-29（372·domestic） |
| 930653.CSI | 中证食品饮料 | 2026-12-29（5341·csi） | 2026-12-29（2824·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 399998.SZ | 中证煤炭 | 2026-12-29（2805·tencent） | 2026-12-29（2805·domestic） | 2026-12-29（517·domestic） | 2026-12-29（52·domestic） | — | 2026-12-29（372·domestic） |
| 000819.SH | 中证有色金属 | 2026-12-29（5341·tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 930606.CSI | 中证钢铁 | 2026-12-29（4370·csi） | 2026-12-29（2871·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 000949.SH | 中证农业 | 2026-12-29（5341·tencent） | 2026-12-29（3702·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 399973.SZ | 中证国防 | 2026-12-29（2766·tencent） | 2026-12-29（2954·domestic） | — | 2026-12-29（52·domestic） | — | — |
| 931066.CSI | 军工龙头 | 2026-12-29（3398·csi） | 2026-12-29（2172·domestic） | — | 2026-12-29（52·domestic） | — | — |
| H30269.CSI | 红利低波 | 2026-12-29（5099·csi） | 2026-12-29（3178·domestic） | 2026-12-29（517·domestic） | 2026-12-29（52·domestic） | — | 2026-12-29（372·domestic） |
| 399809.SZ | 保险主题 | 2026-12-29（2776·tencent） | 2026-12-29（2789·domestic） | — | 2026-12-29（52·domestic） | — | — |
| HSI.HK | 恒生指数 | 2026-12-29（5420·cache+tencent） | 2026-12-29（61·supplemental） | 2026-12-28（516·domestic） | 2026-12-29（61·supplemental） | — | 2026-12-28（370·domestic） |
| HSTECH.HK | 恒生科技 | 2026-12-29（1583·cache+tencent） | 2026-12-29（333·domestic） | 2026-12-29（333·domestic） | 2026-12-29（29·domestic） | — | 2026-12-29（333·domestic） |
| HSCEI.HK | 恒生国企 | 2026-12-29（5418·cache+tencent） | 2026-12-29（61·supplemental） | 2026-12-28（516·domestic） | 2026-12-29（61·supplemental） | — | 2026-12-28（371·domestic） |
| HSHYLV.HK | 恒生港股通红利低波 | 2026-12-29（1240·hsi） | 2026-12-29（41·supplemental） | — | 2026-12-29（41·supplemental） | — | — |
| HSSCNE.HK | 恒生港股通新经济 | 2026-12-29（1240·hsi） | 2026-12-28（418·domestic） | 2026-12-28（418·domestic） | 2026-12-28（11·domestic） | — | 2026-12-28（418·domestic） |
| HSMCHYI.HK | 恒生港股通内地红利 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSSCHKY.HK | 恒生港股通红利 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSHCI.HK | 恒生医疗保健 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSIDI.HK | 恒生创新药 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSBIO.HK | 恒生生物科技 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSSCSOY.HK | 恒生港股通央企红利 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSCSOE.HK | 恒生中国央企 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSSSHID.HK | 恒生沪深港创新药50 | 2026-12-29（1277·hsi） | — | — | — | — | — |
| HSSCID.HK | 恒生港股通创新药 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSCGSI.HK | 恒生消费 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSIII.HK | 恒生互联网科技 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSSCITI.HK | 恒生港股通科技 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSSCT.HK | 恒生港股通中国科技 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| HSISC.HK | 恒指港股通 | 2026-12-29（1240·hsi） | — | — | — | — | — |
| SPX.US | 标普500 | 2026-12-29（5535·cache+tencent） | 2026-12-24（7·supplemental） | 2026-12-28（516·domestic） | 2026-12-24（7·supplemental） | — | 2026-12-28（421·domestic） |
| NDX.US | 纳斯达克100 | 2026-12-29（5522·tencent） | 2026-12-24（7·supplemental） | 2026-12-28（514·domestic） | 2026-12-24（7·supplemental） | — | 2026-12-28（514·domestic） |
| DJI.US | 道琼斯工业 | 2026-12-29（5536·cache+tencent） | 2026-12-28（26·supplemental） | — | 2026-12-28（26·supplemental） | — | — |
| 801010.SI | 农林牧渔 | 2026-12-29（5319·swsresearch） | 2026-12-29（5311·swsresearch） | 2026-12-29（5313·swsresearch） | 2026-12-29（5300·swsresearch） | — | — |
| 801030.SI | 基础化工 | 2026-12-29（5319·swsresearch） | 2026-12-29（5311·swsresearch） | 2026-12-29（5313·swsresearch） | 2026-12-29（5300·swsresearch） | — | — |
| 801040.SI | 钢铁 | 2026-12-29（5319·swsresearch） | 2026-12-29（5310·swsresearch） | 2026-12-29（5312·swsresearch） | 2026-12-29（5298·swsresearch） | — | — |
| 801050.SI | 申万有色金属 | 2026-12-29（5319·swsresearch） | 2026-12-29（5311·swsresearch） | 2026-12-29（5313·swsresearch） | 2026-12-29（5300·swsresearch） | — | — |
| 801080.SI | 电子 | 2026-12-29（5319·swsresearch） | 2026-12-29（5310·swsresearch） | 2026-12-29（5312·swsresearch） | 2026-12-29（5299·swsresearch） | — | — |
| 801110.SI | 家用电器 | 2026-12-29（5319·swsresearch） | 2026-12-29（5311·swsresearch） | 2026-12-29（5313·swsresearch） | 2026-12-29（5300·swsresearch） | — | — |
| 801120.SI | 申万食品饮料 | 2026-12-29（5319·swsresearch） | 2026-12-29（5311·swsresearch） | 2026-12-29（5313·swsresearch） | 2026-12-29（5300·swsresearch） | — | — |
| 801130.SI | 纺织服饰 | 2026-12-29（5319·swsresearch） | 2026-12-29（5311·swsresearch） | 2026-12-29（5313·swsresearch） | 2026-12-29（5300·swsresearch） | — | — |
| 801140.SI | 轻工制造 | 2026-12-29（5319·swsresearch） | 2026-12-29（5310·swsresearch） | 2026-12-29（5312·swsresearch） | 2026-12-29（5299·swsresearch） | — | — |
| 801150.SI | 医药生物 | 2026-12-29（5319·swsresearch） | 2026-12-29（5310·swsresearch） | 2026-12-29（5312·swsresearch） | 2026-12-29（5299·swsresearch） | — | — |
| 801160.SI | 公用事业 | 2026-12-29（5319·swsresearch） | 2026-12-29（5311·swsresearch） | 2026-12-29（5313·swsresearch） | 2026-12-29（5300·swsresearch） | — | — |
| 801170.SI | 交通运输 | 2026-12-29（5319·swsresearch） | 2026-12-29（5310·swsresearch） | 2026-12-29（5312·swsresearch） | 2026-12-29（5299·swsresearch） | — | — |
| 801180.SI | 房地产 | 2026-12-29（5319·swsresearch） | 2026-12-29（5311·swsresearch） | 2026-12-29（5313·swsresearch） | 2026-12-29（5300·swsresearch） | — | — |
| 801200.SI | 商贸零售 | 2026-12-29（5319·swsresearch） | 2026-12-29（5311·swsresearch） | 2026-12-29（5313·swsresearch） | 2026-12-29（5300·swsresearch） | — | — |
| 801210.SI | 社会服务 | 2026-12-29（5319·swsresearch） | 2026-12-29（5311·swsresearch） | 2026-12-29（5313·swsresearch） | 2026-12-29（5300·swsresearch） | — | — |
| 801230.SI | 综合 | 2026-12-29（5319·swsresearch） | 2026-12-29（5311·swsresearch） | 2026-12-29（5313·swsresearch） | 2026-12-29（5300·swsresearch） | — | — |
| 801710.SI | 建筑材料 | 2026-12-29（3106·swsresearch） | 2026-12-29（3103·swsresearch） | 2026-12-29（3105·swsresearch） | 2026-12-29（3096·swsresearch） | — | — |
| 801720.SI | 建筑装饰 | 2026-12-29（3106·swsresearch） | 2026-12-29（3103·swsresearch） | 2026-12-29（3105·swsresearch） | 2026-12-29（3096·swsresearch） | — | — |
| 801730.SI | 电力设备 | 2026-12-29（3106·swsresearch） | 2026-12-29（3104·swsresearch） | 2026-12-29（3106·swsresearch） | 2026-12-29（3097·swsresearch） | — | — |
| 801740.SI | 国防军工 | 2026-12-29（3106·swsresearch） | 2026-12-29（3104·swsresearch） | 2026-12-29（3106·swsresearch） | 2026-12-29（3097·swsresearch） | — | — |
| 801750.SI | 计算机 | 2026-12-29（3106·swsresearch） | 2026-12-29（3104·swsresearch） | 2026-12-29（3106·swsresearch） | 2026-12-29（3097·swsresearch） | — | — |
| 801760.SI | 传媒 | 2026-12-29（3106·swsresearch） | 2026-12-29（3104·swsresearch） | 2026-12-29（3106·swsresearch） | 2026-12-29（3097·swsresearch） | — | — |
| 801770.SI | 通信 | 2026-12-29（3106·swsresearch） | 2026-12-29（3104·swsresearch） | 2026-12-29（3106·swsresearch） | 2026-12-29（3097·swsresearch） | — | — |
| 801780.SI | 银行 | 2026-12-29（3106·swsresearch） | 2026-12-29（3104·swsresearch） | 2026-12-29（3106·swsresearch） | 2026-12-29（3097·swsresearch） | — | — |
| 801790.SI | 非银金融 | 2026-12-29（3106·swsresearch） | 2026-12-29（3104·swsresearch） | 2026-12-29（3106·swsresearch） | 2026-12-29（3097·swsresearch） | — | — |
| 801880.SI | 汽车 | 2026-12-29（3106·swsresearch） | 2026-12-29（3103·swsresearch） | 2026-12-29（3105·swsresearch） | 2026-12-29（3096·swsresearch） | — | — |
| 801890.SI | 机械设备 | 2026-12-29（3106·swsresearch） | 2026-12-29（3103·swsresearch） | 2026-12-29（3105·swsresearch） | 2026-12-29（3096·swsresearch） | — | — |
| 801950.SI | 煤炭 | 2026-12-29（2400·swsresearch） | 2026-12-29（1212·swsresearch） | 2026-12-29（1212·swsresearch） | 2026-12-29（1210·swsresearch） | — | — |
| 801960.SI | 石油石化 | 2026-12-29（1212·swsresearch） | 2026-12-29（1212·swsresearch） | 2026-12-29（1212·swsresearch） | 2026-12-29（1210·swsresearch） | — | — |
| 801970.SI | 环保 | 2026-12-29（1212·swsresearch） | 2026-12-29（1212·swsresearch） | 2026-12-29（1212·swsresearch） | 2026-12-29（1210·swsresearch） | — | — |
| 801980.SI | 美容护理 | 2026-12-29（1212·swsresearch） | 2026-12-29（1212·swsresearch） | 2026-12-29（1212·swsresearch） | 2026-12-29（1210·swsresearch） | — | — |

## 历史修订（上游改了旧日期的值；不拒收，只列出）

- 无

口径：EPS 唯一来源为李神奇数据网（计算口径未核实，元/每股，每 5 个交易日取 1 点）；与 PE 来源不同、不可互相换算。
