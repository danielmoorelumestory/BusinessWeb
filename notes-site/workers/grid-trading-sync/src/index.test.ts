import { afterEach, describe, expect, it, vi } from 'vitest';
import { existsSync, readFileSync } from 'node:fs';
import { resolve } from 'node:path';
import worker, { clsDayLimit, dailyFetchBudget, type Env, isIndexPanoramaTime, minuteFetchBudget, pickMinuteCodes, readPremiums, runSync, shouldTriggerDailyAnalysis, syncPremiums, triggerDailyAnalysis, triggerIndexPanorama } from './index';

type Call = { sql: string; bindings: unknown[] };

function fakeEnv(results: unknown[] = []) {
  const calls: Call[] = [];
  const DB = {
    prepare(sql: string) {
      const call = { sql, bindings: [] as unknown[] };
      calls.push(call);
      const statement = {
        bind(...bindings: unknown[]) {
          call.bindings = bindings;
          return statement;
        },
        run: async () => ({ success: true }),
        all: async () => ({ results }),
        first: async () => null,
      };
      return statement;
    },
  };
  return { env: { DB } as unknown as Env, calls };
}

const quoteBody = (code: string) => {
  const fields = Array<string>(88).fill('');
  Object.assign(fields, { 3: '1.234', 30: '20261019161458', 61: 'ETF', 77: '-0.14', 78: '1.236' });
  return `v_sh${code}="${fields.join('~')}";`;
};

afterEach(() => vi.unstubAllGlobals());

describe('dailyFetchBudget', () => {
  it('reserves one premium request per 40 codes within the worker fetch limit', () => {
    expect(dailyFetchBudget(41)).toBe(5);
    expect(41 + dailyFetchBudget(41) + Math.ceil(41 / 40)).toBe(48);
    expect(dailyFetchBudget(50)).toBe(0);
  });
});

describe('定时任务 fetch 配额', () => {
  it('日K 预算扣除 CLS 已用请求，总数不超过上限', () => {
    expect(dailyFetchBudget(26, 7)).toBe(14);
    expect(7 + 1 + 26 + dailyFetchBudget(26, 7)).toBe(48);
    expect(dailyFetchBudget(26, 25)).toBe(0);
  });
  it('标的越多 CLS 补缺天数越少，但始终刷新最近 2 日', () => {
    expect(clsDayLimit(0)).toBe(8);
    expect(clsDayLimit(26)).toBe(6);
    expect(clsDayLimit(47)).toBe(2);
  });
});

describe('每日分析触发', () => {
  const at = (iso: string) => Date.parse(iso);
  it('只在北京时间 15:45 这一轮触发', () => {
    expect(shouldTriggerDailyAnalysis(at('2026-11-03T07:45:00Z'))).toBe(true);
    expect(shouldTriggerDailyAnalysis(at('2026-11-03T07:30:00Z'))).toBe(false);
    expect(shouldTriggerDailyAnalysis(at('2026-11-03T02:45:00Z'))).toBe(false);
  });
  it('没有配置密钥时不发请求', async () => {
    const fetchMock = vi.fn();
    vi.stubGlobal('fetch', fetchMock);
    await triggerDailyAnalysis(fakeEnv().env);
    expect(fetchMock).not.toHaveBeenCalled();
  });
  it('配置密钥后触发 main 上的工作流，失败不抛错', async () => {
    const fetchMock = vi.fn(async (_url: string, _init: RequestInit) => new Response('nope', { status: 403 }));
    vi.stubGlobal('fetch', fetchMock);
    vi.spyOn(console, 'error').mockImplementation(() => undefined);
    await triggerDailyAnalysis({ ...fakeEnv().env, GITHUB_DISPATCH_TOKEN: 'token' });
    const [url, init] = fetchMock.mock.calls[0];
    expect(url).toContain('/actions/workflows/daily-analysis-snapshot.yml/dispatches');
    expect(init.method).toBe('POST');
    expect(init.body).toBe(JSON.stringify({ ref: 'main' }));
    expect((init.headers as Record<string, string>).authorization).toBe('Bearer token');
  });
});

