import { afterEach, describe, expect, it, vi } from 'vitest';
import { dailyVolumes, fetchDailyTurnoverRates, turnoverTrend } from './grid-turnover-trend';

afterEach(() => vi.unstubAllGlobals());

describe('成交量加权趋势', () => {
  it('取日线成交量（手）换算万手，跳过缺失、非正值与盘中未收盘的当天', () => {
    const volumes = dailyVolumes([
      { date: '2026-12-01', volume: 123456 },
      { date: '2026-12-02' },
      { date: '2026-12-03', volume: 0 },
      { date: '2026-12-04', volume: Number.NaN },
      { date: '2026-12-07', volume: 20000 },
      { date: '2026-12-08', volume: 50000 },
    ], '2026-12-08');
    expect([...volumes]).toEqual([['2026-12-01', 12.3456], ['2026-12-07', 2]]);
  });

  it('与成交额同一递推：缺量处断开，段首 11 倍重新起算', () => {
    const bars = [
      { date: '2026-12-01', volume: 20000 },
      { date: '2026-12-02', volume: 40000 },
      { date: '2026-12-03' },
      { date: '2026-12-04', volume: 30000 },
    ];
    expect([...turnoverTrend(bars, dailyVolumes(bars))]).toEqual([
      ['2026-12-01', { amount: 2, weighted: 22 }],
      ['2026-12-02', { amount: 4, weighted: 24 }],
      ['2026-12-04', { amount: 3, weighted: 33 }],
    ]);
  });
});

describe('加权递推与换手率', () => {
  it('按完整日线递推，缺值后按段首重启', () => {
    const bars = ['2026-11-18', '2026-11-19', '2026-11-20', '2026-11-23', '2026-11-24'].map(date => ({ date }));
    const points = turnoverTrend(bars, new Map([
      ['2026-11-18', 2],
      ['2026-11-19', 4],
      ['2026-11-23', 3],
      ['2026-11-24', 5],
    ]));
    expect([...points]).toEqual([
      ['2026-11-18', { amount: 2, weighted: 22 }],
      ['2026-11-19', { amount: 4, weighted: 24 }],
      ['2026-11-23', { amount: 3, weighted: 33 }],
      ['2026-11-24', { amount: 5, weighted: 35 }],
    ]);
  });

  it('逐页取 ETF 第八项换手率（%），跳过空值、0（腾讯无流通份额时给 0.00）与范围外的值', async () => {
    const row = (date: string, rate: unknown) => [date, '1', '1', '1', '1', '999', {}, rate, '3790.61'];
    const history = Array.from({ length: 640 }, (_, i) => {
      const date = new Date(Date.UTC(2024, 3, 8 + i)).toISOString().slice(0, 10);
      return row(date, '1.25');
    });
    const respond = (rows: unknown[][]) => Response.json({ data: { sz159593: { day: rows } } });
    const fetch = vi.fn()
      .mockResolvedValueOnce(respond(history))
      .mockResolvedValueOnce(respond([
        row('2024-04-01', '6.92'), row('2024-04-02', 3.1), row('2024-04-03', ''), row('2024-04-05', '0.00'), row('2024-04-08', '8.8'),
      ]));
    vi.stubGlobal('fetch', fetch);

    const rates = await fetchDailyTurnoverRates('sz159593', '2024-04-01', '2026-11-25');

    expect(rates.get('2024-04-01')).toBe(6.92);
    expect(rates.get('2024-04-02')).toBe(3.1);
    expect(rates.has('2024-04-03')).toBe(false);
    expect(rates.has('2024-04-05')).toBe(false);
    expect(rates.get('2024-04-08')).toBe(1.25); // 取第一页的值；第二页里越界的同日行被跳过
    expect(new URL(fetch.mock.calls[1][0]).searchParams.get('param')).toBe('sz159593,day,2024-04-01,2024-04-07,640,qfq');
  });
});
