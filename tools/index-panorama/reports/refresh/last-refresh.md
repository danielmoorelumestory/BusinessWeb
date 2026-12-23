# 指数全景刷新报告

- 结果：**部分成功：验证通过并已发布，但有来源沿用旧缓存或未联网（见下表），不代表全部最新**（退出码 10）
- 模式：online；开始 2026-12-23T12:33:24Z（北京 2026-12-23T20:33:24+08:00），结束 2026-12-23T12:53:14Z
- 数据包 asOf：2026-12-23（上一版 2026-12-22）。**生成时间不等于数据时间**，各字段日期见下表
- 已发布：是；备份：data/refresh-backups/20261223T123324Z；失败现场：data/refresh-work/20261223T123324Z

## 各步骤

| 步骤 | 状态 | 说明 | 秒 |
|---|---|---|---|
| 行情/中证 fetch_data | 失败→沿用旧缓存 | 31 处失败已保留旧数据；丢弃生产中不存在的新中证 store ['data/store/indicator_930050_CSI.csv', 'data/store/indicator_930606_CSI.csv', 'data/store/indicator_930651_CSI.csv', 'data/store/indicator_930653_CSI.csv', 'data/store/indicator_930697_CSI.csv', 'data/store/indicator_930713_CSI.csv', 'data/store/indicator_930743_CSI.csv', 'data/store/indicator_931066_CSI.csv', 'data/store/indicator_931079_CSI.csv', 'data/store/indicator_931151_CSI.csv', 'data/store/indicator_931152_CSI.csv', 'data/store/indicator_931160_CSI.csv', 'data/store/indicator_931643_CSI.csv', 'data/store/indicator_931719_CSI.csv', 'data/store/indicator_931775_CSI.csv', 'data/store/indicator_932000_CSI.csv', 'data/store/indicator_990001_CSI.csv', 'data/store/indicator_H30184_CSI.csv', 'data/store/indicator_H30199_CSI.csv', 'data/store/indicator_H30202_CSI.csv', 'data/store/indicator_H30269_CSI.csv', 'data/store/indicator_H30590_CSI.csv']（保持既有选源） | 654.0 |
| provider domestic | 成功 | 修订 0 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw）；蛋卷滚动尾点被更新尾点取代 51 列（已记入报告，非丢数据） | 335.9 |
| provider supplemental | 部分成功 | 修订 0 个旧观测值；新字段 0；20 个请求错误（这些接口沿用上一份有效 raw） | 76.9 |
| 原站 EPS | 失败→沿用旧缓存 | 抓取失败，保留旧 raw：Error: Page.evaluate: Error: index panel unavailable
    at https://lishenqi.vip/:26066:21
    at async eval (eval at evaluate (:291:30), <anonymous>:9:13)
    at async <anonymous>:317:30 | 3.8 |
| provider constituent_fin | 成功 | 修订 0 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw） | 34.9 |
| 最终数据包 enrich-only | 成功 | 四个 provider 缓存统一生成 | 7.4 |
| 数据包门禁 | 成功 | 结构/观测/末日/选源/EPS 一一对应通过；manager_audit 通过；修订 16 个旧值 | 75.5 |
| 发布 | 成功 | 原子替换 517 个文件；备份 data/refresh-backups/20261223T123324Z | 0.6 |

## 问题明细（前 40 条）