describe('指数全景收盘刷新触发', () => {
  const at = (iso: string) => Date.parse(iso);
  const controller = (iso: string) => ({ cron: '30,45 1,12 * * MON-FRI', scheduledTime: at(iso), noRetry() {} }) as unknown as ScheduledController;
  const ctx = { waitUntil() {}, passThroughOnException() {} } as unknown as ExecutionContext;
  it('只在北京时间 20:30（UTC 12:30）这一轮触发', () => {
    expect(isIndexPanoramaTime(at('2026-12-07T12:30:00Z'))).toBe(true);
    expect(isIndexPanoramaTime(at('2026-12-07T12:45:00Z'))).toBe(false);
    expect(isIndexPanoramaTime(at('2026-12-07T01:30:00Z'))).toBe(false);
    expect(isIndexPanoramaTime(at('2026-12-07T07:45:00Z'))).toBe(false);
  });
  it('没有配置密钥时不发请求', async () => {
    const fetchMock = vi.fn();
    vi.stubGlobal('fetch', fetchMock);
    await triggerIndexPanorama(fakeEnv().env);
    expect(fetchMock).not.toHaveBeenCalled();
  });
  it('配置密钥后触发 main 上的指数全景工作流，失败不抛错', async () => {
    const fetchMock = vi.fn(async (_url: string, _init: RequestInit) => new Response('nope', { status: 403 }));
    vi.stubGlobal('fetch', fetchMock);
    vi.spyOn(console, 'error').mockImplementation(() => undefined);
    await triggerIndexPanorama({ ...fakeEnv().env, GITHUB_DISPATCH_TOKEN: 'token' });
    const [url, init] = fetchMock.mock.calls[0];
    expect(url).toContain('/actions/workflows/index-panorama.yml/dispatches');
    expect(init.method).toBe('POST');
    expect(init.body).toBe(JSON.stringify({ ref: 'main' }));
    expect((init.headers as Record<string, string>).authorization).toBe('Bearer token');
  });
  it('夜间两轮只做触发，不跑盘中复盘指标更新', async () => {
    const fetchMock = vi.fn(async (_url: string, _init: RequestInit) => new Response(null, { status: 204 }));
    vi.stubGlobal('fetch', fetchMock);
    const { env, calls } = fakeEnv();
    const withToken = { ...env, GITHUB_DISPATCH_TOKEN: 'token' };
    await worker.scheduled!(controller('2026-12-07T12:30:00Z'), withToken, ctx);
    expect(fetchMock).toHaveBeenCalledTimes(1);
    expect(fetchMock.mock.calls[0][0]).toContain('/index-panorama.yml/dispatches');
    await worker.scheduled!(controller('2026-12-07T12:45:00Z'), withToken, ctx);
    expect(fetchMock).toHaveBeenCalledTimes(1);
    expect(calls).toEqual([]);
  });
});

describe('定时触发配置', () => {
  // 测试可能在仓库根目录或 Worker 目录下运行（jsdom 环境里 import.meta.url 不是 file: 地址）
  const file = ['notes-site/workers/grid-trading-sync/wrangler.jsonc', 'wrangler.jsonc'].map(p => resolve(process.cwd(), p)).find(existsSync)!;
  const config = JSON.parse(readFileSync(file, 'utf8')
    .split('\n').filter(line => !line.trim().startsWith('//')).join('\n')) as { triggers: { crons: string[] } };
  const fires = (cron: string, minute: number, hour: number) => {
    const [m, h, , , dow] = cron.split(' ');
    const has = (field: string, v: number) => field === '*' || field.split(',').some(part => {
      const [range, step] = part.split('/');
      const [lo, hi] = range === '*' ? [0, 59] : range.split('-').map(Number);
      return v >= lo && v <= (hi ?? lo) && (!step || (v - lo) % Number(step) === 0);
    });
    return has(m, minute) && has(h, hour) && dow === 'MON-FRI';
  };
  it('免费版最多 5 条 cron，工作日 UTC 12:30 有一轮', () => {
    expect(config.triggers.crons).toHaveLength(5);
    expect(config.triggers.crons.filter(cron => fires(cron, 30, 12))).toHaveLength(1);
  });
});

