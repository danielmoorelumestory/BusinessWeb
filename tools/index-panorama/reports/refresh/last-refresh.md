# 指数全景刷新报告

- 结果：**部分成功：验证通过并已发布，但有来源沿用旧缓存或未联网（见下表），不代表全部最新**（退出码 10）
- 模式：online；开始 2026-12-24T19:09:31Z（北京 2026-12-25T03:09:31+08:00），结束 2026-12-24T19:21:31Z
- 数据包 asOf：2026-12-24（上一版 2026-12-24）。**生成时间不等于数据时间**，各字段日期见下表
- 已发布：是；备份：data/refresh-backups/20261224T190931Z；失败现场：data/refresh-work/20261224T190931Z

## 各步骤

| 步骤 | 状态 | 说明 | 秒 |
|---|---|---|---|
| 行情/中证 fetch_data | 成功 | 腾讯和申万行情在线刷新；中证仅刷新生产已有中证 store 的指数；丢弃生产中不存在的新中证 store ['data/store/indicator_930050_CSI.csv', 'data/store/indicator_930606_CSI.csv', 'data/store/indicator_930651_CSI.csv', 'data/store/indicator_930653_CSI.csv', 'data/store/indicator_930697_CSI.csv', 'data/store/indicator_930713_CSI.csv', 'data/store/indicator_930743_CSI.csv', 'data/store/indicator_931066_CSI.csv', 'data/store/indicator_931079_CSI.csv', 'data/store/indicator_931151_CSI.csv', 'data/store/indicator_931152_CSI.csv', 'data/store/indicator_931160_CSI.csv', 'data/store/indicator_931643_CSI.csv', 'data/store/indicator_931719_CSI.csv', 'data/store/indicator_931775_CSI.csv', 'data/store/indicator_932000_CSI.csv', 'data/store/indicator_990001_CSI.csv', 'data/store/indicator_H30184_CSI.csv', 'data/store/indicator_H30199_CSI.csv', 'data/store/indicator_H30202_CSI.csv', 'data/store/indicator_H30269_CSI.csv', 'data/store/indicator_H30590_CSI.csv']（保持既有选源） | 199.0 |
| provider domestic | 成功 | 修订 1 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw） | 319.6 |
| provider supplemental | 部分成功 | 修订 0 个旧观测值；新字段 0；20 个请求错误（这些接口沿用上一份有效 raw） | 65.7 |
| 原站 EPS | 失败→沿用旧缓存 | 抓取失败，保留旧 raw：Error: Page.evaluate: Error: index panel unavailable
    at https://lishenqi.vip/:26060:21
    at async eval (eval at evaluate (:291:30), <anonymous>:9:13)
    at async <anonymous>:317:30 | 4.9 |
| provider constituent_fin | 成功 | 修订 0 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw） | 55.5 |
| 最终数据包 enrich-only | 成功 | 四个 provider 缓存统一生成 | 6.8 |
| 数据包门禁 | 成功 | 结构/观测/末日/选源/EPS 一一对应通过；manager_audit 通过；修订 1 个旧值 | 67.4 |
| 发布 | 成功 | 原子替换 87 个文件；备份 data/refresh-backups/20261224T190931Z | 0.5 |

## 各指数字段真实最新日期（样本数·来源）