- 行情/中证 fetch_data: s1_tencent 801010.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801010&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801030.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801030&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801040.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801040&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801050.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801050&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801080.SI: 申万更新失败，保留已有数据：https://www.swsresearch.com/institute-sw/api/index_publish/trend/?swindexcode=801080&period=DAY -> TimeoutError: The read operation timed out
- 行情/中证 fetch_data: s1_tencent 801110.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
- 行情/中证 fetch_data: s1_tencent 801120.SI: 申万更新失败，保留已有数据：www.swsresearch.com 连续失败4次，本轮跳过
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
| 000001.SH | 上证指数 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3696·domestic） | 2026-12-23（26·domestic） | 2026-12-23（50·domestic） | 2026-12-15（1067·original_eps） | — |
| 399001.SZ | 深证成指 | 2026-12-23（5337·tencent） | 2026-12-23（517·domestic） | 2026-12-23（517·domestic） | 2026-12-23（25·domestic） | 2026-12-15（1067·original_eps） | 2026-12-23（370·domestic） |
| 399006.SZ | 创业板指 | 2026-12-23（4023·cache+tencent） | 2026-12-23（517·domestic） | 2026-12-23（517·domestic） | 2026-12-23（25·domestic） | 2026-12-15（804·original_eps） | 2026-12-23（370·domestic） |
| 000688.SH | 科创50 | 2026-12-23（1691·cache+tencent） | 2026-12-23（1571·domestic） | 2026-12-23（361·domestic） | 2026-12-23（50·domestic） | 2026-12-15（311·original_eps） | 2026-12-23（361·domestic） |
| 000016.SH | 上证50 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3698·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | 2026-12-15（1067·original_eps） | 2026-12-23（371·domestic） |
| 000300.SH | 沪深300 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3698·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | 2026-12-15（1054·original_eps） | 2026-12-23（368·domestic） |
| 000905.SH | 中证500 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3698·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | 2026-12-15（969·original_eps） | 2026-12-23（370·domestic） |
| 000852.SH | 中证1000 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3518·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | 2026-12-15（592·original_eps） | 2026-12-23（370·domestic） |
| 000903.SH | 中证A100 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3698·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | 2026-12-15（1000·original_eps） | 2026-12-23（371·domestic） |
| 000906.SH | 中证800 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（50·domestic） | 2026-12-15（969·original_eps） | — |
| 000985.SH | 中证全指 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（50·domestic） | — | — |
| 399303.SZ | 国证2000 | 2026-12-23（3098·tencent） | 2026-12-22（22·domestic） | 2026-12-22（22·domestic） | — | — | — |
| 932000.CSI | 中证2000 | 2026-12-23（3156·csi） | 2026-12-23（857·csi） | — | 2026-12-23（50·domestic） | — | — |
| 000010.SH | 上证180 | 2026-12-23（5337·tencent） | 2026-12-23（3698·csi） | — | 2026-12-23（33·csi_indicator） | — | — |
| 000009.SH | 上证380 | 2026-12-23（3905·tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（33·csi_indicator） | — | — |
| 399004.SZ | 深证100R | 2026-12-23（5337·tencent） | — | — | — | — | — |
| 399005.SZ | 中小100 | 2026-12-23（4961·tencent） | — | — | — | — | — |
| 399106.SZ | 深证综指 | 2026-12-23（5337·tencent） | — | — | — | — | — |
| 399330.SZ | 深证100 | 2026-12-23（5081·tencent） | — | — | — | — | — |
| 399101.SZ | 中小综指 | 2026-12-23（5238·tencent） | — | — | — | — | — |
| 000510.SH | 中证A500 | 2026-12-23（5337·tencent） | 2026-12-23（558·domestic） | — | 2026-12-23（27·domestic） | — | — |
| 930050.CSI | 中证A50 | 2026-12-23（2911·csi） | 2026-12-23（723·csi） | — | 2026-12-23（27·domestic） | — | — |
| 000904.SH | 中证200 | 2026-12-23（5337·tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（27·domestic） | — | — |
| 000698.SH | 科创100 | 2026-12-23（1692·tencent） | 2026-12-23（841·domestic） | — | 2026-12-23（27·domestic） | — | — |
| 000680.SH | 科创综指 | 2026-12-23（1692·tencent） | 2026-12-23（507·domestic） | — | 2026-12-23（27·domestic） | — | — |
| 931643.CSI | 科创创业50 | 2026-12-23（1692·csi） | 2026-12-23（1363·csi） | — | 2026-12-23（27·domestic） | — | — |
| 399673.SZ | 创业板50 | 2026-12-23（3045·tencent） | 2026-12-22（8·domestic） | 2026-12-22（8·domestic） | — | — | — |
| 399850.SZ | 深证50 | 2026-12-23（774·tencent） | 2026-12-22（8·domestic） | 2026-12-22（8·domestic） | — | — | — |
| 000922.CSI | 中证红利 | 2026-12-23（5337·tencent） | 2026-12-23（3698·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | 2026-12-15（903·original_eps） | 2026-12-23（371·domestic） |
| 000932.SH | 中证消费 | 2026-12-23（4246·tencent） | 2026-12-23（3698·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | — | 2026-12-23（370·domestic） |
| 399967.SZ | 中证军工 | 2026-12-23（2762·tencent） | 2026-12-23（3096·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | 2026-12-15（631·original_eps） | 2026-12-23（370·domestic） |
| 399975.SZ | 证券公司 | 2026-12-23（2762·tencent） | 2026-12-23（2822·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | 2026-12-15（653·original_eps） | 2026-12-23（370·domestic） |
| 399986.SZ | 中证银行 | 2026-12-23（2762·tencent） | 2026-12-23（2822·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | 2026-12-15（653·original_eps） | 2026-12-23（371·domestic） |
| 399971.SZ | 中证传媒 | 2026-12-23（2762·tencent） | 2026-12-23（2950·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | — | 2026-12-23（371·domestic） |
| 000827.SH | 中证环保 | 2026-12-23（3636·tencent） | 2026-12-23（3698·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | 2026-12-15（691·original_eps） | 2026-12-23（370·domestic） |
| 000986.SH | 全指能源 | 2026-12-23（4122·cache+tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（50·domestic） | — | — |
| 000987.SH | 全指材料 | 2026-12-23（4122·cache+tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（50·domestic） | — | — |
| 000988.SH | 全指工业 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（50·domestic） | — | — |
| 000989.SH | 全指可选 | 2026-12-23（4122·cache+tencent） | 2026-12-23（3698·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | — | 2026-12-23（371·domestic） |
| 000990.SH | 全指消费 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（50·domestic） | — | — |
| 000991.SH | 全指医药 | 2026-12-23（4122·cache+tencent） | 2026-12-23（3698·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | — | 2026-12-23（370·domestic） |
| 000992.SH | 全指金融 | 2026-12-23（4122·cache+tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（50·domestic） | — | — |
| 000993.SH | 全指信息 | 2026-12-23（4122·cache+tencent） | 2026-12-23（3698·domestic） | 2026-12-23（517·domestic） | 2026-12-23（50·domestic） | — | 2026-12-23（390·domestic） |
| 000994.SH | 全指通信 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（50·domestic） | — | — |
| 000995.SH | 全指公用 | 2026-12-23（5337·cache+tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（50·domestic） | — | — |
| H30184.CSI | 全指半导体 | 2026-12-23（5335·csi） | 2026-12-23（3281·domestic） | — | 2026-12-23（48·domestic） | — | — |
| H30202.CSI | 全指软件 | 2026-12-23（5335·csi） | 2026-12-23（3281·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 931160.CSI | 全指通信设备 | 2026-12-22（1903·csi） | 2026-12-23（1904·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 931775.CSI | 全指房地产 | 2026-12-23（5337·csi） | 2026-12-23（1291·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 930697.CSI | 全指家电 | 2026-12-23（5337·csi） | 2026-12-23（2799·domestic） | — | 2026-12-23（48·domestic） | — | — |
| H30199.CSI | 全指电力 | 2026-12-23（5335·csi） | 2026-12-23（3281·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 990001.CSI | 半导体芯片 | 2026-12-23（1657·csi） | 2026-12-23（1658·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 930651.CSI | 中证计算机 | 2026-12-23（5337·csi） | 2026-12-23（2820·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 930713.CSI | 人工智能 | 2026-12-23（3519·csi） | 2026-12-23（2780·domestic） | — | 2026-12-23（48·domestic） | — | — |
| H30590.CSI | 机器人 | 2026-12-23（3880·csi） | 2026-12-23（2898·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 931079.CSI | 5G通信 | 2026-12-23（2667·csi） | 2026-12-23（1865·domestic） | 2026-12-23（396·domestic） | 2026-12-23（48·domestic） | — | 2026-12-23（396·domestic） |
| 931151.CSI | 光伏产业 | 2026-12-23（3394·csi） | 2026-12-23（1868·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 399976.SZ | 新能源车 | 2026-12-23（2767·tencent） | 2026-12-23（2822·csi） | — | 2026-12-23（48·domestic） | — | — |
| 931719.CSI | 电池 | 2026-12-23（2911·csi） | 2026-12-23（1377·domestic） | — | 2026-12-23（48·domestic） | — | 2026-09-30（24·constituent_fin） |
| 399989.SZ | 中证医疗 | 2026-12-23（2767·tencent） | 2026-12-23（2822·csi） | 2026-12-23（517·domestic） | 2026-12-23（48·domestic） | — | 2026-12-23（517·domestic） |
| 931152.CSI | 创新药 | 2026-12-23（2911·csi） | 2026-12-23（1868·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 930743.CSI | 生物科技 | 2026-12-23（3636·csi） | 2026-12-23（2763·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 399997.SZ | 中证白酒 | 2026-12-23（2801·tencent） | 2026-12-23（2801·csi） | 2026-12-23（517·domestic） | 2026-12-23（48·domestic） | — | 2026-12-23（371·domestic） |
| 930653.CSI | 中证食品饮料 | 2026-12-23（5337·csi） | 2026-12-23（2820·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 399998.SZ | 中证煤炭 | 2026-12-23（2801·tencent） | 2026-12-23（2801·domestic） | 2026-12-23（517·domestic） | 2026-12-23（48·domestic） | — | 2026-12-23（371·domestic） |
| 000819.SH | 中证有色金属 | 2026-12-23（5337·tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 930606.CSI | 中证钢铁 | 2026-12-23（4366·csi） | 2026-12-23（2867·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 000949.SH | 中证农业 | 2026-12-23（5337·tencent） | 2026-12-23（3698·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 399973.SZ | 中证国防 | 2026-12-23（2762·tencent） | 2026-12-23（2950·domestic） | — | 2026-12-23（48·domestic） | — | — |
| 931066.CSI | 军工龙头 | 2026-12-23（3394·csi） | 2026-12-23（2168·domestic） | — | 2026-12-23（48·domestic） | — | — |
| H30269.CSI | 红利低波 | 2026-12-22（5094·csi） | 2026-12-23（3174·domestic） | 2026-12-23（517·domestic） | 2026-12-23（48·domestic） | — | 2026-12-23（371·domestic） |
| 399809.SZ | 保险主题 | 2026-12-23（2772·tencent） | 2026-12-23（2785·domestic） | — | 2026-12-23（48·domestic） | — | — |
| HSI.HK | 恒生指数 | 2026-12-23（5417·cache+tencent） | 2026-12-23（58·supplemental） | 2026-12-22（517·domestic） | 2026-12-23（58·supplemental） | — | 2026-12-22（370·domestic） |
| HSTECH.HK | 恒生科技 | 2026-12-23（1580·cache+tencent） | 2026-12-23（332·domestic） | 2026-12-23（332·domestic） | 2026-12-23（25·domestic） | — | 2026-12-23（332·domestic） |
| HSCEI.HK | 恒生国企 | 2026-12-23（5415·cache+tencent） | 2026-12-23（58·supplemental） | 2026-12-22（517·domestic） | 2026-12-23（58·supplemental） | — | 2026-12-22（371·domestic） |
| HSHYLV.HK | 恒生港股通红利低波 | 2026-12-23（1237·hsi） | 2026-12-23（38·supplemental） | — | 2026-12-23（38·supplemental） | — | — |
| HSSCNE.HK | 恒生港股通新经济 | 2026-12-23（1237·hsi） | 2026-12-22（418·domestic） | 2026-12-22（418·domestic） | 2026-12-22（7·domestic） | — | 2026-12-22（418·domestic） |
| HSMCHYI.HK | 恒生港股通内地红利 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSSCHKY.HK | 恒生港股通红利 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSHCI.HK | 恒生医疗保健 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSIDI.HK | 恒生创新药 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSBIO.HK | 恒生生物科技 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSSCSOY.HK | 恒生港股通央企红利 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSCSOE.HK | 恒生中国央企 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSSSHID.HK | 恒生沪深港创新药50 | 2026-12-23（1273·hsi） | — | — | — | — | — |
| HSSCID.HK | 恒生港股通创新药 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSCGSI.HK | 恒生消费 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSIII.HK | 恒生互联网科技 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSSCITI.HK | 恒生港股通科技 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSSCT.HK | 恒生港股通中国科技 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| HSISC.HK | 恒指港股通 | 2026-12-23（1237·hsi） | — | — | — | — | — |
| SPX.US | 标普500 | 2026-12-22（5531·cache+tencent） | 2026-12-18（6·supplemental） | 2026-12-22（517·domestic） | 2026-12-18（6·supplemental） | — | 2026-12-22（421·domestic） |
| NDX.US | 纳斯达克100 | 2026-12-22（5518·tencent） | 2026-12-18（6·supplemental） | 2026-12-22（515·domestic） | 2026-12-18（6·supplemental） | — | 2026-12-22（515·domestic） |
| DJI.US | 道琼斯工业 | 2026-12-22（5532·cache+tencent） | 2026-12-22（23·supplemental） | — | 2026-12-22（23·supplemental） | — | — |
| 801010.SI | 农林牧渔 | 2026-12-22（5314·swsresearch） | 2026-12-22（5306·swsresearch） | 2026-12-22（5308·swsresearch） | 2026-12-22（5295·swsresearch） | — | — |
| 801030.SI | 基础化工 | 2026-12-22（5314·swsresearch） | 2026-12-22（5306·swsresearch） | 2026-12-22（5308·swsresearch） | 2026-12-22（5295·swsresearch） | — | — |
| 801040.SI | 钢铁 | 2026-12-22（5314·swsresearch） | 2026-12-22（5305·swsresearch） | 2026-12-22（5307·swsresearch） | 2026-12-22（5293·swsresearch） | — | — |
| 801050.SI | 申万有色金属 | 2026-12-22（5314·swsresearch） | 2026-12-22（5306·swsresearch） | 2026-12-22（5308·swsresearch） | 2026-12-22（5295·swsresearch） | — | — |
| 801080.SI | 电子 | 2026-12-22（5314·swsresearch） | 2026-12-22（5305·swsresearch） | 2026-12-22（5307·swsresearch） | 2026-12-22（5294·swsresearch） | — | — |
| 801110.SI | 家用电器 | 2026-12-22（5314·swsresearch） | 2026-12-22（5306·swsresearch） | 2026-12-22（5308·swsresearch） | 2026-12-22（5295·swsresearch） | — | — |
| 801120.SI | 申万食品饮料 | 2026-12-22（5314·swsresearch） | 2026-12-22（5306·swsresearch） | 2026-12-22（5308·swsresearch） | 2026-12-22（5295·swsresearch） | — | — |
| 801130.SI | 纺织服饰 | 2026-12-22（5314·swsresearch） | 2026-12-22（5306·swsresearch） | 2026-12-22（5308·swsresearch） | 2026-12-22（5295·swsresearch） | — | — |
| 801140.SI | 轻工制造 | 2026-12-22（5314·swsresearch） | 2026-12-22（5305·swsresearch） | 2026-12-22（5307·swsresearch） | 2026-12-22（5294·swsresearch） | — | — |
| 801150.SI | 医药生物 | 2026-12-22（5314·swsresearch） | 2026-12-22（5305·swsresearch） | 2026-12-22（5307·swsresearch） | 2026-12-22（5294·swsresearch） | — | — |
| 801160.SI | 公用事业 | 2026-12-22（5314·swsresearch） | 2026-12-22（5306·swsresearch） | 2026-12-22（5308·swsresearch） | 2026-12-22（5295·swsresearch） | — | — |
| 801170.SI | 交通运输 | 2026-12-22（5314·swsresearch） | 2026-12-22（5305·swsresearch） | 2026-12-22（5307·swsresearch） | 2026-12-22（5294·swsresearch） | — | — |
| 801180.SI | 房地产 | 2026-12-22（5314·swsresearch） | 2026-12-22（5306·swsresearch） | 2026-12-22（5308·swsresearch） | 2026-12-22（5295·swsresearch） | — | — |
| 801200.SI | 商贸零售 | 2026-12-22（5314·swsresearch） | 2026-12-22（5306·swsresearch） | 2026-12-22（5308·swsresearch） | 2026-12-22（5295·swsresearch） | — | — |
| 801210.SI | 社会服务 | 2026-12-22（5314·swsresearch） | 2026-12-22（5306·swsresearch） | 2026-12-22（5308·swsresearch） | 2026-12-22（5295·swsresearch） | — | — |
| 801230.SI | 综合 | 2026-12-22（5314·swsresearch） | 2026-12-22（5306·swsresearch） | 2026-12-22（5308·swsresearch） | 2026-12-22（5295·swsresearch） | — | — |
| 801710.SI | 建筑材料 | 2026-12-22（3101·swsresearch） | 2026-12-22（3098·swsresearch） | 2026-12-22（3100·swsresearch） | 2026-12-22（3091·swsresearch） | — | — |
| 801720.SI | 建筑装饰 | 2026-12-22（3101·swsresearch） | 2026-12-22（3098·swsresearch） | 2026-12-22（3100·swsresearch） | 2026-12-22（3091·swsresearch） | — | — |
| 801730.SI | 电力设备 | 2026-12-22（3101·swsresearch） | 2026-12-22（3099·swsresearch） | 2026-12-22（3101·swsresearch） | 2026-12-22（3092·swsresearch） | — | — |
| 801740.SI | 国防军工 | 2026-12-22（3101·swsresearch） | 2026-12-22（3099·swsresearch） | 2026-12-22（3101·swsresearch） | 2026-12-22（3092·swsresearch） | — | — |
| 801750.SI | 计算机 | 2026-12-22（3101·swsresearch） | 2026-12-22（3099·swsresearch） | 2026-12-22（3101·swsresearch） | 2026-12-22（3092·swsresearch） | — | — |
| 801760.SI | 传媒 | 2026-12-22（3101·swsresearch） | 2026-12-22（3099·swsresearch） | 2026-12-22（3101·swsresearch） | 2026-12-22（3092·swsresearch） | — | — |
| 801770.SI | 通信 | 2026-12-22（3101·swsresearch） | 2026-12-22（3099·swsresearch） | 2026-12-22（3101·swsresearch） | 2026-12-22（3092·swsresearch） | — | — |
| 801780.SI | 银行 | 2026-12-22（3101·swsresearch） | 2026-12-22（3099·swsresearch） | 2026-12-22（3101·swsresearch） | 2026-12-22（3092·swsresearch） | — | — |
| 801790.SI | 非银金融 | 2026-12-22（3101·swsresearch） | 2026-12-22（3099·swsresearch） | 2026-12-22（3101·swsresearch） | 2026-12-22（3092·swsresearch） | — | — |
| 801880.SI | 汽车 | 2026-12-22（3101·swsresearch） | 2026-12-22（3098·swsresearch） | 2026-12-22（3100·swsresearch） | 2026-12-22（3091·swsresearch） | — | — |
| 801890.SI | 机械设备 | 2026-12-22（3101·swsresearch） | 2026-12-22（3098·swsresearch） | 2026-12-22（3100·swsresearch） | 2026-12-22（3091·swsresearch） | — | — |
| 801950.SI | 煤炭 | 2026-12-22（2395·swsresearch） | 2026-12-22（1207·swsresearch） | 2026-12-22（1207·swsresearch） | 2026-12-22（1205·swsresearch） | — | — |
| 801960.SI | 石油石化 | 2026-12-22（1207·swsresearch） | 2026-12-22（1207·swsresearch） | 2026-12-22（1207·swsresearch） | 2026-12-22（1205·swsresearch） | — | — |
| 801970.SI | 环保 | 2026-12-22（1207·swsresearch） | 2026-12-22（1207·swsresearch） | 2026-12-22（1207·swsresearch） | 2026-12-22（1205·swsresearch） | — | — |
| 801980.SI | 美容护理 | 2026-12-22（1207·swsresearch） | 2026-12-22（1207·swsresearch） | 2026-12-22（1207·swsresearch） | 2026-12-22（1205·swsresearch） | — | — |

