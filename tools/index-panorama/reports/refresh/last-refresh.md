# 指数全景刷新报告

- 结果：**部分成功：验证通过并已发布，但有来源沿用旧缓存或未联网（见下表），不代表全部最新**（退出码 10）
- 模式：online；开始 2026-12-12T06:05:13Z（北京 2026-12-12T14:05:13+08:00），结束 2026-12-12T06:19:06Z
- 数据包 asOf：2026-12-11（上一版 2026-12-11）。**生成时间不等于数据时间**，各字段日期见下表
- 已发布：是；备份：data/refresh-backups/20261212T060513Z；失败现场：data/refresh-work/20261212T060513Z

## 各步骤

| 步骤 | 状态 | 说明 | 秒 |
|---|---|---|---|
| 行情/中证 fetch_data | 成功 | 腾讯和申万行情在线刷新；中证仅刷新生产已有中证 store 的指数；丢弃生产中不存在的新中证 store ['data/store/indicator_930606_CSI.csv', 'data/store/indicator_930651_CSI.csv', 'data/store/indicator_930653_CSI.csv', 'data/store/indicator_930697_CSI.csv', 'data/store/indicator_930713_CSI.csv', 'data/store/indicator_930743_CSI.csv', 'data/store/indicator_931066_CSI.csv', 'data/store/indicator_931079_CSI.csv', 'data/store/indicator_931151_CSI.csv', 'data/store/indicator_931152_CSI.csv', 'data/store/indicator_931160_CSI.csv', 'data/store/indicator_931719_CSI.csv', 'data/store/indicator_931775_CSI.csv', 'data/store/indicator_932000_CSI.csv', 'data/store/indicator_990001_CSI.csv', 'data/store/indicator_H30184_CSI.csv', 'data/store/indicator_H30199_CSI.csv', 'data/store/indicator_H30202_CSI.csv', 'data/store/indicator_H30269_CSI.csv', 'data/store/indicator_H30590_CSI.csv']（保持既有选源） | 210.7 |
| provider domestic | 成功 | 修订 0 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw）；蛋卷滚动尾点被更新尾点取代 6 列（已记入报告，非丢数据） | 347.6 |
| provider supplemental | 部分成功 | 修订 0 个旧观测值；新字段 0；20 个请求错误（这些接口沿用上一份有效 raw） | 60.5 |
| 原站 EPS | 成功 | 抓取 2026-12-12T06:15:44.689Z，原站面板日 20261211，修订 0 个旧值 | 94.7 |
| provider constituent_fin | 成功 | 修订 0 个旧观测值；新字段 0；0 个请求错误（这些接口沿用上一份有效 raw） | 50.9 |
| 最终数据包 enrich-only | 成功 | 四个 provider 缓存统一生成 | 6.2 |
| 数据包门禁 | 成功 | 结构/观测/末日/选源/EPS 一一对应通过；manager_audit 通过；修订 0 个旧值 | 61.9 |
| 发布 | 成功 | 原子替换 99 个文件；备份 data/refresh-backups/20261212T060513Z | 0.2 |

## 各指数字段真实最新日期（样本数·来源）

