# 指数全景刷新报告

- 结果：**部分成功：验证通过并已发布，但有来源沿用旧缓存或未联网（见下表），不代表全部最新**（退出码 10）
- 模式：online；开始 2026-12-30T19:53:29Z（北京 2026-12-31T03:53:29+08:00），结束 2026-12-30T20:04:22Z
- 数据包 asOf：2026-12-30（上一版 2026-12-30）。**生成时间不等于数据时间**，各字段日期见下表
- 已发布：是；备份：data/refresh-backups/20261230T195329Z；失败现场：data/refresh-work/20261230T195329Z

## 各步骤

| 步骤 | 状态 | 说明 | 秒 |
|---|---|---|---|
| 行情/中证 fetch_data | 成功 | 腾讯和申万行情在线刷新；中证仅刷新生产已有中证 store 的指数；丢弃生产中不存在的新中证 store ['data/store/indicator_930050_CSI.csv', 'data/store/indicator_930606_CSI.csv', 'data/store/indicator_930651_CSI.csv', 'data/store/indicator_930653_CSI.csv', 'data/store/indicator_930697_CSI.csv', 'data/store/indicator_930713_CSI.csv', 'data/store/indicator_930743_CSI.csv', 'data/store/indicator_931066_CSI.csv', 'data/store/indicator_931079_CSI.csv', 'data/store/indicator_931151_CSI.csv', 'data/store/indicator_931152_CSI.csv', 'data/store/indicator_931160_CSI.csv', 'data/store/indicator_931643_CSI.csv', 'data/store/indicator_931719_CSI.csv', 'data/store/indicator_931775_CSI.csv', 'data/store/indicator_932000_CSI.csv', 'data/store/indicator_990001_CSI.csv', 'data/store/indicator_H30184_CSI.csv', 'data/store/indicator_H30199_CSI.csv', 'data/store/indicator_H30202_CSI.csv', 'data/store/indicator_H30269_CSI.csv', 'data/store/indicator_H30590_CSI.csv']（保持既有选源） | 182.1 |
| provider domestic | 成功 | 修订 0 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw） | 282.0 |
| provider supplemental | 部分成功 | 修订 0 个旧观测值；新字段 0；20 个请求错误（这些接口沿用上一份有效 raw） | 56.6 |
| 原站 EPS | 失败→沿用旧缓存 | 抓取失败，保留旧 raw：Error: Page.evaluate: Error: index panel unavailable
    at https://lishenqi.vip/:26615:21
    at async eval (eval at evaluate (:291:30), <anonymous>:9:13)
    at async <anonymous>:317:30 | 4.4 |
| provider constituent_fin | 成功 | 修订 0 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw） | 27.6 |
| 最终数据包 enrich-only | 成功 | 四个 provider 缓存统一生成 | 9.0 |
| 数据包门禁 | 成功 | 结构/观测/末日/选源/EPS 一一对应通过；manager_audit 通过；修订 0 个旧值 | 90.3 |
| 发布 | 成功 | 原子替换 59 个文件；备份 data/refresh-backups/20261230T195329Z | 0.6 |

## 各指数字段真实最新日期（样本数·来源）