describe('分钟线轮转', () => {
  it('配额扣除溢价和已用请求，不超过标的数', () => {
    expect(minuteFetchBudget(82, 7)).toBe(38);
    expect(minuteFetchBudget(10, 7)).toBe(10);
    expect(minuteFetchBudget(200, 60)).toBe(0);
  });

  it('从未成功的优先，其次是最久没同步的', () => {
    const last = new Map([['a', 300], ['b', 100], ['c', 200]]);
    expect(pickMinuteCodes(['a', 'b', 'c', 'd'], last, 3)).toEqual(['d', 'b', 'c']);
  });

  it('三轮内覆盖全部 82 只，每轮不超过配额', () => {
    const codes = Array.from({ length: 82 }, (_, i) => String(510000 + i));
    const last = new Map<string, number>(), seen = new Set<string>();
    for (let run = 1; run <= 3; run++) {
      const picked = pickMinuteCodes(codes, last, minuteFetchBudget(codes.length, 7));
      expect(picked).toHaveLength(38);
      for (const code of picked) { last.set(code, run); seen.add(code); }
    }
    expect(seen.size).toBe(82);
  });
});

describe('runSync', () => {
  it('标的超过配额时总请求数不超限，只给实际抓取的标的写日志，优先最久没同步的', async () => {
    const codes = Array.from({ length: 82 }, (_, i) => String(510000 + i));
    const { env, calls } = fakeEnv(codes.slice(0, 44).map((code, i) => ({ code, last: i + 1 })));
    const fetchMock = vi.fn(async (_url: string) => new Response(JSON.stringify({ data: {} })));
    vi.stubGlobal('fetch', fetchMock);
    const result = await runSync(env, 'cron', codes, 7);
    expect(7 + fetchMock.mock.calls.length).toBeLessThanOrEqual(48);
    expect(result).toMatchObject({ codes: 82, minuteCodes: 38, ok: 38, failed: 0 });
    const logged = calls.filter(call => call.sql.startsWith('INSERT INTO sync_log')).map(call => call.bindings[2]);
    expect(logged).toEqual(codes.slice(44));
  });

  it('fetches premiums before minute and daily bars so the worker fetch limit cannot starve them', async () => {
    const { env } = fakeEnv();
    const fetchMock = vi.fn(async (_url: string) => new Response(new TextEncoder().encode(quoteBody('510300'))));
    vi.stubGlobal('fetch', fetchMock);
    await runSync(env, 'cron', ['510300']);
    expect(String(fetchMock.mock.calls[0][0])).toContain('qt.gtimg.cn');
  });
});

describe('syncPremiums', () => {
  it('uses exchange prefix plus code and upserts parsed premiums', async () => {
    const { env, calls } = fakeEnv();
    const fetchMock = vi.fn(async () => new Response(new TextEncoder().encode(quoteBody('510300'))));
    vi.stubGlobal('fetch', fetchMock);

    await expect(syncPremiums(env, ['510300', '510300', 'bad'])).resolves.toEqual({ ok: 1, skipped: 0, failed: 0 });
    expect(fetchMock).toHaveBeenCalledWith('https://qt.gtimg.cn/q=sh510300');
    expect(calls.at(-1)?.bindings).toEqual(['510300', '20261019', -0.14, 1.236, 1.234, expect.any(Number)]);
  });
});

describe('readPremiums', () => {
  it('normalizes date filters and returns camel-cased rows', async () => {
    const row = { code: '510300', date: '2026-10-19', premiumRate: -0.14, referenceNav: 1.236, price: 1.234 };
    const { env, calls } = fakeEnv([row]);

    const response = await readPremiums(env, new URL('https://worker/premium?codes=510300,510300,bad&from=2026-10-01&to=2026-10-19'));

    await expect(response.json()).resolves.toEqual({ premiums: [row] });
    expect(calls.at(-1)?.bindings).toEqual(['510300', '20261001', '20261019']);
  });
});
