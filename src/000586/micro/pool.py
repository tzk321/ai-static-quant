# -*- coding: utf-8 -*-
# 全市场涨停/炸板池回算（baostock 本地 gz，不复权价）+ 连板高度分层次日结果
import glob, gzip, json, time

OUT = '/root/tmp/000586/micro'
CODE = '000586.sz'

fs = sorted(glob.glob('/root/quant/data/all_daily_bs/*.csv.gz'))
rows = {}          # date -> [zt, zb, dt, max_lbc]
ztday = {}         # date -> set(code6)
ev = []            # events: dict(d, c, lbc, nxt_pct, nxt_gap, nxt_lu, nxt_dt, nxt_hi, nxt_lo, amt, turn)
lu586 = []
t0 = time.time()
for fi, f in enumerate(fs):
    code = f.split('/')[-1].replace('.csv.gz', '')
    if not (code.endswith('.sz') or code.endswith('.sh')):
        continue
    c6 = code.split('.')[0]
    ex = code.split('.')[-1]
    th = 19.5 if (c6.startswith('30') or c6.startswith('68')) else 9.7
    lbc = 0
    prev = None
    try:
        with gzip.open(f, 'rt', encoding='utf-8', errors='ignore') as fh:
            fh.readline()
            for line in fh:
                p = line.rstrip('\n').split(',')
                if len(p) < 13:
                    continue
                d = p[0][:10]
                try:
                    o = float(p[2]); h = float(p[3]); lo = float(p[4]); c = float(p[5]); pc = float(p[6])
                    pct = float(p[11]); st = p[12].strip(); ts = p[10].strip()
                except Exception:
                    continue
                if ts != '1' or st == '1':
                    lbc = 0
                    prev = (d, False, 0, o, c, pc, h, lo, 0.0, 0.0)
                    continue
                lu = (pct >= th and pc > 0)
                zb = False
                if (not lu) and pc > 0:
                    if (h / pc - 1) * 100 >= th - 0.25 and pct < th - 1.0:
                        zb = True
                if lu:
                    lbc += 1
                else:
                    lbc = 0
                # 处理上一行的次日结果
                if prev is not None and prev[1]:
                    pd, _, plbc, po, pc0, ppc, ph, plo, pamt, pturn = prev
                    ev.append(dict(d=pd, c=c6, lbc=plbc, nxt_pct=round(pct, 2),
                                   nxt_gap=round((o / pc0 - 1) * 100, 2) if pc0 else None,
                                   nxt_lu=1 if lu else 0, nxt_dt=1 if pct <= -th else 0,
                                   nxt_hi=round((h / pc0 - 1) * 100, 2), amt=pamt, turn=pturn))
                r = rows.get(d)
                if r is None:
                    r = [0, 0, 0, 0, 0]   # zt, zb, dt, max_lbc, zt_ge2
                    rows[d] = r
                if lu:
                    r[0] += 1
                    if lbc == 1:
                        r[4] += 1
                    if lbc > r[3]:
                        r[3] = lbc
                    ztday.setdefault(d, set()).add(c6)
                elif zb:
                    r[1] += 1
                elif pct <= -th:
                    r[2] += 1
                if code == CODE and lu:
                    lu586.append(dict(d=d, lbc=lbc, o=o, h=h, lo=lo, c=c, pc=pc, pct=pct,
                                      amt=float(p[8]), turn=float(p[10]) if p[10] else 0))
                prev = (d, lu, lbc, o, c, pc, h, lo, 0.0, 0.0)
    except Exception as e:
        print('ERR', code, e)
    if fi % 500 == 0:
        print('progress', fi, round(time.time() - t0, 1), flush=True)

dates = sorted(rows)
out = dict(rows={d: rows[d] for d in dates}, ev=ev, lu586=lu586, n_days=len(dates))
json.dump(out, open(OUT + '/pool.json', 'w'), ensure_ascii=False)
print('wrote pool.json days', len(dates), 'ev', len(ev), 'time', round(time.time() - t0, 1))
