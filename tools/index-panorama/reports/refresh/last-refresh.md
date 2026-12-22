# 指数全景刷新报告

- 结果：**部分成功：验证通过并已发布，但有来源沿用旧缓存或未联网（见下表），不代表全部最新**（退出码 10）
- 模式：online；开始 2026-12-22T19:42:54Z（北京 2026-12-23T03:42:54+08:00），结束 2026-12-22T19:53:26Z
- 数据包 asOf：2026-12-22（上一版 2026-12-22）。**生成时间不等于数据时间**，各字段日期见下表
- 已发布：是；备份：data/refresh-backups/20261222T194254Z；失败现场：data/refresh-work/20261222T194254Z

## 各步骤

| 步骤 | 状态 | 说明 | 秒 |
|---|---|---|---|
| 行情/中证 fetch_data | 成功 | 腾讯和申万行情在线刷新；中证仅刷新生产已有中证 store 的指数；丢弃生产中不存在的新中证 store ['data/store/indicator_930050_CSI.csv', 'data/store/indicator_930606_CSI.csv', 'data/store/indicator_930651_CSI.csv', 'data/store/indicator_930653_CSI.csv', 'data/store/indicator_930697_CSI.csv', 'data/store/indicator_930713_CSI.csv', 'data/store/indicator_930743_CSI.csv', 'data/store/indicator_931066_CSI.csv', 'data/store/indicator_931079_CSI.csv', 'data/store/indicator_931151_CSI.csv', 'data/store/indicator_931152_CSI.csv', 'data/store/indicator_931160_CSI.csv', 'data/store/indicator_931643_CSI.csv', 'data/store/indicator_931719_CSI.csv', 'data/store/indicator_931775_CSI.csv', 'data/store/indicator_932000_CSI.csv', 'data/store/indicator_990001_CSI.csv', 'data/store/indicator_H30184_CSI.csv', 'data/store/indicator_H30199_CSI.csv', 'data/store/indicator_H30202_CSI.csv', 'data/store/indicator_H30269_CSI.csv', 'data/store/indicator_H30590_CSI.csv']（保持既有选源） | 169.0 |
| provider domestic | 成功 | 修订 3 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw） | 290.4 |
| provider supplemental | 部分成功 | 修订 0 个旧观测值；新字段 0；20 个请求错误（这些接口沿用上一份有效 raw） | 53.9 |
| 原站 EPS | 失败→沿用旧缓存 | 抓取失败，保留旧 raw：Error: Page.evaluate: Error: index panel unavailable
    at https://lishenqi.vip/:25996:21
    at async eval (eval at evaluate (:291:30), <anonymous>:9:13)
    at async <anonymous>:317:30 | 5.3 |
| provider constituent_fin | 成功 | 修订 0 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw） | 27.4 |
| 最终数据包 enrich-only | 成功 | 四个 provider 缓存统一生成 | 7.5 |
| 数据包门禁 | 成功 | 结构/观测/末日/选源/EPS 一一对应通过；manager_audit 通过；修订 4 个旧值 | 77.9 |
| 发布 | 成功 | 原子替换 61 个文件；备份 data/refresh-backups/20261222T194254Z | 0.4 |

## 各指数字段真实最新日期（样本数·来源）