## 历史修订（上游改了旧日期的值；不拒收，只列出）

- 399001.SZ.turn: 5 处，如 [('2026-12-16', 1.2865, 1.2869), ('2026-12-17', 1.2129, 1.2127)]
- 399006.SZ.turn: 5 处，如 [('2026-12-16', 2.2054, 2.2053), ('2026-12-17', 1.9639, 1.9635)]
- SPX.US.price: 1 处，如 [('2026-12-22', 7308.66, 7318.07)]
- SPX.US.chg: 1 处，如 [('2026-12-22', -0.55, -0.42)]
- NDX.US.price: 1 处，如 [('2026-12-22', 27491.75, 27528.26)]
- NDX.US.chg: 1 处，如 [('2026-12-22', -1.46, -1.33)]
- DJI.US.price: 1 处，如 [('2026-12-22', 49724.32, 49781.23)]
- DJI.US.chg: 1 处，如 [('2026-12-22', -0.15, -0.04)]

## 蛋卷滚动尾点替换（周一网格 + 最新交易日尾点；旧尾点被更新尾点取代，不是丢数据）

- 399001.SZ.pe: 2026-12-22=23.2961 → 新末日 2026-12-23
- 399001.SZ.pb: 2026-12-22=2.2166 → 新末日 2026-12-23
- 399001.SZ.roe: 2026-12-22=9.51 → 新末日 2026-12-23
- 399006.SZ.pe: 2026-12-22=26.4695 → 新末日 2026-12-23
- 399006.SZ.pb: 2026-12-22=3.7942 → 新末日 2026-12-23
- 399006.SZ.roe: 2026-12-22=14.33 → 新末日 2026-12-23
- 000688.SH.pb: 2026-12-22=7.2537 → 新末日 2026-12-23
- 000688.SH.roe: 2026-12-22=17.37 → 新末日 2026-12-23
- 000016.SH.pb: 2026-12-22=1.2841 → 新末日 2026-12-23
- 000016.SH.roe: 2026-12-22=10.83 → 新末日 2026-12-23
- 000300.SH.pb: 2026-12-22=1.3637 → 新末日 2026-12-23
- 000300.SH.roe: 2026-12-22=10.38 → 新末日 2026-12-23
- 000905.SH.pb: 2026-12-22=1.8984 → 新末日 2026-12-23
- 000905.SH.roe: 2026-12-22=7.36 → 新末日 2026-12-23
- 000852.SH.pb: 2026-12-22=1.9223 → 新末日 2026-12-23
- 000852.SH.roe: 2026-12-22=5.4 → 新末日 2026-12-23
- 000903.SH.pb: 2026-12-22=1.765 → 新末日 2026-12-23
- 000903.SH.roe: 2026-12-22=11.81 → 新末日 2026-12-23
- 000922.CSI.pb: 2026-12-22=0.8826 → 新末日 2026-12-23
- 000922.CSI.roe: 2026-12-22=9.77 → 新末日 2026-12-23
- 000932.SH.pb: 2026-12-22=4.0316 → 新末日 2026-12-23
- 000932.SH.roe: 2026-12-22=13.88 → 新末日 2026-12-23
- 399967.SZ.pb: 2026-12-22=2.8951 → 新末日 2026-12-23
- 399967.SZ.roe: 2026-12-22=5.5 → 新末日 2026-12-23
- 399975.SZ.pb: 2026-12-22=1.09 → 新末日 2026-12-23
- 399975.SZ.roe: 2026-12-22=9.29 → 新末日 2026-12-23
- 399986.SZ.pb: 2026-12-22=0.7312 → 新末日 2026-12-23
- 399986.SZ.roe: 2026-12-22=9.52 → 新末日 2026-12-23
- 399971.SZ.pb: 2026-12-22=2.0209 → 新末日 2026-12-23
- 399971.SZ.roe: 2026-12-22=6.08 → 新末日 2026-12-23
- 000827.SH.pb: 2026-12-22=1.9836 → 新末日 2026-12-23
- 000827.SH.roe: 2026-12-22=8.07 → 新末日 2026-12-23
- 000989.SH.pb: 2026-12-22=2.0061 → 新末日 2026-12-23
- 000989.SH.roe: 2026-12-22=9.01 → 新末日 2026-12-23
- 000991.SH.pb: 2026-12-22=2.886 → 新末日 2026-12-23
- 000991.SH.roe: 2026-12-22=10.09 → 新末日 2026-12-23
- 000993.SH.pb: 2026-12-22=4.6861 → 新末日 2026-12-23
- 000993.SH.roe: 2026-12-22=13.06 → 新末日 2026-12-23
- 931079.CSI.pb: 2026-12-22=3.7152 → 新末日 2026-12-23
- 931079.CSI.roe: 2026-12-22=16.25 → 新末日 2026-12-23
- 399989.SZ.pb: 2026-12-22=3.4233 → 新末日 2026-12-23
- 399989.SZ.roe: 2026-12-22=12.35 → 新末日 2026-12-23
- 399997.SZ.pb: 2026-12-22=4.7666 → 新末日 2026-12-23
- 399997.SZ.roe: 2026-12-22=19.77 → 新末日 2026-12-23
- 399998.SZ.pb: 2026-12-22=1.8595 → 新末日 2026-12-23
- 399998.SZ.roe: 2026-12-22=10.19 → 新末日 2026-12-23
- H30269.CSI.pb: 2026-12-22=0.8685 → 新末日 2026-12-23
- H30269.CSI.roe: 2026-12-22=9.61 → 新末日 2026-12-23
- HSTECH.HK.pe: 2026-12-22=16.9992 → 新末日 2026-12-23
- HSTECH.HK.pb: 2026-12-22=1.9742 → 新末日 2026-12-23
- HSTECH.HK.roe: 2026-12-22=11.61 → 新末日 2026-12-23

