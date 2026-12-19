# -*- coding: utf-8 -*-
# 连板分层 + 情绪温度 + 题材地位 + 席位 + 盘口
import json, math, statistics as st

D = '/root/tmp/000586/micro'
P = json.load(open(D + '/pool.json', encoding='utf-8'))
rows, ev = P['rows'], P['ev']
dates = sorted(rows)
evf = [e for e in ev if e['nxt_gap'] is not None and abs(e['nxt_gap']) < 25 and abs(e['nxt_pct']) < 35]

def agg(xs):
    n = len(xs)
    if n < 2:
        return dict(n=n, avg=round(sum(xs)/n, 2) if xs else 0, med=round(st.median(xs), 2) if xs else 0, t=0, win=0)
    m = sum(xs)/n; s = st.pstdev(xs)
    t = m/(s/math.sqrt(n)) if s > 0 else 0
    return dict(n=n, avg=round(m, 2), med=round(st.median(xs), 2), t=round(t, 1),
                win=round(sum(1 for x in xs if x > 0)/n*100))

# ---- 1. 连板高度分层
layers = []
for lo, hi, lbl in ((1, 1, '首板'), (2, 2, '2 板'), (3, 3, '3 板'), (4, 6, '4~6 板'), (7, 99, '7 板+')):
    xs = [e for e in evf if lo <= e['lbc'] <= hi]
    layers.append(dict(lbl=lbl, n=len(xs),
                       gap=agg([x['nxt_gap'] for x in xs]),
                       pct=agg([x['nxt_pct'] for x in xs]),
                       adv=round(sum(x['nxt_lu'] for x in xs)/len(xs)*100, 1),
                       dt=round(sum(x['nxt_dt'] for x in xs)/len(xs)*100, 1),
                       up=round(sum(1 for x in xs if x['nxt_pct'] > 0)/len(xs)*100, 1)))

# 3 板那天 + 市场情绪温度
# 每日温度：涨停家数、炸板率、最高板、昨日涨停今日溢价
lux = {}
for e in evf:
    lux.setdefault(e['d'], []).append(e['nxt_pct'])

temp = {}
for d in dates:
    zt, zb, dt, mx, _ = rows[d]
    temp[d] = dict(zt=zt, zb=zb, mx=mx, zb_rate=round(zb/(zt+zb)*100, 1) if (zt+zb) else 0,
                   prem=round(sum(lux[d])/len(lux[d]), 2) if d in lux else None)

def temp_bucket(e):
    t = temp.get(e['d']) or {}
    z = t.get('zt', 0)
    r = t.get('zb_rate', 0)
    if z < 40 and r < 25: return '冷（<40 家）'
    if z >= 80: return '热（≥80 家）'
    if r >= 30: return '分歧（炸板率≥30%）'
    return '温（40~80 家）'

print('== 连板分层')
for L in layers:
    print(L['lbl'], L['n'], L['gap']['avg'], L['pct']['avg'], 't', L['pct']['t'], '晋级', L['adv'], '跌停', L['dt'], '阳', L['up'])

print('== 3板样本按温度')
x3 = [e for e in evf if e['lbc'] == 3]
for b in ('冷（<40 家）', '温（40~80 家）', '热（≥80 家）', '分歧（炸板率≥30%）'):
    xs = [e for e in x3 if temp_bucket(e) == b]
    if xs:
        print(b, len(xs), 'gap', agg([e['nxt_gap'] for e in xs])['avg'], 'pct', agg([e['nxt_pct'] for e in xs]),
              '晋级', round(sum(e['nxt_lu'] for e in xs)/len(xs)*100, 1), '跌停', round(sum(e['nxt_dt'] for e in xs)/len(xs)*100, 1))

print('== 12-18 温度')
t18 = temp['2026-12-18']; t17 = temp['2026-12-17']
print(t18, t17)
# 000586 历史涨停日温度
lu586 = P['lu586']
hist = []
for x in lu586[-12:]:
    hist.append(dict(d=x['d'], lbc=x['lbc'], zt=temp.get(x['d'], {}).get('zt'), zb_rate=temp.get(x['d'], {}).get('zb_rate'),
                     mx=temp.get(x['d'], {}).get('mx'), prem=temp.get(x['d'], {}).get('prem')))
print('== 000586 近 12 涨停日'); 
for h in hist: print(h)

out = dict(layers=layers, temp18=t18, temp17=t17, hist=hist,
           temp38=[dict(lbl=b, n=len([e for e in x3 if temp_bucket(e) == b]),
                        gap=agg([e['nxt_gap'] for e in x3 if temp_bucket(e) == b])['avg'],
                        pct=agg([e['nxt_pct'] for e in x3 if temp_bucket(e) == b])['avg'],
                        t=agg([e['nxt_pct'] for e in x3 if temp_bucket(e) == b])['t'],
                        adv=round(sum(e['nxt_lu'] for e in x3 if temp_bucket(e) == b)/max(1, len([e for e in x3 if temp_bucket(e) == b]))*100, 1),
                        dt=round(sum(e['nxt_dt'] for e in x3 if temp_bucket(e) == b)/max(1, len([e for e in x3 if temp_bucket(e) == b]))*100, 1))
                    for b in ('冷（<40 家）', '温（40~80 家）', '热（≥80 家）', '分歧（炸板率≥30%）')],
           n_ev=len(evf), n_ev_raw=len(ev))
json.dump(out, open(D + '/micro.json', 'w'), ensure_ascii=False)
print('wrote micro.json', layers[2])
