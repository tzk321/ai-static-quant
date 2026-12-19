# -*- coding: utf-8 -*-
"""603288 海天味业 出场规则（主力占比≥7% 当日收盘买入 → 各种卖法）"""
import json, math, gzip

B = "/root/tmp/603288"
rows = []
with gzip.open("/root/quant/data/all_daily_bs/603288.sh.csv.gz", "rt") as f:
    f.readline()
    for l in f:
        v = l.strip().split(",")
        try:
            rows.append(dict(d=v[0], o=float(v[2]), h=float(v[3]), l=float(v[4]), c=float(v[5]),
                             pc=float(v[6]), v=float(v[7]), amt=float(v[8]), turn=float(v[9]), pct=float(v[11])))
        except Exception:
            pass
kd = [r["d"] for r in rows]; K = {r["d"]: r for r in rows}
closes = [K[d]["c"] for d in kd]

mf = json.load(open(B + "/mf.json"))
sig = set()
for x in mf:
    try:
        if float(x["ratioamount"]) >= 0.07 and float(x.get("trade") or 0) > 0:
            sig.add(x["opendate"])
    except Exception:
        pass

def sta(x):
    n = len(x)
    if n < 2: return dict(n=n)
    m = sum(x)/n; sd = math.sqrt(sum((v-m)**2 for v in x)/(n-1))
    sv = sorted(x)
    return dict(n=n, avg=round(m, 2), med=round(sv[n//2], 2),
                t=round(m/(sd/math.sqrt(n)), 2) if sd else None,
                win=round(sum(1 for v in x if v > 0)/n*100))

no = []; nc = []; hi5o = []; hi5c = []; lo5o = []; lo5c = []
hb = []; mb = []; h1 = []; h2 = []; h3 = []; h5 = []; h10 = []; h20 = []
ndays = 0

for i in range(1, len(kd)):
    d = kd[i]
    if d not in sig: continue
    r = K[d]
    ndays += 1
    if i+1 >= len(kd): continue
    n = K[kd[i+1]]
    o1 = (n["o"]/r["c"]-1)*100; c1 = (n["c"]/r["c"]-1)*100
    no.append(o1); nc.append(c1)
    if o1 > 5: hi5o.append(o1); hi5c.append(c1)
    else: lo5o.append(o1); lo5c.append(c1)
    # 持到跌破 MA5 收盘卖
    k = i+1
    while k < len(kd):
        m5 = sum(closes[k-4:k+1])/5
        if K[kd[k]]["c"] < m5: break
        k += 1
    kk = min(k, len(kd)-1)
    mb.append((K[kd[kk]]["c"]/r["c"]-1)*100)
    # 持到次日不再新高（相对前高回撤 2%）
    j = i+1
    hh = K[kd[i]]["c"]
    while j < len(kd) and K[kd[j]]["c"] >= hh*0.98:
        hh = max(hh, K[kd[j]]["c"]); j += 1
    jj = min(j, len(kd)-1)
    hb.append((K[kd[jj]]["c"]/r["c"]-1)*100)
    for N, arr in ((1, h1), (2, h2), (3, h3), (5, h5), (10, h10), (20, h20)):
        if i+N < len(kd): arr.append((K[kd[i+N]]["c"]/r["c"]-1)*100)

out = dict(next_open=sta(no), next_close=sta(nc), hi5_open=sta(hi5o) if hi5o else dict(n=0),
           hi5_close=sta(hi5c) if hi5c else dict(n=0), lo5_open=sta(lo5o), lo5_close=sta(lo5c),
           hold_until_break=sta(hb), ma5_break=sta(mb),
           hold1=sta(h1), hold2=sta(h2), hold3=sta(h3), hold5=sta(h5), hold10=sta(h10), hold20=sta(h20),
           days=ndays, rule="主力占比≥7% 当日收盘买入")
json.dump(out, open(B + "/exit.json", "w"), ensure_ascii=False)
print(json.dumps(out, ensure_ascii=False))