| 代码 | 名称 | 价格 | PE | PB | 股息率 | EPS | ROE |
|---|---|---|---|---|---|---|---|
| 000001.SH | 上证指数 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3697·domestic） | 2026-12-24（27·domestic） | 2026-12-24（51·domestic） | 2026-12-15（1067·original_eps） | — |
| 399001.SZ | 深证成指 | 2026-12-24（5338·tencent） | 2026-12-24（516·domestic） | 2026-12-24（516·domestic） | 2026-12-24（26·domestic） | 2026-12-15（1067·original_eps） | 2026-12-24（370·domestic） |
| 399006.SZ | 创业板指 | 2026-12-24（4024·cache+tencent） | 2026-12-24（516·domestic） | 2026-12-24（516·domestic） | 2026-12-24（26·domestic） | 2026-12-15（804·original_eps） | 2026-12-24（370·domestic） |
| 000688.SH | 科创50 | 2026-12-24（1692·cache+tencent） | 2026-12-24（1572·domestic） | 2026-12-24（361·domestic） | 2026-12-24（51·domestic） | 2026-12-15（311·original_eps） | 2026-12-24（361·domestic） |
| 000016.SH | 上证50 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3699·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | 2026-12-15（1067·original_eps） | 2026-12-24（371·domestic） |
| 000300.SH | 沪深300 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3699·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | 2026-12-15（1054·original_eps） | 2026-12-24（368·domestic） |
| 000905.SH | 中证500 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3699·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | 2026-12-15（969·original_eps） | 2026-12-24（370·domestic） |
| 000852.SH | 中证1000 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3519·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | 2026-12-15（592·original_eps） | 2026-12-24（370·domestic） |
| 000903.SH | 中证A100 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3699·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | 2026-12-15（1000·original_eps） | 2026-12-24（371·domestic） |
| 000906.SH | 中证800 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（51·domestic） | 2026-12-15（969·original_eps） | — |
| 000985.SH | 中证全指 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（51·domestic） | — | — |
| 399303.SZ | 国证2000 | 2026-12-24（3099·tencent） | 2026-12-23（23·domestic） | 2026-12-23（23·domestic） | — | — | — |
| 932000.CSI | 中证2000 | 2026-12-24（3157·csi） | 2026-12-24（858·csi） | — | 2026-12-24（51·domestic） | — | — |
| 000010.SH | 上证180 | 2026-12-24（5338·tencent） | 2026-12-24（3699·csi） | — | 2026-12-24（34·csi_indicator） | — | — |
| 000009.SH | 上证380 | 2026-12-24（3906·tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（34·csi_indicator） | — | — |
| 399004.SZ | 深证100R | 2026-12-24（5338·tencent） | — | — | — | — | — |
| 399005.SZ | 中小100 | 2026-12-24（4962·tencent） | — | — | — | — | — |
| 399106.SZ | 深证综指 | 2026-12-24（5338·tencent） | — | — | — | — | — |
| 399330.SZ | 深证100 | 2026-12-24（5082·tencent） | — | — | — | — | — |
| 399101.SZ | 中小综指 | 2026-12-24（5239·tencent） | — | — | — | — | — |
| 000510.SH | 中证A500 | 2026-12-24（5338·tencent） | 2026-12-24（559·domestic） | — | 2026-12-24（28·domestic） | — | — |
| 930050.CSI | 中证A50 | 2026-12-24（2912·csi） | 2026-12-24（724·csi） | — | 2026-12-24（28·domestic） | — | — |
| 000904.SH | 中证200 | 2026-12-24（5338·tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（28·domestic） | — | — |
| 000698.SH | 科创100 | 2026-12-24（1693·tencent） | 2026-12-24（842·domestic） | — | 2026-12-24（28·domestic） | — | — |
| 000680.SH | 科创综指 | 2026-12-24（1693·tencent） | 2026-12-24（508·domestic） | — | 2026-12-24（28·domestic） | — | — |
| 931643.CSI | 科创创业50 | 2026-12-24（1693·csi） | 2026-12-24（1364·csi） | — | 2026-12-24（28·domestic） | — | — |
| 399673.SZ | 创业板50 | 2026-12-24（3046·tencent） | 2026-12-23（9·domestic） | 2026-12-23（9·domestic） | — | — | — |
| 399850.SZ | 深证50 | 2026-12-24（775·tencent） | 2026-12-23（9·domestic） | 2026-12-23（9·domestic） | — | — | — |
| 000922.CSI | 中证红利 | 2026-12-24（5338·tencent） | 2026-12-24（3699·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | 2026-12-15（903·original_eps） | 2026-12-24（371·domestic） |
| 000932.SH | 中证消费 | 2026-12-24（4247·tencent） | 2026-12-24（3699·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | — | 2026-12-24（370·domestic） |
| 399967.SZ | 中证军工 | 2026-12-24（2763·tencent） | 2026-12-24（3097·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | 2026-12-15（631·original_eps） | 2026-12-24（370·domestic） |
| 399975.SZ | 证券公司 | 2026-12-24（2763·tencent） | 2026-12-24（2823·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | 2026-12-15（653·original_eps） | 2026-12-24（370·domestic） |
| 399986.SZ | 中证银行 | 2026-12-24（2763·tencent） | 2026-12-24（2823·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | 2026-12-15（653·original_eps） | 2026-12-24（371·domestic） |
| 399971.SZ | 中证传媒 | 2026-12-24（2763·tencent） | 2026-12-24（2951·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | — | 2026-12-24（371·domestic） |
| 000827.SH | 中证环保 | 2026-12-24（3637·tencent） | 2026-12-24（3699·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | 2026-12-15（691·original_eps） | 2026-12-24（370·domestic） |
| 000986.SH | 全指能源 | 2026-12-24（4123·cache+tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（51·domestic） | — | — |
| 000987.SH | 全指材料 | 2026-12-24（4123·cache+tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（51·domestic） | — | — |
| 000988.SH | 全指工业 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（51·domestic） | — | — |
| 000989.SH | 全指可选 | 2026-12-24（4123·cache+tencent） | 2026-12-24（3699·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | — | 2026-12-24（371·domestic） |
| 000990.SH | 全指消费 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（51·domestic） | — | — |
| 000991.SH | 全指医药 | 2026-12-24（4123·cache+tencent） | 2026-12-24（3699·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | — | 2026-12-24（370·domestic） |
| 000992.SH | 全指金融 | 2026-12-24（4123·cache+tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（51·domestic） | — | — |
| 000993.SH | 全指信息 | 2026-12-24（4123·cache+tencent） | 2026-12-24（3699·domestic） | 2026-12-24（516·domestic） | 2026-12-24（51·domestic） | — | 2026-12-24（390·domestic） |
| 000994.SH | 全指通信 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（51·domestic） | — | — |
| 000995.SH | 全指公用 | 2026-12-24（5338·cache+tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（51·domestic） | — | — |
| H30184.CSI | 全指半导体 | 2026-12-24（5336·csi） | 2026-12-24（3282·domestic） | — | 2026-12-24（49·domestic） | — | — |
| H30202.CSI | 全指软件 | 2026-12-24（5336·csi） | 2026-12-24（3282·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 931160.CSI | 全指通信设备 | 2026-12-24（1905·csi） | 2026-12-24（1905·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 931775.CSI | 全指房地产 | 2026-12-24（5338·csi） | 2026-12-24（1292·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 930697.CSI | 全指家电 | 2026-12-24（5338·csi） | 2026-12-24（2800·domestic） | — | 2026-12-24（49·domestic） | — | — |
| H30199.CSI | 全指电力 | 2026-12-24（5336·csi） | 2026-12-24（3282·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 990001.CSI | 半导体芯片 | 2026-12-24（1658·csi） | 2026-12-24（1659·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 930651.CSI | 中证计算机 | 2026-12-24（5338·csi） | 2026-12-24（2821·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 930713.CSI | 人工智能 | 2026-12-24（3520·csi） | 2026-12-24（2781·domestic） | — | 2026-12-24（49·domestic） | — | — |
| H30590.CSI | 机器人 | 2026-12-24（3881·csi） | 2026-12-24（2899·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 931079.CSI | 5G通信 | 2026-12-24（2668·csi） | 2026-12-24（1866·domestic） | 2026-12-24（396·domestic） | 2026-12-24（49·domestic） | — | 2026-12-24（396·domestic） |
| 931151.CSI | 光伏产业 | 2026-12-24（3395·csi） | 2026-12-24（1869·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 399976.SZ | 新能源车 | 2026-12-24（2768·tencent） | 2026-12-24（2823·csi） | — | 2026-12-24（49·domestic） | — | — |
| 931719.CSI | 电池 | 2026-12-24（2912·csi） | 2026-12-24（1378·domestic） | — | 2026-12-24（49·domestic） | — | 2026-09-30（24·constituent_fin） |
| 399989.SZ | 中证医疗 | 2026-12-24（2768·tencent） | 2026-12-24（2823·csi） | 2026-12-24（516·domestic） | 2026-12-24（49·domestic） | — | 2026-12-24（516·domestic） |
| 931152.CSI | 创新药 | 2026-12-24（2912·csi） | 2026-12-24（1869·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 930743.CSI | 生物科技 | 2026-12-24（3637·csi） | 2026-12-24（2764·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 399997.SZ | 中证白酒 | 2026-12-24（2802·tencent） | 2026-12-24（2802·csi） | 2026-12-24（516·domestic） | 2026-12-24（49·domestic） | — | 2026-12-24（371·domestic） |
| 930653.CSI | 中证食品饮料 | 2026-12-24（5338·csi） | 2026-12-24（2821·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 399998.SZ | 中证煤炭 | 2026-12-24（2802·tencent） | 2026-12-24（2802·domestic） | 2026-12-24（516·domestic） | 2026-12-24（49·domestic） | — | 2026-12-24（371·domestic） |
| 000819.SH | 中证有色金属 | 2026-12-24（5338·tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 930606.CSI | 中证钢铁 | 2026-12-24（4367·csi） | 2026-12-24（2868·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 000949.SH | 中证农业 | 2026-12-24（5338·tencent） | 2026-12-24（3699·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 399973.SZ | 中证国防 | 2026-12-24（2763·tencent） | 2026-12-24（2951·domestic） | — | 2026-12-24（49·domestic） | — | — |
| 931066.CSI | 军工龙头 | 2026-12-24（3395·csi） | 2026-12-24（2169·domestic） | — | 2026-12-24（49·domestic） | — | — |
| H30269.CSI | 红利低波 | 2026-12-24（5096·csi） | 2026-12-24（3175·domestic） | 2026-12-24（516·domestic） | 2026-12-24（49·domestic） | — | 2026-12-24（371·domestic） |
| 399809.SZ | 保险主题 | 2026-12-24（2773·tencent） | 2026-12-24（2786·domestic） | — | 2026-12-24（49·domestic） | — | — |
| HSI.HK | 恒生指数 | 2026-12-24（5418·cache+tencent） | 2026-12-24（59·supplemental） | 2026-12-23（517·domestic） | 2026-12-24（59·supplemental） | — | 2026-12-23（370·domestic） |
| HSTECH.HK | 恒生科技 | 2026-12-24（1581·cache+tencent） | 2026-12-24（332·domestic） | 2026-12-24（332·domestic） | 2026-12-24（26·domestic） | — | 2026-12-24（332·domestic） |
| HSCEI.HK | 恒生国企 | 2026-12-24（5416·cache+tencent） | 2026-12-24（59·supplemental） | 2026-12-23（517·domestic） | 2026-12-24（59·supplemental） | — | 2026-12-23（371·domestic） |
| HSHYLV.HK | 恒生港股通红利低波 | 2026-12-24（1238·hsi） | 2026-12-24（39·supplemental） | — | 2026-12-24（39·supplemental） | — | — |
| HSSCNE.HK | 恒生港股通新经济 | 2026-12-24（1238·hsi） | 2026-12-23（418·domestic） | 2026-12-23（418·domestic） | 2026-12-23（8·domestic） | — | 2026-12-23（418·domestic） |
| HSMCHYI.HK | 恒生港股通内地红利 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSSCHKY.HK | 恒生港股通红利 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSHCI.HK | 恒生医疗保健 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSIDI.HK | 恒生创新药 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSBIO.HK | 恒生生物科技 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSSCSOY.HK | 恒生港股通央企红利 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSCSOE.HK | 恒生中国央企 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSSSHID.HK | 恒生沪深港创新药50 | 2026-12-24（1274·hsi） | — | — | — | — | — |
| HSSCID.HK | 恒生港股通创新药 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSCGSI.HK | 恒生消费 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSIII.HK | 恒生互联网科技 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSSCITI.HK | 恒生港股通科技 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSSCT.HK | 恒生港股通中国科技 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| HSISC.HK | 恒指港股通 | 2026-12-24（1238·hsi） | — | — | — | — | — |
| SPX.US | 标普500 | 2026-12-24（5533·cache+tencent） | 2026-12-18（6·supplemental） | 2026-12-23（517·domestic） | 2026-12-18（6·supplemental） | — | 2026-12-23（421·domestic） |
| NDX.US | 纳斯达克100 | 2026-12-24（5520·tencent） | 2026-12-18（6·supplemental） | 2026-12-23（515·domestic） | 2026-12-18（6·supplemental） | — | 2026-12-23（515·domestic） |
| DJI.US | 道琼斯工业 | 2026-12-24（5534·cache+tencent） | 2026-12-23（24·supplemental） | — | 2026-12-23（24·supplemental） | — | — |
| 801010.SI | 农林牧渔 | 2026-12-24（5316·swsresearch） | 2026-12-24（5308·swsresearch） | 2026-12-24（5310·swsresearch） | 2026-12-24（5297·swsresearch） | — | — |
| 801030.SI | 基础化工 | 2026-12-24（5316·swsresearch） | 2026-12-24（5308·swsresearch） | 2026-12-24（5310·swsresearch） | 2026-12-24（5297·swsresearch） | — | — |
| 801040.SI | 钢铁 | 2026-12-24（5316·swsresearch） | 2026-12-24（5307·swsresearch） | 2026-12-24（5309·swsresearch） | 2026-12-24（5295·swsresearch） | — | — |
| 801050.SI | 申万有色金属 | 2026-12-24（5316·swsresearch） | 2026-12-24（5308·swsresearch） | 2026-12-24（5310·swsresearch） | 2026-12-24（5297·swsresearch） | — | — |
| 801080.SI | 电子 | 2026-12-24（5316·swsresearch） | 2026-12-24（5307·swsresearch） | 2026-12-24（5309·swsresearch） | 2026-12-24（5296·swsresearch） | — | — |
| 801110.SI | 家用电器 | 2026-12-24（5316·swsresearch） | 2026-12-24（5308·swsresearch） | 2026-12-24（5310·swsresearch） | 2026-12-24（5297·swsresearch） | — | — |
| 801120.SI | 申万食品饮料 | 2026-12-24（5316·swsresearch） | 2026-12-24（5308·swsresearch） | 2026-12-24（5310·swsresearch） | 2026-12-24（5297·swsresearch） | — | — |
| 801130.SI | 纺织服饰 | 2026-12-24（5316·swsresearch） | 2026-12-24（5308·swsresearch） | 2026-12-24（5310·swsresearch） | 2026-12-24（5297·swsresearch） | — | — |
| 801140.SI | 轻工制造 | 2026-12-24（5316·swsresearch） | 2026-12-24（5307·swsresearch） | 2026-12-24（5309·swsresearch） | 2026-12-24（5296·swsresearch） | — | — |
| 801150.SI | 医药生物 | 2026-12-24（5316·swsresearch） | 2026-12-24（5307·swsresearch） | 2026-12-24（5309·swsresearch） | 2026-12-24（5296·swsresearch） | — | — |
| 801160.SI | 公用事业 | 2026-12-24（5316·swsresearch） | 2026-12-24（5308·swsresearch） | 2026-12-24（5310·swsresearch） | 2026-12-24（5297·swsresearch） | — | — |
| 801170.SI | 交通运输 | 2026-12-24（5316·swsresearch） | 2026-12-24（5307·swsresearch） | 2026-12-24（5309·swsresearch） | 2026-12-24（5296·swsresearch） | — | — |
| 801180.SI | 房地产 | 2026-12-24（5316·swsresearch） | 2026-12-24（5308·swsresearch） | 2026-12-24（5310·swsresearch） | 2026-12-24（5297·swsresearch） | — | — |
| 801200.SI | 商贸零售 | 2026-12-24（5316·swsresearch） | 2026-12-24（5308·swsresearch） | 2026-12-24（5310·swsresearch） | 2026-12-24（5297·swsresearch） | — | — |
| 801210.SI | 社会服务 | 2026-12-24（5316·swsresearch） | 2026-12-24（5308·swsresearch） | 2026-12-24（5310·swsresearch） | 2026-12-24（5297·swsresearch） | — | — |
| 801230.SI | 综合 | 2026-12-24（5316·swsresearch） | 2026-12-24（5308·swsresearch） | 2026-12-24（5310·swsresearch） | 2026-12-24（5297·swsresearch） | — | — |
| 801710.SI | 建筑材料 | 2026-12-24（3103·swsresearch） | 2026-12-24（3100·swsresearch） | 2026-12-24（3102·swsresearch） | 2026-12-24（3093·swsresearch） | — | — |
| 801720.SI | 建筑装饰 | 2026-12-24（3103·swsresearch） | 2026-12-24（3100·swsresearch） | 2026-12-24（3102·swsresearch） | 2026-12-24（3093·swsresearch） | — | — |
| 801730.SI | 电力设备 | 2026-12-24（3103·swsresearch） | 2026-12-24（3101·swsresearch） | 2026-12-24（3103·swsresearch） | 2026-12-24（3094·swsresearch） | — | — |
| 801740.SI | 国防军工 | 2026-12-24（3103·swsresearch） | 2026-12-24（3101·swsresearch） | 2026-12-24（3103·swsresearch） | 2026-12-24（3094·swsresearch） | — | — |
| 801750.SI | 计算机 | 2026-12-24（3103·swsresearch） | 2026-12-24（3101·swsresearch） | 2026-12-24（3103·swsresearch） | 2026-12-24（3094·swsresearch） | — | — |
| 801760.SI | 传媒 | 2026-12-24（3103·swsresearch） | 2026-12-24（3101·swsresearch） | 2026-12-24（3103·swsresearch） | 2026-12-24（3094·swsresearch） | — | — |
| 801770.SI | 通信 | 2026-12-24（3103·swsresearch） | 2026-12-24（3101·swsresearch） | 2026-12-24（3103·swsresearch） | 2026-12-24（3094·swsresearch） | — | — |
| 801780.SI | 银行 | 2026-12-24（3103·swsresearch） | 2026-12-24（3101·swsresearch） | 2026-12-24（3103·swsresearch） | 2026-12-24（3094·swsresearch） | — | — |
| 801790.SI | 非银金融 | 2026-12-24（3103·swsresearch） | 2026-12-24（3101·swsresearch） | 2026-12-24（3103·swsresearch） | 2026-12-24（3094·swsresearch） | — | — |
| 801880.SI | 汽车 | 2026-12-24（3103·swsresearch） | 2026-12-24（3100·swsresearch） | 2026-12-24（3102·swsresearch） | 2026-12-24（3093·swsresearch） | — | — |
| 801890.SI | 机械设备 | 2026-12-24（3103·swsresearch） | 2026-12-24（3100·swsresearch） | 2026-12-24（3102·swsresearch） | 2026-12-24（3093·swsresearch） | — | — |
| 801950.SI | 煤炭 | 2026-12-24（2397·swsresearch） | 2026-12-24（1209·swsresearch） | 2026-12-24（1209·swsresearch） | 2026-12-24（1207·swsresearch） | — | — |
| 801960.SI | 石油石化 | 2026-12-24（1209·swsresearch） | 2026-12-24（1209·swsresearch） | 2026-12-24（1209·swsresearch） | 2026-12-24（1207·swsresearch） | — | — |
| 801970.SI | 环保 | 2026-12-24（1209·swsresearch） | 2026-12-24（1209·swsresearch） | 2026-12-24（1209·swsresearch） | 2026-12-24（1207·swsresearch） | — | — |
| 801980.SI | 美容护理 | 2026-12-24（1209·swsresearch） | 2026-12-24（1209·swsresearch） | 2026-12-24（1209·swsresearch） | 2026-12-24（1207·swsresearch） | — | — |

## 历史修订（上游改了旧日期的值；不拒收，只列出）

- 931079.CSI.pb: 1 处，如 [('2026-12-24', 3.5869, 3.5864)]

口径：EPS 唯一来源为李神奇数据网（计算口径未核实，元/每股，每 5 个交易日取 1 点）；与 PE 来源不同、不可互相换算。