| 代码 | 名称 | 价格 | PE | PB | 股息率 | EPS | ROE |
|---|---|---|---|---|---|---|---|
| 000001.SH | 上证指数 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3701·domestic） | 2026-12-30（31·domestic） | 2026-12-30（55·domestic） | 2026-12-15（1067·original_eps） | — |
| 399001.SZ | 深证成指 | 2026-12-30（5342·tencent） | 2026-12-30（517·domestic） | 2026-12-30（517·domestic） | 2026-12-30（30·domestic） | 2026-12-15（1067·original_eps） | 2026-12-30（371·domestic） |
| 399006.SZ | 创业板指 | 2026-12-30（4028·cache+tencent） | 2026-12-30（517·domestic） | 2026-12-30（517·domestic） | 2026-12-30（30·domestic） | 2026-12-15（804·original_eps） | 2026-12-30（371·domestic） |
| 000688.SH | 科创50 | 2026-12-30（1696·cache+tencent） | 2026-12-30（1576·domestic） | 2026-12-30（362·domestic） | 2026-12-30（55·domestic） | 2026-12-15（311·original_eps） | 2026-12-30（362·domestic） |
| 000016.SH | 上证50 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3703·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | 2026-12-15（1067·original_eps） | 2026-12-30（372·domestic） |
| 000300.SH | 沪深300 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3703·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | 2026-12-15（1054·original_eps） | 2026-12-30（369·domestic） |
| 000905.SH | 中证500 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3703·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | 2026-12-15（969·original_eps） | 2026-12-30（371·domestic） |
| 000852.SH | 中证1000 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3523·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | 2026-12-15（592·original_eps） | 2026-12-30（371·domestic） |
| 000903.SH | 中证A100 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3703·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | 2026-12-15（1000·original_eps） | 2026-12-30（372·domestic） |
| 000906.SH | 中证800 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（55·domestic） | 2026-12-15（969·original_eps） | — |
| 000985.SH | 中证全指 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（55·domestic） | — | — |
| 399303.SZ | 国证2000 | 2026-12-30（3103·tencent） | 2026-12-29（27·domestic） | 2026-12-29（27·domestic） | — | — | — |
| 932000.CSI | 中证2000 | 2026-12-30（3161·csi） | 2026-12-30（862·csi） | — | 2026-12-30（55·domestic） | — | — |
| 000010.SH | 上证180 | 2026-12-30（5342·tencent） | 2026-12-30（3703·csi） | — | 2026-12-30（38·csi_indicator） | — | — |
| 000009.SH | 上证380 | 2026-12-30（3910·tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（38·csi_indicator） | — | — |
| 399004.SZ | 深证100R | 2026-12-30（5342·tencent） | — | — | — | — | — |
| 399005.SZ | 中小100 | 2026-12-30（4966·tencent） | — | — | — | — | — |
| 399106.SZ | 深证综指 | 2026-12-30（5342·tencent） | — | — | — | — | — |
| 399330.SZ | 深证100 | 2026-12-30（5086·tencent） | — | — | — | — | — |
| 399101.SZ | 中小综指 | 2026-12-30（5243·tencent） | — | — | — | — | — |
| 000510.SH | 中证A500 | 2026-12-30（5342·tencent） | 2026-12-30（563·domestic） | — | 2026-12-30（32·domestic） | — | — |
| 930050.CSI | 中证A50 | 2026-12-30（2916·csi） | 2026-12-30（728·csi） | — | 2026-12-30（32·domestic） | — | — |
| 000904.SH | 中证200 | 2026-12-30（5342·tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（32·domestic） | — | — |
| 000698.SH | 科创100 | 2026-12-30（1697·tencent） | 2026-12-30（846·domestic） | — | 2026-12-30（32·domestic） | — | — |
| 000680.SH | 科创综指 | 2026-12-30（1697·tencent） | 2026-12-30（512·domestic） | — | 2026-12-30（32·domestic） | — | — |
| 931643.CSI | 科创创业50 | 2026-12-30（1697·csi） | 2026-12-30（1368·csi） | — | 2026-12-30（32·domestic） | — | — |
| 399673.SZ | 创业板50 | 2026-12-30（3050·tencent） | 2026-12-29（13·domestic） | 2026-12-29（13·domestic） | — | — | — |
| 399850.SZ | 深证50 | 2026-12-30（779·tencent） | 2026-12-29（13·domestic） | 2026-12-29（13·domestic） | — | — | — |
| 000922.CSI | 中证红利 | 2026-12-30（5342·tencent） | 2026-12-30（3703·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | 2026-12-15（903·original_eps） | 2026-12-30（372·domestic） |
| 000932.SH | 中证消费 | 2026-12-30（4251·tencent） | 2026-12-30（3703·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | — | 2026-12-30（371·domestic） |
| 399967.SZ | 中证军工 | 2026-12-30（2767·tencent） | 2026-12-30（3101·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | 2026-12-15（631·original_eps） | 2026-12-30（371·domestic） |
| 399975.SZ | 证券公司 | 2026-12-30（2767·tencent） | 2026-12-30（2827·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | 2026-12-15（653·original_eps） | 2026-12-30（371·domestic） |
| 399986.SZ | 中证银行 | 2026-12-30（2767·tencent） | 2026-12-30（2827·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | 2026-12-15（653·original_eps） | 2026-12-30（372·domestic） |
| 399971.SZ | 中证传媒 | 2026-12-30（2767·tencent） | 2026-12-30（2955·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | — | 2026-12-30（372·domestic） |
| 000827.SH | 中证环保 | 2026-12-30（3641·tencent） | 2026-12-30（3703·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | 2026-12-15（691·original_eps） | 2026-12-30（371·domestic） |
| 000986.SH | 全指能源 | 2026-12-30（4127·cache+tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（55·domestic） | — | — |
| 000987.SH | 全指材料 | 2026-12-30（4127·cache+tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（55·domestic） | — | — |
| 000988.SH | 全指工业 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（55·domestic） | — | — |
| 000989.SH | 全指可选 | 2026-12-30（4127·cache+tencent） | 2026-12-30（3703·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | — | 2026-12-30（372·domestic） |
| 000990.SH | 全指消费 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（55·domestic） | — | — |
| 000991.SH | 全指医药 | 2026-12-30（4127·cache+tencent） | 2026-12-30（3703·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | — | 2026-12-30（371·domestic） |
| 000992.SH | 全指金融 | 2026-12-30（4127·cache+tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（55·domestic） | — | — |
| 000993.SH | 全指信息 | 2026-12-30（4127·cache+tencent） | 2026-12-30（3703·domestic） | 2026-12-30（517·domestic） | 2026-12-30（55·domestic） | — | 2026-12-30（391·domestic） |
| 000994.SH | 全指通信 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（55·domestic） | — | — |
| 000995.SH | 全指公用 | 2026-12-30（5342·cache+tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（55·domestic） | — | — |
| H30184.CSI | 全指半导体 | 2026-12-30（5340·csi） | 2026-12-30（3286·domestic） | — | 2026-12-30（53·domestic） | — | — |
| H30202.CSI | 全指软件 | 2026-12-30（5340·csi） | 2026-12-30（3286·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 931160.CSI | 全指通信设备 | 2026-12-30（1909·csi） | 2026-12-30（1909·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 931775.CSI | 全指房地产 | 2026-12-30（5342·csi） | 2026-12-30（1296·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 930697.CSI | 全指家电 | 2026-12-30（5342·csi） | 2026-12-30（2804·domestic） | — | 2026-12-30（53·domestic） | — | — |
| H30199.CSI | 全指电力 | 2026-12-30（5340·csi） | 2026-12-30（3286·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 990001.CSI | 半导体芯片 | 2026-12-30（1662·csi） | 2026-12-30（1663·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 930651.CSI | 中证计算机 | 2026-12-30（5342·csi） | 2026-12-30（2825·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 930713.CSI | 人工智能 | 2026-12-30（3524·csi） | 2026-12-30（2785·domestic） | — | 2026-12-30（53·domestic） | — | — |
| H30590.CSI | 机器人 | 2026-12-30（3885·csi） | 2026-12-30（2903·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 931079.CSI | 5G通信 | 2026-12-30（2672·csi） | 2026-12-30（1870·domestic） | 2026-12-30（397·domestic） | 2026-12-30（53·domestic） | — | 2026-12-30（397·domestic） |
| 931151.CSI | 光伏产业 | 2026-12-30（3399·csi） | 2026-12-30（1873·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 399976.SZ | 新能源车 | 2026-12-30（2772·tencent） | 2026-12-30（2827·csi） | — | 2026-12-30（53·domestic） | — | — |
| 931719.CSI | 电池 | 2026-12-30（2916·csi） | 2026-12-30（1382·domestic） | — | 2026-12-30（53·domestic） | — | 2026-09-30（24·constituent_fin） |
| 399989.SZ | 中证医疗 | 2026-12-30（2772·tencent） | 2026-12-30（2827·csi） | 2026-12-30（517·domestic） | 2026-12-30（53·domestic） | — | 2026-12-30（517·domestic） |
| 931152.CSI | 创新药 | 2026-12-30（2916·csi） | 2026-12-30（1873·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 930743.CSI | 生物科技 | 2026-12-30（3641·csi） | 2026-12-30（2768·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 399997.SZ | 中证白酒 | 2026-12-30（2806·tencent） | 2026-12-30（2806·csi） | 2026-12-30（517·domestic） | 2026-12-30（53·domestic） | — | 2026-12-30（372·domestic） |
| 930653.CSI | 中证食品饮料 | 2026-12-30（5342·csi） | 2026-12-30（2825·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 399998.SZ | 中证煤炭 | 2026-12-30（2806·tencent） | 2026-12-30（2806·domestic） | 2026-12-30（517·domestic） | 2026-12-30（53·domestic） | — | 2026-12-30（372·domestic） |
| 000819.SH | 中证有色金属 | 2026-12-30（5342·tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 930606.CSI | 中证钢铁 | 2026-12-30（4371·csi） | 2026-12-30（2872·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 000949.SH | 中证农业 | 2026-12-30（5342·tencent） | 2026-12-30（3703·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 399973.SZ | 中证国防 | 2026-12-30（2767·tencent） | 2026-12-30（2955·domestic） | — | 2026-12-30（53·domestic） | — | — |
| 931066.CSI | 军工龙头 | 2026-12-30（3399·csi） | 2026-12-30（2173·domestic） | — | 2026-12-30（53·domestic） | — | — |
| H30269.CSI | 红利低波 | 2026-12-30（5100·csi） | 2026-12-30（3179·domestic） | 2026-12-30（517·domestic） | 2026-12-30（53·domestic） | — | 2026-12-30（372·domestic） |
| 399809.SZ | 保险主题 | 2026-12-30（2777·tencent） | 2026-12-30（2790·domestic） | — | 2026-12-30（53·domestic） | — | — |
| HSI.HK | 恒生指数 | 2026-12-30（5421·cache+tencent） | 2026-12-30（62·supplemental） | 2026-12-29（517·domestic） | 2026-12-30（62·supplemental） | — | 2026-12-29（371·domestic） |
| HSTECH.HK | 恒生科技 | 2026-12-30（1584·cache+tencent） | 2026-12-30（333·domestic） | 2026-12-30（333·domestic） | 2026-12-30（30·domestic） | — | 2026-12-30（333·domestic） |
| HSCEI.HK | 恒生国企 | 2026-12-30（5419·cache+tencent） | 2026-12-30（62·supplemental） | 2026-12-29（517·domestic） | 2026-12-30（62·supplemental） | — | 2026-12-29（372·domestic） |
| HSHYLV.HK | 恒生港股通红利低波 | 2026-12-30（1241·hsi） | 2026-12-30（42·supplemental） | — | 2026-12-30（42·supplemental） | — | — |
| HSSCNE.HK | 恒生港股通新经济 | 2026-12-30（1241·hsi） | 2026-12-29（419·domestic） | 2026-12-29（419·domestic） | 2026-12-29（12·domestic） | — | 2026-12-29（419·domestic） |
| HSMCHYI.HK | 恒生港股通内地红利 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSSCHKY.HK | 恒生港股通红利 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSHCI.HK | 恒生医疗保健 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSIDI.HK | 恒生创新药 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSBIO.HK | 恒生生物科技 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSSCSOY.HK | 恒生港股通央企红利 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSCSOE.HK | 恒生中国央企 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSSSHID.HK | 恒生沪深港创新药50 | 2026-12-30（1278·hsi） | — | — | — | — | — |
| HSSCID.HK | 恒生港股通创新药 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSCGSI.HK | 恒生消费 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSIII.HK | 恒生互联网科技 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSSCITI.HK | 恒生港股通科技 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSSCT.HK | 恒生港股通中国科技 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| HSISC.HK | 恒指港股通 | 2026-12-30（1241·hsi） | — | — | — | — | — |
| SPX.US | 标普500 | 2026-12-30（5536·cache+tencent） | 2026-12-24（7·supplemental） | 2026-12-29（517·domestic） | 2026-12-24（7·supplemental） | — | 2026-12-29（422·domestic） |
| NDX.US | 纳斯达克100 | 2026-12-30（5523·tencent） | 2026-12-24（7·supplemental） | 2026-12-29（515·domestic） | 2026-12-24（7·supplemental） | — | 2026-12-29（515·domestic） |
| DJI.US | 道琼斯工业 | 2026-12-30（5537·cache+tencent） | 2026-12-29（27·supplemental） | — | 2026-12-29（27·supplemental） | — | — |
| 801010.SI | 农林牧渔 | 2026-12-30（5320·swsresearch） | 2026-12-30（5312·swsresearch） | 2026-12-30（5314·swsresearch） | 2026-12-30（5301·swsresearch） | — | — |
| 801030.SI | 基础化工 | 2026-12-30（5320·swsresearch） | 2026-12-30（5312·swsresearch） | 2026-12-30（5314·swsresearch） | 2026-12-30（5301·swsresearch） | — | — |
| 801040.SI | 钢铁 | 2026-12-30（5320·swsresearch） | 2026-12-30（5311·swsresearch） | 2026-12-30（5313·swsresearch） | 2026-12-30（5299·swsresearch） | — | — |
| 801050.SI | 申万有色金属 | 2026-12-30（5320·swsresearch） | 2026-12-30（5312·swsresearch） | 2026-12-30（5314·swsresearch） | 2026-12-30（5301·swsresearch） | — | — |
| 801080.SI | 电子 | 2026-12-30（5320·swsresearch） | 2026-12-30（5311·swsresearch） | 2026-12-30（5313·swsresearch） | 2026-12-30（5300·swsresearch） | — | — |
| 801110.SI | 家用电器 | 2026-12-30（5320·swsresearch） | 2026-12-30（5312·swsresearch） | 2026-12-30（5314·swsresearch） | 2026-12-30（5301·swsresearch） | — | — |
| 801120.SI | 申万食品饮料 | 2026-12-30（5320·swsresearch） | 2026-12-30（5312·swsresearch） | 2026-12-30（5314·swsresearch） | 2026-12-30（5301·swsresearch） | — | — |
| 801130.SI | 纺织服饰 | 2026-12-30（5320·swsresearch） | 2026-12-30（5312·swsresearch） | 2026-12-30（5314·swsresearch） | 2026-12-30（5301·swsresearch） | — | — |
| 801140.SI | 轻工制造 | 2026-12-30（5320·swsresearch） | 2026-12-30（5311·swsresearch） | 2026-12-30（5313·swsresearch） | 2026-12-30（5300·swsresearch） | — | — |
| 801150.SI | 医药生物 | 2026-12-30（5320·swsresearch） | 2026-12-30（5311·swsresearch） | 2026-12-30（5313·swsresearch） | 2026-12-30（5300·swsresearch） | — | — |
| 801160.SI | 公用事业 | 2026-12-30（5320·swsresearch） | 2026-12-30（5312·swsresearch） | 2026-12-30（5314·swsresearch） | 2026-12-30（5301·swsresearch） | — | — |
| 801170.SI | 交通运输 | 2026-12-30（5320·swsresearch） | 2026-12-30（5311·swsresearch） | 2026-12-30（5313·swsresearch） | 2026-12-30（5300·swsresearch） | — | — |
| 801180.SI | 房地产 | 2026-12-30（5320·swsresearch） | 2026-12-30（5312·swsresearch） | 2026-12-30（5314·swsresearch） | 2026-12-30（5301·swsresearch） | — | — |
| 801200.SI | 商贸零售 | 2026-12-30（5320·swsresearch） | 2026-12-30（5312·swsresearch） | 2026-12-30（5314·swsresearch） | 2026-12-30（5301·swsresearch） | — | — |
| 801210.SI | 社会服务 | 2026-12-30（5320·swsresearch） | 2026-12-30（5312·swsresearch） | 2026-12-30（5314·swsresearch） | 2026-12-30（5301·swsresearch） | — | — |
| 801230.SI | 综合 | 2026-12-30（5320·swsresearch） | 2026-12-30（5312·swsresearch） | 2026-12-30（5314·swsresearch） | 2026-12-30（5301·swsresearch） | — | — |
| 801710.SI | 建筑材料 | 2026-12-30（3107·swsresearch） | 2026-12-30（3104·swsresearch） | 2026-12-30（3106·swsresearch） | 2026-12-30（3097·swsresearch） | — | — |
| 801720.SI | 建筑装饰 | 2026-12-30（3107·swsresearch） | 2026-12-30（3104·swsresearch） | 2026-12-30（3106·swsresearch） | 2026-12-30（3097·swsresearch） | — | — |
| 801730.SI | 电力设备 | 2026-12-30（3107·swsresearch） | 2026-12-30（3105·swsresearch） | 2026-12-30（3107·swsresearch） | 2026-12-30（3098·swsresearch） | — | — |
| 801740.SI | 国防军工 | 2026-12-30（3107·swsresearch） | 2026-12-30（3105·swsresearch） | 2026-12-30（3107·swsresearch） | 2026-12-30（3098·swsresearch） | — | — |
| 801750.SI | 计算机 | 2026-12-30（3107·swsresearch） | 2026-12-30（3105·swsresearch） | 2026-12-30（3107·swsresearch） | 2026-12-30（3098·swsresearch） | — | — |
| 801760.SI | 传媒 | 2026-12-30（3107·swsresearch） | 2026-12-30（3105·swsresearch） | 2026-12-30（3107·swsresearch） | 2026-12-30（3098·swsresearch） | — | — |
| 801770.SI | 通信 | 2026-12-30（3107·swsresearch） | 2026-12-30（3105·swsresearch） | 2026-12-30（3107·swsresearch） | 2026-12-30（3098·swsresearch） | — | — |
| 801780.SI | 银行 | 2026-12-30（3107·swsresearch） | 2026-12-30（3105·swsresearch） | 2026-12-30（3107·swsresearch） | 2026-12-30（3098·swsresearch） | — | — |
| 801790.SI | 非银金融 | 2026-12-30（3107·swsresearch） | 2026-12-30（3105·swsresearch） | 2026-12-30（3107·swsresearch） | 2026-12-30（3098·swsresearch） | — | — |
| 801880.SI | 汽车 | 2026-12-30（3107·swsresearch） | 2026-12-30（3104·swsresearch） | 2026-12-30（3106·swsresearch） | 2026-12-30（3097·swsresearch） | — | — |
| 801890.SI | 机械设备 | 2026-12-30（3107·swsresearch） | 2026-12-30（3104·swsresearch） | 2026-12-30（3106·swsresearch） | 2026-12-30（3097·swsresearch） | — | — |
| 801950.SI | 煤炭 | 2026-12-30（2401·swsresearch） | 2026-12-30（1213·swsresearch） | 2026-12-30（1213·swsresearch） | 2026-12-30（1211·swsresearch） | — | — |
| 801960.SI | 石油石化 | 2026-12-30（1213·swsresearch） | 2026-12-30（1213·swsresearch） | 2026-12-30（1213·swsresearch） | 2026-12-30（1211·swsresearch） | — | — |
| 801970.SI | 环保 | 2026-12-30（1213·swsresearch） | 2026-12-30（1213·swsresearch） | 2026-12-30（1213·swsresearch） | 2026-12-30（1211·swsresearch） | — | — |
| 801980.SI | 美容护理 | 2026-12-30（1213·swsresearch） | 2026-12-30（1213·swsresearch） | 2026-12-30（1213·swsresearch） | 2026-12-30（1211·swsresearch） | — | — |

## 历史修订（上游改了旧日期的值；不拒收，只列出）

- 无

口径：EPS 唯一来源为李神奇数据网（计算口径未核实，元/每股，每 5 个交易日取 1 点）；与 PE 来源不同、不可互相换算。
