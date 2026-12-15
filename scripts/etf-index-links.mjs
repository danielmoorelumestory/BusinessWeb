// ETF → 指数全景关联指数：网格详情页据此给出「指数位置全景」链接。
// 直接跟踪：交易所登记的跟踪指数（上交所 FUND_LIST 的 INDEX_CODE、深交所基金子网的“拟合指数”）在指数全景数据包里。
// 相近指数：跟踪指数不在指数全景里时，按 RELATED 人工指定题材最接近的指数；题材同样接近时优先申万行业（换手率完整）。
// 用法：node scripts/etf-index-links.mjs   （联网取两所 ETF 清单；指数清单读 public/index-panorama/data-bundle.js）
import { readFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { writeJsonIfChanged } from './lib/json-io.mjs'

const REPO = join(dirname(fileURLToPath(import.meta.url)), '..')
const OUT = join(REPO, 'src/data/etfIndexLinks.json')
const BUNDLE = join(REPO, 'public/index-panorama/data-bundle.js')
const UA = 'Mozilla/5.0 (BusinessWeb etf-index-links)'
const SSE_URL = p => `https://query.sse.com.cn/commonSoaQuery.do?isPagination=true&pageHelp.pageSize=100&pageHelp.pageNo=${p}&pageHelp.beginPage=${p}&pageHelp.cacheSize=1&sqlId=FUND_LIST&fundType=00`
const SZSE_URL = p => `https://fund.szse.cn/api/report/ShowReport/data?SHOWTYPE=JSON&CATALOGID=1945&TABKEY=tab1&PAGENO=${p}`
const CSI_BASIC_URL = c => `https://www.csindex.com.cn/csindex-home/indexInfo/index-basic-info/${c}`
const CNI_DAILY_URL = c => `https://hq.cnindex.com.cn/market/market/getIndexDailyDataWithDataFormat?indexCode=${c}&startDate=2026-01-05&endDate=2026-01-09&frequency=day`

/** 跟踪指数代码（去后缀、大写）→ 指数全景里题材最接近的指数。只收能说清关系的，说不清的（如央企改革、海外行业）宁可不给。 */
export const RELATED = {
  // 电力设备 / 新能源
  '931994': '801730.SI', // 电网设备 → 申万电力设备
  '399808': '801730.SI', // 中证新能源 → 申万电力设备
  // 汽车
  '931230': '801880.SI', // 汽车零部件 → 申万汽车
  '930721': '801880.SI', // 智能汽车 → 申万汽车
  // 机械 / 社服 / 建材 / 化工 / 军工
  '931866': '801890.SI', // 机床（工业母机）→ 申万机械设备
  '930633': '801210.SI', // 旅游 → 申万社会服务
  '931009': '801710.SI', // 全指建筑材料 → 申万建筑材料
  '000813': '801030.SI', // 细分化工 → 申万基础化工
  '980018': '801740.SI', // 卫星通信 → 申万国防军工
  // 计算机 / 传媒 / 科技
  '930986': '801750.SI', // 金融科技 → 申万计算机
  '930851': '801750.SI', // 云计算与大数据 → 申万计算机
  '930601': 'H30202.CSI', // 软件服务 → 中证全指软件
  '930901': '399971.SZ', // 动漫游戏 → 中证传媒
  '931071': '930713.CSI', // 中证人工智能产业 → 中证人工智能主题
  '931087': '000993.SH', // 科技龙头 → 全指信息
  // 半导体 / 电子 / 电池
  '950125': 'H30184.CSI', // 科创板半导体材料设备 → 全指半导体
  '931790': 'H30184.CSI', // 中韩半导体 → 全指半导体
  '000685': '990001.CSI', // 科创板芯片 → 中华半导体芯片
  '980030': '801080.SI', // 消费电子 → 申万电子
  '980032': '931719.CSI', // 新能电池 → 中证电池
  '980027': '931719.CSI', // 储能电池 → 中证电池
  // 医药 / 消费 / 农业
  'H30217': '399989.SZ', // 医疗器械 → 中证医疗
  '000913': '000991.SH', // 沪深300医药卫生 → 全指医药
  '930641': '000991.SH', // 中药 → 全指医药
  '399987': '399997.SZ', // 中证酒 → 中证白酒
  '000815': '801120.SI', // 细分食品饮料 → 申万食品饮料
  '930707': '801010.SI', // 畜牧养殖 → 申万农林牧渔
  '399365': '801010.SI', // 国证粮食 → 申万农林牧渔
  // 有色
  '930598': '801050.SI', // 稀土产业 → 申万有色金属
  'H11059': '801050.SI', // 工业有色金属 → 申万有色金属
  '931238': '801050.SI', // 沪深港黄金产业股票 → 申万有色金属
  // 金融
  'H30035': '801790.SI', // 沪深300非银行金融 → 申万非银金融
  // 宽基
  '399296': '399006.SZ', // 创业板成长 → 创业板指
  // 港股科技
  '930967': 'HSTECH.HK', // 港股通信息技术 → 恒生科技
  '987008': 'HSTECH.HK', // 港股通科技30 → 恒生科技
  '931637': 'HSTECH.HK', // 港股通互联网 → 恒生科技
  'H30533': 'HSTECH.HK', // 中国海外互联网50（中概互联）→ 恒生科技
}

const body = code => String(code || '').trim().toUpperCase().split('.')[0]
/** 交易所登记的跟踪指数字段里取代码：深交所个别写成「931024（港元）/931028（人民币）」，取第一个。 */
const indexCodeOf = raw => (String(raw || '').trim().toUpperCase().match(/^[0-9A-Z]+/) || [''])[0]

/** 指数全景数据包里的指数清单：[{code, name, category}]。 */
export function bundleIndices(text) {
  return [...text.matchAll(/"code":\s*"([^"]+)",\s*"name":\s*"([^"]+)",\s*"category":\s*"([^"]*)"/g)]
    .map(([, code, name, category]) => ({ code, name, category }))
}

/** 指数全景里显示的名字：申万行业加「申万」前缀，免得「电子」「汽车」这类名字看不出是哪个指数。 */
const displayName = index => (index.code.endsWith('.SI') && !index.name.startsWith('申万') ? `申万${index.name}` : index.name)

/**
 * rows：[{code, name, index, indexName}]（两所清单合并）；indices：指数全景清单。
 * 返回 {links, unmatched}：links 以 ETF 代码为键；tracked 是交易所登记的跟踪指数「代码 名称」，只有相近指数才写。
 * trackedNames：指数官网的名称（优先于清单里的简称）。
 */
export function buildLinks(rows, indices, related = RELATED, trackedNames = {}) {
  const byBody = new Map(indices.map(index => [body(index.code), index]))
  const byCode = new Map(indices.map(index => [index.code, index]))
  for (const [tracked, target] of Object.entries(related)) {
    if (!byCode.has(target)) throw new Error(`RELATED ${tracked} → ${target}：指数全景里没有这个指数`)
    if (byBody.has(tracked)) throw new Error(`RELATED ${tracked} 已在指数全景里，应直接跟踪，不该写相近`)
  }
  const links = {}
  const unmatched = []
  for (const row of rows) {
    const tracked = indexCodeOf(row.index)
    const direct = tracked && byBody.get(tracked)
    if (direct) {
      links[row.code] = { index: direct.code, name: displayName(direct), relation: 'tracks' }
      continue
    }
    const target = tracked && related[tracked] && byCode.get(related[tracked])
    if (target) {
      const name = (trackedNames[tracked] || row.indexName || '').trim()
      links[row.code] = { index: target.code, name: displayName(target), relation: 'related', tracked: name ? `${tracked} ${name}` : tracked }
      continue
    }
    unmatched.push(row)
  }
  return { links: Object.fromEntries(Object.entries(links).sort(([a], [b]) => a.localeCompare(b))), unmatched }
}

async function getJson(url, referer, tries = 4) {
  let last
  for (let i = 0; i < tries; i += 1) {
    try {
      const response = await fetch(url, { headers: { 'User-Agent': UA, Referer: referer }, signal: AbortSignal.timeout(40000) })
      if (!response.ok) throw new Error(`HTTP ${response.status}`)
      return await response.json()
    } catch (error) {
      last = error
      if (i + 1 < tries) await new Promise(resolve => setTimeout(resolve, 1500 * (i + 1)))
    }
  }
  throw new Error(`${url}: ${last}`)
}

async function exchangeRows() {
  const rows = []
  for (let p = 1; ; p += 1) {
    const data = (await getJson(SSE_URL(p), 'https://www.sse.com.cn/')).pageHelp.data
    for (const r of data) rows.push({ code: r.fundCode, name: r.fundAbbr || r.secNameFull, index: r.INDEX_CODE, indexName: (r.INDEX_NAME || '').trim() })
    if (data.length < 100) break
  }
  for (let p = 1; ; p += 1) {
    const [table] = await getJson(SZSE_URL(p), 'https://fund.szse.cn/')
    for (const r of table.data) {
      const [index = '', ...name] = String(r.nhzs || '').trim().split(/\s+/)
      rows.push({ code: r.sys_key.match(/<u>(\d{6})<\/u>/)[1], name: r.kzjcurl.match(/<u>([^<]+)<\/u>/)[1], index, indexName: name.join(' ') })
    }
    if (p >= table.metadata.pagecount) break
  }
  return rows
}

/** 同一指数常有多只 ETF 分在两所：任一行里以「指数」结尾的全称优先（上交所清单写全称），没有再用简称。 */
export function listNames(rows) {
  const names = {}
  for (const row of rows) {
    const code = indexCodeOf(row.index), name = String(row.indexName || '').trim()
    if (code && name && (!names[code] || (/指数$/.test(name) && !/指数$/.test(names[code])))) names[code] = name
  }
  return names
}

/**
 * 两所清单都只给了简称、英文缩写（如「CNIESBI」）或没写名称的相近指数，到指数官网取名称，便于页面说明“本 ETF 实际跟踪什么”。
 * 国证（98、39 开头）先查国证指数网，其余与查不到的查中证官网；名称只是说明，每个只试一次，取不到就沿用清单里的。
 */
async function officialNames(known) {
  const codes = Object.keys(RELATED).filter(code => !/指数$/.test(known[code] || ''))
  const names = {}
  for (const code of codes) {
    try {
      if (/^(98|39)/.test(code)) {
        const name = (await getJson(CNI_DAILY_URL(code), 'https://www.cnindex.com.cn/', 1)).data?.indexName
        if (name) { names[code] = name; continue }
      }
      const data = (await getJson(CSI_BASIC_URL(code), 'https://www.csindex.com.cn/', 1)).data || {}
      if (data.indexFullNameCn || data.indexShortNameCn) names[code] = data.indexFullNameCn || data.indexShortNameCn
    } catch { /* 取不到就沿用清单里的简称或只写代码 */ }
  }
  return names
}

async function main() {
  const indices = bundleIndices(readFileSync(BUNDLE, 'utf8'))
  if (indices.length < 50) throw new Error(`指数全景数据包只解析出 ${indices.length} 个指数，格式可能变了`)
  const rows = await exchangeRows()
  const known = listNames(rows)
  const { links, unmatched } = buildLinks(rows, indices, RELATED, { ...known, ...await officialNames(known) })
  const values = Object.values(links)
  const written = writeJsonIfChanged(OUT, {
    generatedAt: new Date().toISOString(),
    source: '上交所 ETF 清单 INDEX_CODE、深交所基金子网 ETF 列表「拟合指数」；相近指数为人工指定（scripts/etf-index-links.mjs RELATED）',
    links,
  }, { pretty: true })
  console.log(`ETF ${rows.length} 只：直接跟踪 ${values.filter(v => v.relation === 'tracks').length}，相近 ${values.filter(v => v.relation === 'related').length}，无关联 ${unmatched.length}；${written ? '已写入' : '内容未变'} ${OUT}`)
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  main().catch(error => { console.error(error); process.exit(1) })
}
