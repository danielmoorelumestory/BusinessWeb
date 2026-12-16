# 指数全景刷新报告

- 结果：**部分成功：验证通过并已发布，但有来源沿用旧缓存或未联网（见下表），不代表全部最新**（退出码 10）
- 模式：online；开始 2026-12-16T06:06:24Z（北京 2026-12-16T14:06:24+08:00），结束 2026-12-16T06:30:03Z
- 数据包 asOf：2026-12-16（上一版 2026-12-15）。**生成时间不等于数据时间**，各字段日期见下表
- 已发布：是；备份：data/refresh-backups/20261216T060624Z；失败现场：data/refresh-work/20261216T060624Z

## 各步骤

| 步骤 | 状态 | 说明 | 秒 |
|---|---|---|---|
| 行情/中证 fetch_data | 成功 | 腾讯和申万行情在线刷新；中证仅刷新生产已有中证 store 的指数；丢弃生产中不存在的新中证 store ['data/store/indicator_930050_CSI.csv', 'data/store/indicator_930606_CSI.csv', 'data/store/indicator_930651_CSI.csv', 'data/store/indicator_930653_CSI.csv', 'data/store/indicator_930697_CSI.csv', 'data/store/indicator_930713_CSI.csv', 'data/store/indicator_930743_CSI.csv', 'data/store/indicator_931066_CSI.csv', 'data/store/indicator_931079_CSI.csv', 'data/store/indicator_931151_CSI.csv', 'data/store/indicator_931152_CSI.csv', 'data/store/indicator_931160_CSI.csv', 'data/store/indicator_931643_CSI.csv', 'data/store/indicator_931719_CSI.csv', 'data/store/indicator_931775_CSI.csv', 'data/store/indicator_932000_CSI.csv', 'data/store/indicator_990001_CSI.csv', 'data/store/indicator_H30184_CSI.csv', 'data/store/indicator_H30199_CSI.csv', 'data/store/indicator_H30202_CSI.csv', 'data/store/indicator_H30269_CSI.csv', 'data/store/indicator_H30590_CSI.csv']（保持既有选源） | 203.3 |
| provider domestic | 部分成功 | 修订 4 个旧观测值；新字段 0；3 个请求错误（这些接口沿用上一份有效 raw） | 1031.0 |
| provider supplemental | 部分成功 | 修订 0 个旧观测值；新字段 0；20 个请求错误（这些接口沿用上一份有效 raw） | 67.9 |
| 原站 EPS | 失败→沿用旧缓存 | 抓取失败，保留旧 raw：Error: Page.evaluate: Error: index panel unavailable
    at https://lishenqi.vip/:25452:21
    at async eval (eval at evaluate (:291:30), <anonymous>:9:13)
    at async <anonymous>:317:30 | 3.8 |
| provider constituent_fin | 成功 | 修订 0 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw） | 36.0 |
| 最终数据包 enrich-only | 成功 | 四个 provider 缓存统一生成 | 6.8 |
| 数据包门禁 | 成功 | 结构/观测/末日/选源/EPS 一一对应通过；manager_audit 通过；修订 6 个旧值 | 70.0 |
| 发布 | 成功 | 原子替换 133 个文件；备份 data/refresh-backups/20261216T060624Z | 0.5 |

## 各指数字段真实最新日期（样本数·来源）