| 代码 | 名称 | 价格 | PE | PB | 股息率 | EPS | ROE |
|---|---|---|---|---|---|---|---|
| 000001.SH | 上证指数 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3688·domestic） | 2026-12-11（18·domestic） | 2026-12-11（42·domestic） | 2026-12-11（1066·original_eps） | — |
| 399001.SZ | 深证成指 | 2026-12-11（5329·tencent） | 2026-12-11（516·domestic） | 2026-12-11（516·domestic） | 2026-12-11（17·domestic） | 2026-12-11（1066·original_eps） | 2026-12-11（368·domestic） |
| 399006.SZ | 创业板指 | 2026-12-11（4015·cache+tencent） | 2026-12-11（516·domestic） | 2026-12-11（516·domestic） | 2026-12-11（17·domestic） | 2026-12-11（803·original_eps） | 2026-12-11（368·domestic） |
| 000688.SH | 科创50 | 2026-12-11（1683·cache+tencent） | 2026-12-11（1563·domestic） | 2026-12-11（359·domestic） | 2026-12-11（42·domestic） | 2026-12-11（311·original_eps） | 2026-12-11（359·domestic） |
| 000016.SH | 上证50 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3690·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | 2026-12-11（1066·original_eps） | 2026-12-11（369·domestic） |
| 000300.SH | 沪深300 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3690·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | 2026-12-11（1054·original_eps） | 2026-12-11（366·domestic） |
| 000905.SH | 中证500 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3690·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | 2026-12-11（968·original_eps） | 2026-12-11（368·domestic） |
| 000852.SH | 中证1000 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3510·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | 2026-12-11（592·original_eps） | 2026-12-11（368·domestic） |
| 000903.SH | 中证A100 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3690·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | 2026-12-11（1000·original_eps） | 2026-12-11（369·domestic） |
| 000906.SH | 中证800 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（42·domestic） | 2026-12-11（968·original_eps） | — |
| 000985.SH | 中证全指 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（42·domestic） | — | — |
| 399303.SZ | 国证2000 | 2026-12-11（3090·tencent） | 2026-12-11（15·domestic） | 2026-12-11（15·domestic） | — | — | — |
| 932000.CSI | 中证2000 | 2026-12-11（3148·csi） | 2026-12-11（849·csi） | — | 2026-12-11（42·domestic） | — | — |
| 000010.SH | 上证180 | 2026-12-11（5329·tencent） | 2026-12-11（3690·csi） | — | 2026-12-11（25·csi_indicator） | — | — |
| 000009.SH | 上证380 | 2026-12-11（3897·tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（25·csi_indicator） | — | — |
| 399004.SZ | 深证100R | 2026-12-11（5329·tencent） | — | — | — | — | — |
| 399005.SZ | 中小100 | 2026-12-11（4953·tencent） | — | — | — | — | — |
| 399106.SZ | 深证综指 | 2026-12-11（5329·tencent） | — | — | — | — | — |
| 399330.SZ | 深证100 | 2026-12-11（5073·tencent） | — | — | — | — | — |
| 000002.SH | 上证A指 | 2026-12-11（5329·tencent） | 2026-12-11（3688·csi） | — | 2026-12-11（25·csi_indicator） | — | — |
| 000003.SH | 上证B指 | 2026-12-11（5329·tencent） | 2026-12-11（3684·csi） | — | 2026-12-11（25·csi_indicator） | — | — |
| 399101.SZ | 中小综指 | 2026-12-11（5230·tencent） | — | — | — | — | — |
| 000922.CSI | 中证红利 | 2026-12-11（5329·tencent） | 2026-12-11（3690·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | 2026-12-11（902·original_eps） | 2026-12-11（369·domestic） |
| 000932.SH | 中证消费 | 2026-12-11（4238·tencent） | 2026-12-11（3690·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | — | 2026-12-11（368·domestic） |
| 399967.SZ | 中证军工 | 2026-12-11（2754·tencent） | 2026-12-11（3088·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | 2026-12-11（631·original_eps） | 2026-12-11（368·domestic） |
| 399975.SZ | 证券公司 | 2026-12-11（2754·tencent） | 2026-12-11（2814·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | 2026-12-11（653·original_eps） | 2026-12-11（368·domestic） |
| 399986.SZ | 中证银行 | 2026-12-11（2754·tencent） | 2026-12-11（2814·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | 2026-12-11（653·original_eps） | 2026-12-11（369·domestic） |
| 399971.SZ | 中证传媒 | 2026-12-11（2754·tencent） | 2026-12-11（2942·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | — | 2026-12-11（369·domestic） |
| 000827.SH | 中证环保 | 2026-12-11（3628·tencent） | 2026-12-11（3690·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | 2026-12-11（690·original_eps） | 2026-12-11（368·domestic） |
| 000986.SH | 全指能源 | 2026-12-11（4114·cache+tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（42·domestic） | — | — |
| 000987.SH | 全指材料 | 2026-12-11（4114·cache+tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（42·domestic） | — | — |
| 000988.SH | 全指工业 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（42·domestic） | — | — |
| 000989.SH | 全指可选 | 2026-12-11（4114·cache+tencent） | 2026-12-11（3690·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | — | 2026-12-11（369·domestic） |
| 000990.SH | 全指消费 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（42·domestic） | — | — |
| 000991.SH | 全指医药 | 2026-12-11（4114·cache+tencent） | 2026-12-11（3690·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | — | 2026-12-11（368·domestic） |
| 000992.SH | 全指金融 | 2026-12-11（4114·cache+tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（42·domestic） | — | — |
| 000993.SH | 全指信息 | 2026-12-11（4114·cache+tencent） | 2026-12-11（3690·domestic） | 2026-12-11（516·domestic） | 2026-12-11（42·domestic） | — | 2026-12-11（388·domestic） |
| 000994.SH | 全指通信 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（42·domestic） | — | — |
| 000995.SH | 全指公用 | 2026-12-11（5329·cache+tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（42·domestic） | — | — |
| H30184.CSI | 全指半导体 | 2026-12-11（5327·csi） | 2026-12-11（3273·domestic） | — | 2026-12-11（40·domestic） | — | — |
| H30202.CSI | 全指软件 | 2026-12-11（5327·csi） | 2026-12-11（3273·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 931160.CSI | 全指通信设备 | 2026-12-11（1896·csi） | 2026-12-11（1896·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 931775.CSI | 全指房地产 | 2026-12-11（5329·csi） | 2026-12-11（1283·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 930697.CSI | 全指家电 | 2026-12-11（5329·csi） | 2026-12-11（2791·domestic） | — | 2026-12-11（40·domestic） | — | — |
| H30199.CSI | 全指电力 | 2026-12-11（5327·csi） | 2026-12-11（3273·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 990001.CSI | 半导体芯片 | 2026-12-11（1649·csi） | 2026-12-11（1650·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 930651.CSI | 中证计算机 | 2026-12-11（5329·csi） | 2026-12-11（2812·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 930713.CSI | 人工智能 | 2026-12-11（3511·csi） | 2026-12-11（2772·domestic） | — | 2026-12-11（40·domestic） | — | — |
| H30590.CSI | 机器人 | 2026-12-11（3872·csi） | 2026-12-11（2890·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 931079.CSI | 5G通信 | 2026-12-11（2659·csi） | 2026-12-11（1857·domestic） | 2026-12-11（394·domestic） | 2026-12-11（40·domestic） | — | 2026-12-11（394·domestic） |
| 931151.CSI | 光伏产业 | 2026-12-11（3386·csi） | 2026-12-11（1860·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 399976.SZ | 新能源车 | 2026-12-11（2759·tencent） | 2026-12-11（2814·csi） | — | 2026-12-11（40·domestic） | — | — |
| 931719.CSI | 电池 | 2026-12-11（2903·csi） | 2026-12-11（1369·domestic） | — | 2026-12-11（40·domestic） | — | 2026-09-30（24·constituent_fin） |
| 399989.SZ | 中证医疗 | 2026-12-11（2759·tencent） | 2026-12-11（2814·csi） | 2026-12-11（516·domestic） | 2026-12-11（40·domestic） | — | 2026-12-11（516·domestic） |
| 931152.CSI | 创新药 | 2026-12-11（2903·csi） | 2026-12-11（1860·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 930743.CSI | 生物科技 | 2026-12-11（3628·csi） | 2026-12-11（2755·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 399997.SZ | 中证白酒 | 2026-12-11（2793·tencent） | 2026-12-11（2793·csi） | 2026-12-11（516·domestic） | 2026-12-11（40·domestic） | — | 2026-12-11（369·domestic） |
| 930653.CSI | 食品饮料 | 2026-12-11（5329·csi） | 2026-12-11（2812·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 399998.SZ | 中证煤炭 | 2026-12-11（2793·tencent） | 2026-12-11（2793·domestic） | 2026-12-11（516·domestic） | 2026-12-11（40·domestic） | — | 2026-12-11（369·domestic） |
| 000819.SH | 有色金属 | 2026-12-11（5329·tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 930606.CSI | 中证钢铁 | 2026-12-11（4358·csi） | 2026-12-11（2859·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 000949.SH | 中证农业 | 2026-12-11（5329·tencent） | 2026-12-11（3690·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 399973.SZ | 中证国防 | 2026-12-11（2754·tencent） | 2026-12-11（2942·domestic） | — | 2026-12-11（40·domestic） | — | — |
| 931066.CSI | 军工龙头 | 2026-12-11（3386·csi） | 2026-12-11（2160·domestic） | — | 2026-12-11（40·domestic） | — | — |
| H30269.CSI | 红利低波 | 2026-12-11（5087·csi） | 2026-12-11（3166·domestic） | 2026-12-11（516·domestic） | 2026-12-11（40·domestic） | — | 2026-12-11（369·domestic） |
| 399809.SZ | 保险主题 | 2026-12-11（2764·tencent） | 2026-12-11（2777·domestic） | — | 2026-12-11（40·domestic） | — | — |
| HSI.HK | 恒生指数 | 2026-12-11（5409·cache+tencent） | 2026-12-11（50·supplemental） | 2026-12-11（516·domestic） | 2026-12-11（50·supplemental） | — | 2026-12-11（368·domestic） |
| HSTECH.HK | 恒生科技 | 2026-12-11（1572·cache+tencent） | 2026-12-11（330·domestic） | 2026-12-11（330·domestic） | 2026-12-11（17·domestic） | — | 2026-12-11（330·domestic） |
| HSCEI.HK | 恒生国企 | 2026-12-11（5407·cache+tencent） | 2026-12-11（50·supplemental） | 2026-12-11（516·domestic） | 2026-12-11（50·supplemental） | — | 2026-12-11（369·domestic） |
| SPX.US | 标普500 | 2026-12-11（5524·cache+tencent） | 2026-12-11（5·supplemental） | 2026-12-11（516·domestic） | 2026-12-11（5·supplemental） | — | 2026-12-11（419·domestic） |
| IXIC.US | 纳斯达克综指 | 2026-12-11（5522·cache+tencent） | — | — | — | — | — |
| DJI.US | 道琼斯工业 | 2026-12-11（5525·cache+tencent） | 2026-12-11（16·supplemental） | — | 2026-12-11（16·supplemental） | — | — |
| 801010.SI | 农林牧渔 | 2026-12-11（5307·swsresearch） | 2026-12-11（5299·swsresearch） | 2026-12-11（5301·swsresearch） | 2026-12-11（5288·swsresearch） | — | — |
| 801030.SI | 基础化工 | 2026-12-11（5307·swsresearch） | 2026-12-11（5299·swsresearch） | 2026-12-11（5301·swsresearch） | 2026-12-11（5288·swsresearch） | — | — |
| 801040.SI | 钢铁 | 2026-12-11（5307·swsresearch） | 2026-12-11（5298·swsresearch） | 2026-12-11（5300·swsresearch） | 2026-12-11（5286·swsresearch） | — | — |
| 801050.SI | 有色金属 | 2026-12-11（5307·swsresearch） | 2026-12-11（5299·swsresearch） | 2026-12-11（5301·swsresearch） | 2026-12-11（5288·swsresearch） | — | — |
| 801080.SI | 电子 | 2026-12-11（5307·swsresearch） | 2026-12-11（5298·swsresearch） | 2026-12-11（5300·swsresearch） | 2026-12-11（5287·swsresearch） | — | — |
| 801110.SI | 家用电器 | 2026-12-11（5307·swsresearch） | 2026-12-11（5299·swsresearch） | 2026-12-11（5301·swsresearch） | 2026-12-11（5288·swsresearch） | — | — |
| 801120.SI | 食品饮料 | 2026-12-11（5307·swsresearch） | 2026-12-11（5299·swsresearch） | 2026-12-11（5301·swsresearch） | 2026-12-11（5288·swsresearch） | — | — |
| 801130.SI | 纺织服饰 | 2026-12-11（5307·swsresearch） | 2026-12-11（5299·swsresearch） | 2026-12-11（5301·swsresearch） | 2026-12-11（5288·swsresearch） | — | — |
| 801140.SI | 轻工制造 | 2026-12-11（5307·swsresearch） | 2026-12-11（5298·swsresearch） | 2026-12-11（5300·swsresearch） | 2026-12-11（5287·swsresearch） | — | — |
| 801150.SI | 医药生物 | 2026-12-11（5307·swsresearch） | 2026-12-11（5298·swsresearch） | 2026-12-11（5300·swsresearch） | 2026-12-11（5287·swsresearch） | — | — |
| 801160.SI | 公用事业 | 2026-12-11（5307·swsresearch） | 2026-12-11（5299·swsresearch） | 2026-12-11（5301·swsresearch） | 2026-12-11（5288·swsresearch） | — | — |
| 801170.SI | 交通运输 | 2026-12-11（5307·swsresearch） | 2026-12-11（5298·swsresearch） | 2026-12-11（5300·swsresearch） | 2026-12-11（5287·swsresearch） | — | — |
| 801180.SI | 房地产 | 2026-12-11（5307·swsresearch） | 2026-12-11（5299·swsresearch） | 2026-12-11（5301·swsresearch） | 2026-12-11（5288·swsresearch） | — | — |
| 801200.SI | 商贸零售 | 2026-12-11（5307·swsresearch） | 2026-12-11（5299·swsresearch） | 2026-12-11（5301·swsresearch） | 2026-12-11（5288·swsresearch） | — | — |
| 801210.SI | 社会服务 | 2026-12-11（5307·swsresearch） | 2026-12-11（5299·swsresearch） | 2026-12-11（5301·swsresearch） | 2026-12-11（5288·swsresearch） | — | — |
| 801230.SI | 综合 | 2026-12-11（5307·swsresearch） | 2026-12-11（5299·swsresearch） | 2026-12-11（5301·swsresearch） | 2026-12-11（5288·swsresearch） | — | — |
| 801710.SI | 建筑材料 | 2026-12-11（3094·swsresearch） | 2026-12-11（3091·swsresearch） | 2026-12-11（3093·swsresearch） | 2026-12-11（3084·swsresearch） | — | — |
| 801720.SI | 建筑装饰 | 2026-12-11（3094·swsresearch） | 2026-12-11（3091·swsresearch） | 2026-12-11（3093·swsresearch） | 2026-12-11（3084·swsresearch） | — | — |
| 801730.SI | 电力设备 | 2026-12-11（3094·swsresearch） | 2026-12-11（3092·swsresearch） | 2026-12-11（3094·swsresearch） | 2026-12-11（3085·swsresearch） | — | — |
| 801740.SI | 国防军工 | 2026-12-11（3094·swsresearch） | 2026-12-11（3092·swsresearch） | 2026-12-11（3094·swsresearch） | 2026-12-11（3085·swsresearch） | — | — |
| 801750.SI | 计算机 | 2026-12-11（3094·swsresearch） | 2026-12-11（3092·swsresearch） | 2026-12-11（3094·swsresearch） | 2026-12-11（3085·swsresearch） | — | — |
| 801760.SI | 传媒 | 2026-12-11（3094·swsresearch） | 2026-12-11（3092·swsresearch） | 2026-12-11（3094·swsresearch） | 2026-12-11（3085·swsresearch） | — | — |
| 801770.SI | 通信 | 2026-12-11（3094·swsresearch） | 2026-12-11（3092·swsresearch） | 2026-12-11（3094·swsresearch） | 2026-12-11（3085·swsresearch） | — | — |
| 801780.SI | 银行 | 2026-12-11（3094·swsresearch） | 2026-12-11（3092·swsresearch） | 2026-12-11（3094·swsresearch） | 2026-12-11（3085·swsresearch） | — | — |
| 801790.SI | 非银金融 | 2026-12-11（3094·swsresearch） | 2026-12-11（3092·swsresearch） | 2026-12-11（3094·swsresearch） | 2026-12-11（3085·swsresearch） | — | — |
| 801880.SI | 汽车 | 2026-12-11（3094·swsresearch） | 2026-12-11（3091·swsresearch） | 2026-12-11（3093·swsresearch） | 2026-12-11（3084·swsresearch） | — | — |
| 801890.SI | 机械设备 | 2026-12-11（3094·swsresearch） | 2026-12-11（3091·swsresearch） | 2026-12-11（3093·swsresearch） | 2026-12-11（3084·swsresearch） | — | — |
| 801950.SI | 煤炭 | 2026-12-11（2388·swsresearch） | 2026-12-11（1200·swsresearch） | 2026-12-11（1200·swsresearch） | 2026-12-11（1198·swsresearch） | — | — |
| 801960.SI | 石油石化 | 2026-12-11（1200·swsresearch） | 2026-12-11（1200·swsresearch） | 2026-12-11（1200·swsresearch） | 2026-12-11（1198·swsresearch） | — | — |
| 801970.SI | 环保 | 2026-12-11（1200·swsresearch） | 2026-12-11（1200·swsresearch） | 2026-12-11（1200·swsresearch） | 2026-12-11（1198·swsresearch） | — | — |
| 801980.SI | 美容护理 | 2026-12-11（1200·swsresearch） | 2026-12-11（1200·swsresearch） | 2026-12-11（1200·swsresearch） | 2026-12-11（1198·swsresearch） | — | — |

## 历史修订（上游改了旧日期的值；不拒收，只列出）

- 无

## 蛋卷滚动尾点替换（周一网格 + 最新交易日尾点；旧尾点被更新尾点取代，不是丢数据）

- HSI.HK.pb: 2026-12-10=1.0124 → 新末日 2026-12-11
- HSI.HK.roe: 2026-12-10=10.08 → 新末日 2026-12-11
- HSCEI.HK.pb: 2026-12-10=0.8704 → 新末日 2026-12-11
- HSCEI.HK.roe: 2026-12-10=9.52 → 新末日 2026-12-11
- SPX.US.pb: 2026-12-10=4.9144 → 新末日 2026-12-11
- SPX.US.roe: 2026-12-10=22.68 → 新末日 2026-12-11

口径：EPS 唯一来源为李神奇数据网（计算口径未核实，元/每股，每 5 个交易日取 1 点）；与 PE 来源不同、不可互相换算。