| 代码 | 名称 | 价格 | PE | PB | 股息率 | EPS | ROE |
|---|---|---|---|---|---|---|---|
| 000001.SH | 上证指数 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3695·domestic） | 2026-12-22（25·domestic） | 2026-12-22（49·domestic） | 2026-12-15（1067·original_eps） | — |
| 399001.SZ | 深证成指 | 2026-12-22（5336·tencent） | 2026-12-22（517·domestic） | 2026-12-22（517·domestic） | 2026-12-22（24·domestic） | 2026-12-15（1067·original_eps） | 2026-12-22（370·domestic） |
| 399006.SZ | 创业板指 | 2026-12-22（4022·cache+tencent） | 2026-12-22（517·domestic） | 2026-12-22（517·domestic） | 2026-12-22（24·domestic） | 2026-12-15（804·original_eps） | 2026-12-22（370·domestic） |
| 000688.SH | 科创50 | 2026-12-22（1690·cache+tencent） | 2026-12-22（1570·domestic） | 2026-12-22（361·domestic） | 2026-12-22（49·domestic） | 2026-12-15（311·original_eps） | 2026-12-22（361·domestic） |
| 000016.SH | 上证50 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3697·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | 2026-12-15（1067·original_eps） | 2026-12-22（371·domestic） |
| 000300.SH | 沪深300 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3697·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | 2026-12-15（1054·original_eps） | 2026-12-22（368·domestic） |
| 000905.SH | 中证500 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3697·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | 2026-12-15（969·original_eps） | 2026-12-22（370·domestic） |
| 000852.SH | 中证1000 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3517·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | 2026-12-15（592·original_eps） | 2026-12-22（370·domestic） |
| 000903.SH | 中证A100 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3697·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | 2026-12-15（1000·original_eps） | 2026-12-22（371·domestic） |
| 000906.SH | 中证800 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（49·domestic） | 2026-12-15（969·original_eps） | — |
| 000985.SH | 中证全指 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（49·domestic） | — | — |
| 399303.SZ | 国证2000 | 2026-12-22（3097·tencent） | 2026-12-21（21·domestic） | 2026-12-21（21·domestic） | — | — | — |
| 932000.CSI | 中证2000 | 2026-12-22（3155·csi） | 2026-12-22（856·csi） | — | 2026-12-22（49·domestic） | — | — |
| 000010.SH | 上证180 | 2026-12-22（5336·tencent） | 2026-12-22（3697·csi） | — | 2026-12-22（32·csi_indicator） | — | — |
| 000009.SH | 上证380 | 2026-12-22（3904·tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（32·csi_indicator） | — | — |
| 399004.SZ | 深证100R | 2026-12-22（5336·tencent） | — | — | — | — | — |
| 399005.SZ | 中小100 | 2026-12-22（4960·tencent） | — | — | — | — | — |
| 399106.SZ | 深证综指 | 2026-12-22（5336·tencent） | — | — | — | — | — |
| 399330.SZ | 深证100 | 2026-12-22（5080·tencent） | — | — | — | — | — |
| 399101.SZ | 中小综指 | 2026-12-22（5237·tencent） | — | — | — | — | — |
| 000510.SH | 中证A500 | 2026-12-22（5336·tencent） | 2026-12-22（557·domestic） | — | 2026-12-22（26·domestic） | — | — |
| 930050.CSI | 中证A50 | 2026-12-22（2910·csi） | 2026-12-22（722·csi） | — | 2026-12-22（26·domestic） | — | — |
| 000904.SH | 中证200 | 2026-12-22（5336·tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（26·domestic） | — | — |
| 000698.SH | 科创100 | 2026-12-22（1691·tencent） | 2026-12-22（840·domestic） | — | 2026-12-22（26·domestic） | — | — |
| 000680.SH | 科创综指 | 2026-12-22（1691·tencent） | 2026-12-22（506·domestic） | — | 2026-12-22（26·domestic） | — | — |
| 931643.CSI | 科创创业50 | 2026-12-22（1691·csi） | 2026-12-22（1362·csi） | — | 2026-12-22（26·domestic） | — | — |
| 399673.SZ | 创业板50 | 2026-12-22（3044·tencent） | 2026-12-21（7·domestic） | 2026-12-21（7·domestic） | — | — | — |
| 399850.SZ | 深证50 | 2026-12-22（773·tencent） | 2026-12-21（7·domestic） | 2026-12-21（7·domestic） | — | — | — |
| 000922.CSI | 中证红利 | 2026-12-22（5336·tencent） | 2026-12-22（3697·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | 2026-12-15（903·original_eps） | 2026-12-22（371·domestic） |
| 000932.SH | 中证消费 | 2026-12-22（4245·tencent） | 2026-12-22（3697·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | — | 2026-12-22（370·domestic） |
| 399967.SZ | 中证军工 | 2026-12-22（2761·tencent） | 2026-12-22（3095·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | 2026-12-15（631·original_eps） | 2026-12-22（370·domestic） |
| 399975.SZ | 证券公司 | 2026-12-22（2761·tencent） | 2026-12-22（2821·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | 2026-12-15（653·original_eps） | 2026-12-22（370·domestic） |
| 399986.SZ | 中证银行 | 2026-12-22（2761·tencent） | 2026-12-22（2821·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | 2026-12-15（653·original_eps） | 2026-12-22（371·domestic） |
| 399971.SZ | 中证传媒 | 2026-12-22（2761·tencent） | 2026-12-22（2949·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | — | 2026-12-22（371·domestic） |
| 000827.SH | 中证环保 | 2026-12-22（3635·tencent） | 2026-12-22（3697·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | 2026-12-15（691·original_eps） | 2026-12-22（370·domestic） |
| 000986.SH | 全指能源 | 2026-12-22（4121·cache+tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（49·domestic） | — | — |
| 000987.SH | 全指材料 | 2026-12-22（4121·cache+tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（49·domestic） | — | — |
| 000988.SH | 全指工业 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（49·domestic） | — | — |
| 000989.SH | 全指可选 | 2026-12-22（4121·cache+tencent） | 2026-12-22（3697·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | — | 2026-12-22（371·domestic） |
| 000990.SH | 全指消费 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（49·domestic） | — | — |
| 000991.SH | 全指医药 | 2026-12-22（4121·cache+tencent） | 2026-12-22（3697·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | — | 2026-12-22（370·domestic） |
| 000992.SH | 全指金融 | 2026-12-22（4121·cache+tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（49·domestic） | — | — |
| 000993.SH | 全指信息 | 2026-12-22（4121·cache+tencent） | 2026-12-22（3697·domestic） | 2026-12-22（517·domestic） | 2026-12-22（49·domestic） | — | 2026-12-22（390·domestic） |
| 000994.SH | 全指通信 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（49·domestic） | — | — |
| 000995.SH | 全指公用 | 2026-12-22（5336·cache+tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（49·domestic） | — | — |
| H30184.CSI | 全指半导体 | 2026-12-22（5334·csi） | 2026-12-22（3280·domestic） | — | 2026-12-22（47·domestic） | — | — |
| H30202.CSI | 全指软件 | 2026-12-22（5334·csi） | 2026-12-22（3280·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 931160.CSI | 全指通信设备 | 2026-12-22（1903·csi） | 2026-12-22（1903·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 931775.CSI | 全指房地产 | 2026-12-22（5336·csi） | 2026-12-22（1290·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 930697.CSI | 全指家电 | 2026-12-22（5336·csi） | 2026-12-22（2798·domestic） | — | 2026-12-22（47·domestic） | — | — |
| H30199.CSI | 全指电力 | 2026-12-22（5334·csi） | 2026-12-22（3280·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 990001.CSI | 半导体芯片 | 2026-12-22（1656·csi） | 2026-12-22（1657·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 930651.CSI | 中证计算机 | 2026-12-22（5336·csi） | 2026-12-22（2819·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 930713.CSI | 人工智能 | 2026-12-22（3518·csi） | 2026-12-22（2779·domestic） | — | 2026-12-22（47·domestic） | — | — |
| H30590.CSI | 机器人 | 2026-12-22（3879·csi） | 2026-12-22（2897·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 931079.CSI | 5G通信 | 2026-12-22（2666·csi） | 2026-12-22（1864·domestic） | 2026-12-22（396·domestic） | 2026-12-22（47·domestic） | — | 2026-12-22（396·domestic） |
| 931151.CSI | 光伏产业 | 2026-12-22（3393·csi） | 2026-12-22（1867·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 399976.SZ | 新能源车 | 2026-12-22（2766·tencent） | 2026-12-22（2821·csi） | — | 2026-12-22（47·domestic） | — | — |
| 931719.CSI | 电池 | 2026-12-22（2910·csi） | 2026-12-22（1376·domestic） | — | 2026-12-22（47·domestic） | — | 2026-09-30（24·constituent_fin） |
| 399989.SZ | 中证医疗 | 2026-12-22（2766·tencent） | 2026-12-22（2821·csi） | 2026-12-22（517·domestic） | 2026-12-22（47·domestic） | — | 2026-12-22（517·domestic） |
| 931152.CSI | 创新药 | 2026-12-22（2910·csi） | 2026-12-22（1867·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 930743.CSI | 生物科技 | 2026-12-22（3635·csi） | 2026-12-22（2762·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 399997.SZ | 中证白酒 | 2026-12-22（2800·tencent） | 2026-12-22（2800·csi） | 2026-12-22（517·domestic） | 2026-12-22（47·domestic） | — | 2026-12-22（371·domestic） |
| 930653.CSI | 中证食品饮料 | 2026-12-22（5336·csi） | 2026-12-22（2819·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 399998.SZ | 中证煤炭 | 2026-12-22（2800·tencent） | 2026-12-22（2800·domestic） | 2026-12-22（517·domestic） | 2026-12-22（47·domestic） | — | 2026-12-22（371·domestic） |
| 000819.SH | 中证有色金属 | 2026-12-22（5336·tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 930606.CSI | 中证钢铁 | 2026-12-22（4365·csi） | 2026-12-22（2866·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 000949.SH | 中证农业 | 2026-12-22（5336·tencent） | 2026-12-22（3697·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 399973.SZ | 中证国防 | 2026-12-22（2761·tencent） | 2026-12-22（2949·domestic） | — | 2026-12-22（47·domestic） | — | — |
| 931066.CSI | 军工龙头 | 2026-12-22（3393·csi） | 2026-12-22（2167·domestic） | — | 2026-12-22（47·domestic） | — | — |
| H30269.CSI | 红利低波 | 2026-12-22（5094·csi） | 2026-12-22（3173·domestic） | 2026-12-22（517·domestic） | 2026-12-22（47·domestic） | — | 2026-12-22（371·domestic） |
| 399809.SZ | 保险主题 | 2026-12-22（2771·tencent） | 2026-12-22（2784·domestic） | — | 2026-12-22（47·domestic） | — | — |
| HSI.HK | 恒生指数 | 2026-12-22（5416·cache+tencent） | 2026-12-22（57·supplemental） | 2026-12-21（516·domestic） | 2026-12-22（57·supplemental） | — | 2026-12-21（369·domestic） |
| HSTECH.HK | 恒生科技 | 2026-12-22（1579·cache+tencent） | 2026-12-22（332·domestic） | 2026-12-22（332·domestic） | 2026-12-22（24·domestic） | — | 2026-12-22（332·domestic） |
| HSCEI.HK | 恒生国企 | 2026-12-22（5414·cache+tencent） | 2026-12-22（57·supplemental） | 2026-12-21（516·domestic） | 2026-12-22（57·supplemental） | — | 2026-12-21（370·domestic） |
| HSHYLV.HK | 恒生港股通红利低波 | 2026-12-22（1236·hsi） | 2026-12-22（37·supplemental） | — | 2026-12-22（37·supplemental） | — | — |
| HSSCNE.HK | 恒生港股通新经济 | 2026-12-22（1236·hsi） | 2026-12-21（417·domestic） | 2026-12-21（417·domestic） | 2026-12-21（6·domestic） | — | 2026-12-21（417·domestic） |
| HSMCHYI.HK | 恒生港股通内地红利 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSSCHKY.HK | 恒生港股通红利 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSHCI.HK | 恒生医疗保健 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSIDI.HK | 恒生创新药 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSBIO.HK | 恒生生物科技 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSSCSOY.HK | 恒生港股通央企红利 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSCSOE.HK | 恒生中国央企 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSSSHID.HK | 恒生沪深港创新药50 | 2026-12-22（1272·hsi） | — | — | — | — | — |
| HSSCID.HK | 恒生港股通创新药 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSCGSI.HK | 恒生消费 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSIII.HK | 恒生互联网科技 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSSCITI.HK | 恒生港股通科技 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSSCT.HK | 恒生港股通中国科技 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| HSISC.HK | 恒指港股通 | 2026-12-22（1236·hsi） | — | — | — | — | — |
| SPX.US | 标普500 | 2026-12-22（5531·cache+tencent） | 2026-12-18（6·supplemental） | 2026-12-21（516·domestic） | 2026-12-18（6·supplemental） | — | 2026-12-21（420·domestic） |
| NDX.US | 纳斯达克100 | 2026-12-22（5518·tencent） | 2026-12-18（6·supplemental） | 2026-12-21（514·domestic） | 2026-12-18（6·supplemental） | — | 2026-12-21（514·domestic） |
| DJI.US | 道琼斯工业 | 2026-12-22（5532·cache+tencent） | 2026-12-21（22·supplemental） | — | 2026-12-21（22·supplemental） | — | — |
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

- 399001.SZ.pe: 1 处，如 [('2026-12-22', 23.2962, 23.2961)]
- 399001.SZ.pb: 1 处，如 [('2026-12-22', 2.2165, 2.2166)]
- 399001.SZ.turn: 1 处，如 [('2026-12-21', 1.4261, 1.426)]
- 931079.CSI.pb: 1 处，如 [('2026-12-22', 3.7149, 3.7152)]

口径：EPS 唯一来源为李神奇数据网（计算口径未核实，元/每股，每 5 个交易日取 1 点）；与 PE 来源不同、不可互相换算。