| 代码 | 名称 | 价格 | PE | PB | 股息率 | EPS | ROE |
|---|---|---|---|---|---|---|---|
| 000001.SH | 上证指数 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3690·domestic） | 2026-12-15（20·domestic） | 2026-12-15（44·domestic） | 2026-12-15（1067·original_eps） | — |
| 399001.SZ | 深证成指 | 2026-12-16（5332·tencent） | 2026-12-15（517·domestic） | 2026-12-15（517·domestic） | 2026-12-15（19·domestic） | 2026-12-15（1067·original_eps） | 2026-12-15（369·domestic） |
| 399006.SZ | 创业板指 | 2026-12-16（4018·cache+tencent） | 2026-12-15（517·domestic） | 2026-12-15（517·domestic） | 2026-12-15（19·domestic） | 2026-12-15（804·original_eps） | 2026-12-15（369·domestic） |
| 000688.SH | 科创50 | 2026-12-16（1686·cache+tencent） | 2026-12-15（1565·domestic） | 2026-12-15（360·domestic） | 2026-12-15（44·domestic） | 2026-12-15（311·original_eps） | 2026-12-15（360·domestic） |
| 000016.SH | 上证50 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3692·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | 2026-12-15（1067·original_eps） | 2026-12-15（370·domestic） |
| 000300.SH | 沪深300 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3692·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | 2026-12-15（1054·original_eps） | 2026-12-15（367·domestic） |
| 000905.SH | 中证500 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3692·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | 2026-12-15（969·original_eps） | 2026-12-15（369·domestic） |
| 000852.SH | 中证1000 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3512·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | 2026-12-15（592·original_eps） | 2026-12-15（369·domestic） |
| 000903.SH | 中证A100 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3692·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | 2026-12-15（1000·original_eps） | 2026-12-15（370·domestic） |
| 000906.SH | 中证800 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（44·domestic） | 2026-12-15（969·original_eps） | — |
| 000985.SH | 中证全指 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（44·domestic） | — | — |
| 399303.SZ | 国证2000 | 2026-12-16（3093·tencent） | 2026-12-15（17·domestic） | 2026-12-15（17·domestic） | — | — | — |
| 932000.CSI | 中证2000 | 2026-12-15（3150·csi） | 2026-12-15（851·csi） | — | 2026-12-15（44·domestic） | — | — |
| 000010.SH | 上证180 | 2026-12-16（5332·tencent） | 2026-12-15（3692·csi） | — | 2026-12-15（27·csi_indicator） | — | — |
| 000009.SH | 上证380 | 2026-12-16（3900·tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（27·csi_indicator） | — | — |
| 399004.SZ | 深证100R | 2026-12-16（5332·tencent） | — | — | — | — | — |
| 399005.SZ | 中小100 | 2026-12-16（4956·tencent） | — | — | — | — | — |
| 399106.SZ | 深证综指 | 2026-12-16（5332·tencent） | — | — | — | — | — |
| 399330.SZ | 深证100 | 2026-12-16（5076·tencent） | — | — | — | — | — |
| 399101.SZ | 中小综指 | 2026-12-16（5233·tencent） | — | — | — | — | — |
| 000510.SH | 中证A500 | 2026-12-16（5332·tencent） | 2026-12-15（552·domestic） | — | 2026-12-15（21·domestic） | — | — |
| 930050.CSI | 中证A50 | 2026-12-15（2905·csi） | 2026-12-15（717·csi） | — | 2026-12-15（21·domestic） | — | — |
| 000904.SH | 中证200 | 2026-12-16（5332·tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（21·domestic） | — | — |
| 000698.SH | 科创100 | 2026-12-16（1687·tencent） | 2026-12-15（835·domestic） | — | 2026-12-15（21·domestic） | — | — |
| 000680.SH | 科创综指 | 2026-12-16（1687·tencent） | 2026-12-15（501·domestic） | — | 2026-12-15（21·domestic） | — | — |
| 931643.CSI | 科创创业50 | 2026-12-15（1686·csi） | 2026-12-15（1357·csi） | — | 2026-12-15（21·domestic） | — | — |
| 399673.SZ | 创业板50 | 2026-12-16（3040·tencent） | 2026-12-15（3·domestic） | 2026-12-15（3·domestic） | — | — | — |
| 399850.SZ | 深证50 | 2026-12-16（769·tencent） | 2026-12-15（3·domestic） | 2026-12-15（3·domestic） | — | — | — |
| 000922.CSI | 中证红利 | 2026-12-16（5332·tencent） | 2026-12-15（3692·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | 2026-12-15（903·original_eps） | 2026-12-15（370·domestic） |
| 000932.SH | 中证消费 | 2026-12-16（4241·tencent） | 2026-12-15（3692·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | — | 2026-12-15（369·domestic） |
| 399967.SZ | 中证军工 | 2026-12-16（2757·tencent） | 2026-12-15（3090·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | 2026-12-15（631·original_eps） | 2026-12-15（369·domestic） |
| 399975.SZ | 证券公司 | 2026-12-16（2757·tencent） | 2026-12-15（2816·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | 2026-12-15（653·original_eps） | 2026-12-15（369·domestic） |
| 399986.SZ | 中证银行 | 2026-12-16（2757·tencent） | 2026-12-15（2816·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | 2026-12-15（653·original_eps） | 2026-12-15（370·domestic） |
| 399971.SZ | 中证传媒 | 2026-12-16（2757·tencent） | 2026-12-15（2944·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | — | 2026-12-15（370·domestic） |
| 000827.SH | 中证环保 | 2026-12-16（3631·tencent） | 2026-12-15（3692·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | 2026-12-15（691·original_eps） | 2026-12-15（369·domestic） |
| 000986.SH | 全指能源 | 2026-12-16（4117·cache+tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（44·domestic） | — | — |
| 000987.SH | 全指材料 | 2026-12-16（4117·cache+tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（44·domestic） | — | — |
| 000988.SH | 全指工业 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（44·domestic） | — | — |
| 000989.SH | 全指可选 | 2026-12-16（4117·cache+tencent） | 2026-12-15（3692·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | — | 2026-12-15（370·domestic） |
| 000990.SH | 全指消费 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（44·domestic） | — | — |
| 000991.SH | 全指医药 | 2026-12-16（4117·cache+tencent） | 2026-12-15（3692·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | — | 2026-12-15（369·domestic） |
| 000992.SH | 全指金融 | 2026-12-16（4117·cache+tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（44·domestic） | — | — |
| 000993.SH | 全指信息 | 2026-12-16（4117·cache+tencent） | 2026-12-15（3692·domestic） | 2026-12-15（517·domestic） | 2026-12-15（44·domestic） | — | 2026-12-15（389·domestic） |
| 000994.SH | 全指通信 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（44·domestic） | — | — |
| 000995.SH | 全指公用 | 2026-12-16（5332·cache+tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（44·domestic） | — | — |
| H30184.CSI | 全指半导体 | 2026-12-15（5329·csi） | 2026-12-15（3275·domestic） | — | 2026-12-15（42·domestic） | — | — |
| H30202.CSI | 全指软件 | 2026-12-15（5329·csi） | 2026-12-15（3275·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 931160.CSI | 全指通信设备 | 2026-12-15（1898·csi） | 2026-12-15（1898·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 931775.CSI | 全指房地产 | 2026-12-15（5331·csi） | 2026-12-15（1285·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 930697.CSI | 全指家电 | 2026-12-15（5331·csi） | 2026-12-15（2793·domestic） | — | 2026-12-15（42·domestic） | — | — |
| H30199.CSI | 全指电力 | 2026-12-15（5329·csi） | 2026-12-15（3275·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 990001.CSI | 半导体芯片 | 2026-12-15（1651·csi） | 2026-12-15（1652·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 930651.CSI | 中证计算机 | 2026-12-15（5331·csi） | 2026-12-15（2814·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 930713.CSI | 人工智能 | 2026-12-15（3513·csi） | 2026-12-15（2774·domestic） | — | 2026-12-15（42·domestic） | — | — |
| H30590.CSI | 机器人 | 2026-12-15（3874·csi） | 2026-12-15（2892·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 931079.CSI | 5G通信 | 2026-12-15（2661·csi） | 2026-12-15（1859·domestic） | 2026-12-15（395·domestic） | 2026-12-15（42·domestic） | — | 2026-12-15（395·domestic） |
| 931151.CSI | 光伏产业 | 2026-12-15（3388·csi） | 2026-12-15（1862·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 399976.SZ | 新能源车 | 2026-12-16（2762·tencent） | 2026-12-15（2816·csi） | — | 2026-12-15（42·domestic） | — | — |
| 931719.CSI | 电池 | 2026-12-15（2905·csi） | 2026-12-15（1371·domestic） | — | 2026-12-15（42·domestic） | — | 2026-09-30（24·constituent_fin） |
| 399989.SZ | 中证医疗 | 2026-12-16（2762·tencent） | 2026-12-15（2816·csi） | 2026-12-15（517·domestic） | 2026-12-15（42·domestic） | — | 2026-12-15（517·domestic） |
| 931152.CSI | 创新药 | 2026-12-15（2905·csi） | 2026-12-15（1862·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 930743.CSI | 生物科技 | 2026-12-15（3630·csi） | 2026-12-15（2757·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 399997.SZ | 中证白酒 | 2026-12-16（2796·tencent） | 2026-12-15（2795·csi） | 2026-12-15（517·domestic） | 2026-12-15（42·domestic） | — | 2026-12-15（370·domestic） |
| 930653.CSI | 中证食品饮料 | 2026-12-15（5331·csi） | 2026-12-15（2814·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 399998.SZ | 中证煤炭 | 2026-12-16（2796·tencent） | 2026-12-15（2795·domestic） | 2026-12-15（517·domestic） | 2026-12-15（42·domestic） | — | 2026-12-15（370·domestic） |
| 000819.SH | 中证有色金属 | 2026-12-16（5332·tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 930606.CSI | 中证钢铁 | 2026-12-15（4360·csi） | 2026-12-15（2861·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 000949.SH | 中证农业 | 2026-12-16（5332·tencent） | 2026-12-15（3692·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 399973.SZ | 中证国防 | 2026-12-16（2757·tencent） | 2026-12-15（2944·domestic） | — | 2026-12-15（42·domestic） | — | — |
| 931066.CSI | 军工龙头 | 2026-12-15（3388·csi） | 2026-12-15（2162·domestic） | — | 2026-12-15（42·domestic） | — | — |
| H30269.CSI | 红利低波 | 2026-12-15（5089·csi） | 2026-12-15（3168·domestic） | 2026-12-15（517·domestic） | 2026-12-15（42·domestic） | — | 2026-12-15（370·domestic） |
| 399809.SZ | 保险主题 | 2026-12-16（2767·tencent） | 2026-12-15（2779·domestic） | — | 2026-12-15（42·domestic） | — | — |
| HSI.HK | 恒生指数 | 2026-12-16（5412·cache+tencent） | 2026-12-15（52·supplemental） | 2026-12-15（517·domestic） | 2026-12-15（52·supplemental） | — | 2026-12-15（369·domestic） |
| HSTECH.HK | 恒生科技 | 2026-12-16（1575·cache+tencent） | 2026-12-15（331·domestic） | 2026-12-15（331·domestic） | 2026-12-15（19·domestic） | — | 2026-12-15（331·domestic） |
| HSCEI.HK | 恒生国企 | 2026-12-16（5410·cache+tencent） | 2026-12-15（52·supplemental） | 2026-12-15（517·domestic） | 2026-12-15（52·supplemental） | — | 2026-12-15（370·domestic） |
| HSHYLV.HK | 恒生港股通红利低波 | 2026-12-15（1231·hsi） | 2026-12-15（32·supplemental） | — | 2026-12-15（32·supplemental） | — | — |
| HSSCNE.HK | 恒生港股通新经济 | 2026-12-15（1231·hsi） | 2026-12-15（417·domestic） | 2026-12-15（417·domestic） | 2026-12-15（2·domestic） | — | 2026-12-15（417·domestic） |
| HSMCHYI.HK | 恒生港股通内地红利 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSSCHKY.HK | 恒生港股通红利 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSHCI.HK | 恒生医疗保健 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSIDI.HK | 恒生创新药 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSBIO.HK | 恒生生物科技 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSSCSOY.HK | 恒生港股通央企红利 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSCSOE.HK | 恒生中国央企 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSSSHID.HK | 恒生沪深港创新药50 | 2026-12-15（1267·hsi） | — | — | — | — | — |
| HSSCID.HK | 恒生港股通创新药 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSCGSI.HK | 恒生消费 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSIII.HK | 恒生互联网科技 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSSCITI.HK | 恒生港股通科技 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSSCT.HK | 恒生港股通中国科技 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| HSISC.HK | 恒指港股通 | 2026-12-15（1231·hsi） | — | — | — | — | — |
| SPX.US | 标普500 | 2026-12-15（5526·cache+tencent） | 2026-12-11（5·supplemental） | 2026-12-15（517·domestic） | 2026-12-11（5·supplemental） | — | 2026-12-15（420·domestic） |
| NDX.US | 纳斯达克100 | 2026-12-15（5513·tencent） | 2026-12-11（5·supplemental） | 2026-12-15（515·domestic） | 2026-12-11（5·supplemental） | — | 2026-12-15（515·domestic） |
| DJI.US | 道琼斯工业 | 2026-12-15（5527·cache+tencent） | 2026-12-15（18·supplemental） | — | 2026-12-15（18·supplemental） | — | — |
| 801010.SI | 农林牧渔 | 2026-12-15（5309·swsresearch） | 2026-12-15（5301·swsresearch） | 2026-12-15（5303·swsresearch） | 2026-12-15（5290·swsresearch） | — | — |
| 801030.SI | 基础化工 | 2026-12-15（5309·swsresearch） | 2026-12-15（5301·swsresearch） | 2026-12-15（5303·swsresearch） | 2026-12-15（5290·swsresearch） | — | — |
| 801040.SI | 钢铁 | 2026-12-15（5309·swsresearch） | 2026-12-15（5300·swsresearch） | 2026-12-15（5302·swsresearch） | 2026-12-15（5288·swsresearch） | — | — |
| 801050.SI | 申万有色金属 | 2026-12-15（5309·swsresearch） | 2026-12-15（5301·swsresearch） | 2026-12-15（5303·swsresearch） | 2026-12-15（5290·swsresearch） | — | — |
| 801080.SI | 电子 | 2026-12-15（5309·swsresearch） | 2026-12-15（5300·swsresearch） | 2026-12-15（5302·swsresearch） | 2026-12-15（5289·swsresearch） | — | — |
| 801110.SI | 家用电器 | 2026-12-15（5309·swsresearch） | 2026-12-15（5301·swsresearch） | 2026-12-15（5303·swsresearch） | 2026-12-15（5290·swsresearch） | — | — |
| 801120.SI | 申万食品饮料 | 2026-12-15（5309·swsresearch） | 2026-12-15（5301·swsresearch） | 2026-12-15（5303·swsresearch） | 2026-12-15（5290·swsresearch） | — | — |
| 801130.SI | 纺织服饰 | 2026-12-15（5309·swsresearch） | 2026-12-15（5301·swsresearch） | 2026-12-15（5303·swsresearch） | 2026-12-15（5290·swsresearch） | — | — |
| 801140.SI | 轻工制造 | 2026-12-15（5309·swsresearch） | 2026-12-15（5300·swsresearch） | 2026-12-15（5302·swsresearch） | 2026-12-15（5289·swsresearch） | — | — |
| 801150.SI | 医药生物 | 2026-12-15（5309·swsresearch） | 2026-12-15（5300·swsresearch） | 2026-12-15（5302·swsresearch） | 2026-12-15（5289·swsresearch） | — | — |
| 801160.SI | 公用事业 | 2026-12-15（5309·swsresearch） | 2026-12-15（5301·swsresearch） | 2026-12-15（5303·swsresearch） | 2026-12-15（5290·swsresearch） | — | — |
| 801170.SI | 交通运输 | 2026-12-15（5309·swsresearch） | 2026-12-15（5300·swsresearch） | 2026-12-15（5302·swsresearch） | 2026-12-15（5289·swsresearch） | — | — |
| 801180.SI | 房地产 | 2026-12-15（5309·swsresearch） | 2026-12-15（5301·swsresearch） | 2026-12-15（5303·swsresearch） | 2026-12-15（5290·swsresearch） | — | — |
| 801200.SI | 商贸零售 | 2026-12-15（5309·swsresearch） | 2026-12-15（5301·swsresearch） | 2026-12-15（5303·swsresearch） | 2026-12-15（5290·swsresearch） | — | — |
| 801210.SI | 社会服务 | 2026-12-15（5309·swsresearch） | 2026-12-15（5301·swsresearch） | 2026-12-15（5303·swsresearch） | 2026-12-15（5290·swsresearch） | — | — |
| 801230.SI | 综合 | 2026-12-15（5309·swsresearch） | 2026-12-15（5301·swsresearch） | 2026-12-15（5303·swsresearch） | 2026-12-15（5290·swsresearch） | — | — |
| 801710.SI | 建筑材料 | 2026-12-15（3096·swsresearch） | 2026-12-15（3093·swsresearch） | 2026-12-15（3095·swsresearch） | 2026-12-15（3086·swsresearch） | — | — |
| 801720.SI | 建筑装饰 | 2026-12-15（3096·swsresearch） | 2026-12-15（3093·swsresearch） | 2026-12-15（3095·swsresearch） | 2026-12-15（3086·swsresearch） | — | — |
| 801730.SI | 电力设备 | 2026-12-15（3096·swsresearch） | 2026-12-15（3094·swsresearch） | 2026-12-15（3096·swsresearch） | 2026-12-15（3087·swsresearch） | — | — |
| 801740.SI | 国防军工 | 2026-12-15（3096·swsresearch） | 2026-12-15（3094·swsresearch） | 2026-12-15（3096·swsresearch） | 2026-12-15（3087·swsresearch） | — | — |
| 801750.SI | 计算机 | 2026-12-15（3096·swsresearch） | 2026-12-15（3094·swsresearch） | 2026-12-15（3096·swsresearch） | 2026-12-15（3087·swsresearch） | — | — |
| 801760.SI | 传媒 | 2026-12-15（3096·swsresearch） | 2026-12-15（3094·swsresearch） | 2026-12-15（3096·swsresearch） | 2026-12-15（3087·swsresearch） | — | — |
| 801770.SI | 通信 | 2026-12-15（3096·swsresearch） | 2026-12-15（3094·swsresearch） | 2026-12-15（3096·swsresearch） | 2026-12-15（3087·swsresearch） | — | — |
| 801780.SI | 银行 | 2026-12-15（3096·swsresearch） | 2026-12-15（3094·swsresearch） | 2026-12-15（3096·swsresearch） | 2026-12-15（3087·swsresearch） | — | — |
| 801790.SI | 非银金融 | 2026-12-15（3096·swsresearch） | 2026-12-15（3094·swsresearch） | 2026-12-15（3096·swsresearch） | 2026-12-15（3087·swsresearch） | — | — |
| 801880.SI | 汽车 | 2026-12-15（3096·swsresearch） | 2026-12-15（3093·swsresearch） | 2026-12-15（3095·swsresearch） | 2026-12-15（3086·swsresearch） | — | — |
| 801890.SI | 机械设备 | 2026-12-15（3096·swsresearch） | 2026-12-15（3093·swsresearch） | 2026-12-15（3095·swsresearch） | 2026-12-15（3086·swsresearch） | — | — |
| 801950.SI | 煤炭 | 2026-12-15（2390·swsresearch） | 2026-12-15（1202·swsresearch） | 2026-12-15（1202·swsresearch） | 2026-12-15（1200·swsresearch） | — | — |
| 801960.SI | 石油石化 | 2026-12-15（1202·swsresearch） | 2026-12-15（1202·swsresearch） | 2026-12-15（1202·swsresearch） | 2026-12-15（1200·swsresearch） | — | — |
| 801970.SI | 环保 | 2026-12-15（1202·swsresearch） | 2026-12-15（1202·swsresearch） | 2026-12-15（1202·swsresearch） | 2026-12-15（1200·swsresearch） | — | — |
| 801980.SI | 美容护理 | 2026-12-15（1202·swsresearch） | 2026-12-15（1202·swsresearch） | 2026-12-15（1202·swsresearch） | 2026-12-15（1200·swsresearch） | — | — |