## 最早端裁剪（上游滚动窗口，新样本≥原 90%）

- 399001.SZ.pe 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 399001.SZ.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 399006.SZ.pe 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 399006.SZ.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 000016.SH.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 000300.SH.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 000905.SH.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 000852.SH.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 000903.SH.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 000922.CSI.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 000932.SH.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 399967.SZ.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 399975.SZ.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 399986.SZ.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 399971.SZ.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 000827.SH.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 000989.SH.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 000991.SH.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 000993.SH.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 399989.SZ.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 399989.SZ.roe 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 399997.SZ.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- 399998.SZ.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- H30269.CSI.pb 最早端裁掉 2 个（2016-12-22~2016-12-27）
- HSI.HK.pb 最早端裁掉 2 个（2016-12-21~2016-12-26）
- HSCEI.HK.pb 最早端裁掉 2 个（2016-12-21~2016-12-26）
- SPX.US.pb 最早端裁掉 2 个（2016-12-21~2016-12-26）
- NDX.US.pb 最早端裁掉 2 个（2016-12-21~2016-12-26）
- NDX.US.roe 最早端裁掉 2 个（2016-12-21~2016-12-26）

口径：EPS 唯一来源为李神奇数据网（计算口径未核实，元/每股，每 5 个交易日取 1 点）；与 PE 来源不同、不可互相换算。
