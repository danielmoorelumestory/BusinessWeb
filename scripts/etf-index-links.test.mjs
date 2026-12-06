import { test } from 'node:test'
import assert from 'node:assert/strict'
import { readFileSync } from 'node:fs'
import { dirname, join } from 'node:path'
import { fileURLToPath } from 'node:url'
import { RELATED, buildLinks, bundleIndices, listNames } from './etf-index-links.mjs'

const REPO = join(dirname(fileURLToPath(import.meta.url)), '..')
const INDICES = [
  { code: '000852.SH', name: '中证1000', category: '核心宽基' },
  { code: '801730.SI', name: '电力设备', category: '行业指数' },
  { code: 'HSTECH.HK', name: '恒生科技', category: '跨境对照' },
]

test('交易所登记的跟踪指数在指数全景里就算直接跟踪，代码按主体匹配', () => {
  const { links, unmatched } = buildLinks([
    { code: '159845', name: '中证1000ETF', index: '000852', indexName: '' },
    { code: '513130', name: '恒生科技', index: 'hstech', indexName: '恒生科技指数' },
  ], INDICES, {})
  assert.deepEqual(links, {
    159845: { index: '000852.SH', name: '中证1000', relation: 'tracks' },
    513130: { index: 'HSTECH.HK', name: '恒生科技', relation: 'tracks' },
  })
  assert.equal(unmatched.length, 0)
})

test('不在指数全景里的跟踪指数按人工表给相近指数，申万行业名字加前缀，并写明实际跟踪的指数', () => {
  const { links, unmatched } = buildLinks([
    { code: '159326', name: '电网设备ETF', index: '931994', indexName: '' },
    { code: '513750', name: '港股非银', index: '931024（港元）/931028（人民币）', indexName: '中证港股通非银行金融主题指数' },
    { code: '518880', name: '黄金ETF', index: '', indexName: '' },
  ], INDICES, { 931994: '801730.SI', 931024: 'HSTECH.HK' }, { 931994: '中证电网设备主题指数' })
  assert.deepEqual(links['159326'], { index: '801730.SI', name: '申万电力设备', relation: 'related', tracked: '931994 中证电网设备主题指数' })
  assert.equal(links['513750'].tracked, '931024 中证港股通非银行金融主题指数')
  assert.deepEqual(unmatched.map(row => row.code), ['518880'])
})

test('人工表指向不存在的指数、或把已收录的指数写成相近，都直接报错', () => {
  assert.throws(() => buildLinks([], INDICES, { 931994: '801999.SI' }), /没有这个指数/)
  assert.throws(() => buildLinks([], INDICES, { '000852': '801730.SI' }), /应直接跟踪/)
})

test('指数名称取两所清单里以「指数」结尾的全称，没有全称才用简称', () => {
  assert.deepEqual(listNames([
    { index: '930707', indexName: '' },
    { index: '930707', indexName: '畜牧养殖' },
    { index: '930707', indexName: '中证畜牧养殖指数' },
    { index: '980030', indexName: '消费电子' },
  ]), { 930707: '中证畜牧养殖指数', 980030: '消费电子' })
})

test('人工表的目标都在当前指数全景数据包里，且不与已收录指数重复', () => {
  const indices = bundleIndices(readFileSync(join(REPO, 'public/index-panorama/data-bundle.js'), 'utf8'))
  assert.ok(indices.length >= 50)
  assert.doesNotThrow(() => buildLinks([], indices, RELATED))
})

test('生成的关联表格式正确：中证1000ETF 直接跟踪中证1000，黄金ETF 没有关联', () => {
  const { links } = JSON.parse(readFileSync(join(REPO, 'src/data/etfIndexLinks.json'), 'utf8'))
  assert.deepEqual(links['159845'], { index: '000852.SH', name: '中证1000', relation: 'tracks' })
  assert.equal(links['588200'].relation, 'related')
  assert.equal(links['588200'].index, '990001.CSI')
  assert.equal(links['518880'], undefined)
  for (const [code, link] of Object.entries(links)) {
    assert.match(code, /^\d{6}$/)
    assert.ok(['tracks', 'related'].includes(link.relation))
    if (link.relation === 'related') assert.ok(link.tracked)
  }
})
