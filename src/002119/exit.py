# -*- coding: utf-8 -*-
"""002119 出场规则（涨停日收盘买入 → 各种卖法）"""
import json, math, gzip

B = "/root/tmp/002119"
rows = []
with gzip.open("/root/quant/data/all_daily_bs/002119.sz.csv.gz", "rt") as f:
    h = f.readline()
    for l in f:
        v = l.strip().split(",")
        def fl_(x):
            try: return float(x)
            except: return 0.0
        rows.append(dict(d=v[0], o=fl_(v[2]), h=fl_(v[3]), l=fl_(v[4]), c=fl_(v[5]), pc=fl_(v[6]),
                         v=fl_(v[7]), pct=fl_(v[11])))
kd = [r["d"] for r in rows]; K = {r["d"]: r for r in rows}
closes = [K[d]["c"] for d in kd]

def sta(x):
    n = len(x)
    if n < 2: return dict(n=n)
    m = sum(x)/n; sd = math.sqrt(sum((v-m)**2 for v in x)/(n-1))
    sv = sorted(x)
    return dict(n=n, avg=round(m, 2), med=round(sv[n//2], 2),
                t=round(m/(sd/math.sqrt(n)), 2) if sd else None,
                win=round(sum(1 for v in x if v > 0)/n*100))

no = []; nc = []; hi5o = []; hi5c = []; lo5o = []; lo5c = []
hb = []; hbd = []; mb = []; mbd = []; h1 = []; h2 = []; h3 = []; h5 = []; h10 = []; h20 = []
sl = []; nlu = 0; nld = 0; ndays = 0

for i in range(1, len(kd)):
    r = K[kd[i]]
    if r["pct"] < 9.8: continue
    ndays += 1
    if i+1 >= len(kd): continue
    n = K[kd[i+1]]
    o1 = (n["o"]/r["c"]-1)*100; c1 = (n["c"]/r["c"]-1)*100
    no.append(o1); nc.append(c1)
    if n["pct"] >= 9.8: nlu += 1
    if n["pct"] <= -9.8: nld += 1
    if o1 > 5: hi5o.append(o1); hi5c.append(c1)
    else: lo5o.append(o1); lo5c.append(c1)
    # 持到断板
    j = i+1
    while j < len(kd) and K[kd[j]]["pct"] >= 9.8: j += 1
    jj = min(j, len(kd)-1)
    hb.append((K[kd[jj]]["c"]/r["c"]-1)*100); hbd.append(jj-i)
    # 跌破 MA5 收盘卖
    k = i+1
    while k < len(kd):
        m5 = sum(closes[k-4:k+1])/5
        if K[kd[k]]["c"] < m5: break
        k += 1
    kk = min(k, len(kd)-1)
    mb.append((K[kd[kk]]["c"]/r["c"]-1)*100); mbd.append(kk-i)
    for N, arr in ((1, h1), (2, h2), (3, h3), (5, h5), (10, h10), (20, h20)):
        if i+N < len(kd): arr.append((K[kd[i+N]]["c"]/r["c"]-1)*100)
    if o1 < -5: sl.append(o1)

out = dict(next_open=sta(no), next_close=sta(nc), hi5_open=sta(hi5o), hi5_close=sta(hi5c),
           lo5_open=sta(lo5o), lo5_close=sta(lo5c), hold_until_break=sta(hb),
           hold_until_break_days=round(sum(hbd)/len(hbd), 1), ma5_break=sta(mb),
           ma5_break_days=round(sum(mbd)/len(mbd), 1), next_limit_up=nlu, next_limit_down=nld,
           hold1=sta(h1), hold2=sta(h2), hold3=sta(h3), hold5=sta(h5), hold10=sta(h10), hold20=sta(h20),
           stop_loss_open=sta(sl) if sl else dict(n=0), days=ndays)
json.dump(out, open(B + "/exit.json", "w"), ensure_ascii=False)
print(json.dumps(out, ensure_ascii=False))