## 历史修订（上游改了旧日期的值；不拒收，只列出）

- 399001.SZ.turn: 1 处，如 [('2026-12-14', 1.5314, 1.5312)]
- 399006.SZ.turn: 1 处，如 [('2026-12-14', 2.106, 2.1057)]
- HSTECH.HK.pe: 1 处，如 [('2026-12-15', 17.171, 17.1711)]
- SPX.US.pb: 1 处，如 [('2026-12-14', 4.9162, 4.8629)]
- SPX.US.roe: 1 处，如 [('2026-12-14', 22.62, 22.64)]
- NDX.US.pb: 1 处，如 [('2026-12-14', 7.6001, 7.5022)]

## 最早端裁剪（上游滚动窗口，新样本≥原 90%）

- HSI.HK.pb 最早端裁掉 2 个（2016-12-14~2016-12-19）
- HSCEI.HK.pb 最早端裁掉 2 个（2016-12-14~2016-12-19）
- SPX.US.pb 最早端裁掉 2 个（2016-12-14~2016-12-19）
- NDX.US.pb 最早端裁掉 2 个（2016-12-14~2016-12-19）
- NDX.US.roe 最早端裁掉 2 个（2016-12-14~2016-12-19）

口径：EPS 唯一来源为李神奇数据网（计算口径未核实，元/每股，每 5 个交易日取 1 点）；与 PE 来源不同、不可互相换算。
