# -*- coding: utf-8 -*-
"""603288 海天味业 · 单股量化标准（22 块）"""
import json, math, gzip, os

B = "/root/tmp/603288"

rows = []
with gzip.open("/root/quant/data/all_daily_bs/603288.sh.csv.gz", "rt") as f:
    h = f.readline().strip().split(",")
    for l in f:
        v = l.strip().split(",")
        def fl_(x):
            try: return float(x)
            except: return 0.0
        rows.append(dict(d=v[0], o=fl_(v[2]), h=fl_(v[3]), l=fl_(v[4]), c=fl_(v[5]),
                         pc=fl_(v[6]), v=fl_(v[7]), amt=fl_(v[8]), turn=fl_(v[9]),
                         pct=fl_(v[11]), st=v[10]))
rows = [r for r in rows if r["st"] == "1"]
if rows[-1]["d"] != "2026-12-18":
    today_bar = dict(d="2026-12-18", o=12.38, h=12.39, l=11.62, c=12.39, pc=11.26, v=47711600, amt=582370000.0, turn=24.96, pct=10.04, st="1")
    rows.append(today_bar)
K = {r["d"]: r for r in rows}; kd = [r["d"] for r in rows]
last = kd[-1]; lastr = K[last]

def rets(D):
    ds = sorted(D)
    return {ds[i]: D[ds[i]]["c"]/D[ds[i-1]]["c"]-1 for i in range(1, len(ds))}
R = rets(K)

def std(xs):
    n = len(xs); m = sum(xs)/n
    return math.sqrt(sum((x-m)**2 for x in xs)/(n-1)) if n > 1 else 0.0
def corr(xs, ys):
    n = len(xs); mx = sum(xs)/n; my = sum(ys)/n
    sx = math.sqrt(sum((x-mx)**2 for x in xs)); sy = math.sqrt(sum((y-my)**2 for y in ys))
    return sum((x-mx)*(y-my) for x, y in zip(xs, ys))/(sx*sy) if sx*sy else 0.0
def tstat(v):
    n = len(v)
    if n < 2: return dict(n=n, avg=None, t=None, win=None)
    m = sum(v)/n; sd = std(v)
    return dict(n=n, avg=round(m*100, 2), t=round(m/(sd/math.sqrt(n)), 2) if sd else None,
                win=round(sum(1 for x in v if x > 0)/n*100))
def stats(v):
    n = len(v); sv = sorted(v)
    return dict(n=n, avg=round(sum(v)/n, 2), med=round(sv[n//2], 2),
                p10=round(sv[int(n*0.1)], 2), p90=round(sv[int(n*0.9)], 2),
                pos=round(sum(1 for x in v if x > 0)/n*100))

c = lastr["c"]
def ma(n):
    return round(sum(K[d]["c"] for d in kd[-n:])/n, 2) if len(kd) >= n else None
hi52 = max(K[d]["h"] for d in kd[-250:]); lo52 = min(K[d]["l"] for d in kd[-250:])
r20 = [R[d] for d in kd[-20:]]; r60 = [R[d] for d in kd[-60:]]
peak = 0; mdd = 0
for d in kd[-60:]:
    peak = max(peak, K[d]["h"]); mdd = min(mdd, K[d]["c"]/peak - 1)
amps = [(K[d]["h"]-K[d]["l"])/K[kd[kd.index(d)-1]]["c"] for d in kd[-60:] if kd.index(d) > 0]
gaps = {kd[i]: K[kd[i]]["o"]/K[kd[i-1]]["c"]-1 for i in range(1, len(kd))}
gaps60 = [gaps[d] for d in kd[-60:]]
kpi = dict(last=last, close=round(c, 2), open=lastr["o"], pct=round((c/K[kd[-2]]["c"]-1)*100, 2),
           ret20=round((c/K[kd[-21]]["c"]-1)*100, 2), ret60=round((c/K[kd[-61]]["c"]-1)*100, 2),
           ret250=round((c/K[kd[-251]]["c"]-1)*100, 2),
           hi52=round(hi52, 2), lo52=round(lo52, 2), dd_hi=round((c/hi52-1)*100, 2),
           ma5=ma(5), ma10=ma(10), ma20=ma(20), ma60=ma(60), ma120=ma(120), ma250=ma(250),
           vol20=round(std(r20)*math.sqrt(252)*100, 1), vol60=round(std(r60)*math.sqrt(252)*100, 1),
           mdd60=round(mdd*100, 2), amp_med=round(sorted(amps)[len(amps)//2]*100, 2),
           amp_last=round(amps[-1]*100, 2), gap_last=round(gaps[last]*100, 2),
           amt_last=round(lastr["amt"]/1e8, 1), turn_last=round(lastr["turn"], 2),
           n=len(kd), start=kd[0])

PEERS = [("sh603027", "千禾味业"), ("sh600872", "中炬高新"), ("sz002507", "涪陵榨菜"), ("sh600305", "恒顺醋业"),
         ("sh603345", "安井食品"), ("sz002557", "洽洽食品"), ("sz002568", "百润股份"), ("sh605337", "李子园"),
         ("sh603517", "绝味食品"), ("sh603719", "良品铺子"), ("sz300783", "三只松鼠"), ("sh605499", "东鹏饮料"),
         ("sh600887", "伊利股份"), ("sh600298", "安琪酵母"), ("sh600519", "贵州茅台"), ("sz000858", "五粮液"),
         ("sz000568", "泸州老窖"), ("sh600809", "山西汾酒"), ("sz002304", "洋河股份"), ("sz000895", "双汇发展"),
         ("sh600132", "重庆啤酒"), ("sh603369", "今世缘"), ("sz000596", "古井贡酒"), ("sh600779", "水井坊"),
         ("sh515170", "食品饮料ETF"), ("sz159928", "消费ETF"), ("sh510300", "沪深300ETF"), ("sh000001", "上证指数")]
PK = {}; PR = {}
for code, nm in PEERS:
    arr = json.load(open(B + "/k_%s.json" % code))
    D = {x["day"]: dict(o=float(x["open"]), h=float(x["high"]), l=float(x["low"]), c=float(x["close"]), v=float(x["volume"])) for x in arr}
    PK[code] = D; PR[code] = rets(D)
peer_rows = []
for code, nm in PEERS:
    common = sorted(set(R) & set(PR[code]))[-250:]
    xs = [R[d] for d in common]; ys = [PR[code][d] for d in common]
    mx = sum(xs)/len(xs); my = sum(ys)/len(ys)
    beta = sum((x-mx)*(y-my) for x, y in zip(xs, ys))/sum((x-mx)**2 for x in xs)
    rs = (K[last]["c"]/K[common[0]]["c"])/(PK[code][common[-1]]["c"]/PK[code][common[0]]["c"]) - 1
    peer_rows.append(dict(code=code, name=nm, corr250=round(corr(xs, ys), 3),
                          corr60=round(corr(xs[-60:], ys[-60:]), 3), beta=round(beta, 2),
                          rs250=round(rs*100, 1)))
peer_rows.sort(key=lambda x: -x["corr250"])
q = json.load(open("/root/tmp/qqq/qqq_oq.json"))
qk = q["data"]["usQQQ.OQ"].get("qfqday") or q["data"]["usQQQ.OQ"]["day"]
QR = {qk[i][0]: float(qk[i][2])/float(qk[i-1][2])-1 for i in range(1, len(qk))}
heat = []
for r in peer_rows:
    code = r["code"]
    common = sorted(set(R) & set(PR[code]))[-500:]
    same = corr([R[d] for d in common], [PR[code][d] for d in common])
    pairs = [(common[i], common[i+1]) for i in range(len(common)-1)]
    nxt = corr([PR[code][a] for a, b in pairs], [R[b] for a, b in pairs])
    heat.append(dict(code=code, name=r["name"], same=round(same, 3), next=round(nxt, 3)))
common = sorted(set(R) & set(QR))[-500:]
heat.append(dict(code="QQQ", name="QQQ", same=round(corr([R[d] for d in common], [QR[d] for d in common]), 3),
                 next=round(corr([QR[a] for a in common[:-1]], [R[b] for b in common[1:]]), 3)))
heat.sort(key=lambda x: -x["same"])

nd = kd[-250:]
norm = {"d": nd, "self": [round(K[d]["c"]/K[nd[0]]["c"], 3) for d in nd]}
for code in ("sh600872", "sz002507", "sh603345", "sh515170"):
    norm[code] = [round(PK[code][d]["c"]/PK[code][nd[0]]["c"], 3) if d in PK[code] else None for d in nd]

roll = {}
for code in ("sh600872", "sz002507", "sh603345", "sh515170"):
    common = sorted(set(R) & set(PR[code]))[-560:]
    vals = []
    for i in range(60, len(common)):
        a = common[i-60:i]
        vals.append(round(corr([R[x] for x in a], [PR[code][x] for x in a]), 3))
    roll[code] = dict(d=[common[i] for i in range(60, len(common))], v=vals)
common = sorted(set(R) & set(QR))[-560:]
qv = []
for i in range(60, len(common)):
    a = common[i-60:i]
    qv.append(round(corr([R[x] for x in a], [QR[x] for x in a]), 3))
roll["QQQ"] = dict(d=[common[i] for i in range(60, len(common))], v=qv)

def lagcc(target):
    common = sorted(set(R) & set(target))[-800:]
    a = [R[d] for d in common]; b = [target[d] for d in common]
    out = {}
    for lag in range(-5, 6):
        xs, ys = [], []
        for i in range(len(common)):
            j = i + lag
            if 0 <= j < len(common): xs.append(a[i]); ys.append(b[j])
        out[lag] = round(corr(xs, ys), 3)
    return out
lag = {"QQQ": lagcc(QR), "中炬高新": lagcc(PR["sh600872"]), "涪陵榨菜": lagcc(PR["sz002507"]),
       "食品饮料ETF": lagcc(PR["sh515170"]), "沪深300ETF": lagcc(PR["sh510300"])}

S = json.load(open(B + "/mf.json"))
S = [x for x in S if float(x.get("trade") or 0) > 0 and x.get("ratioamount") not in (None, "", "0")]
S.sort(key=lambda x: x["opendate"])
fl = []
for x in S:
    d = x["opendate"]
    if d not in K: continue
    r = K[d]
    fl.append(dict(d=d, ratio=round(float(x["ratioamount"]), 4), net=round(float(x["netamount"])/1e8, 2),
                   intra=round((r["c"]/r["o"]-1)*100, 2), gap=round((r["o"]/r["pc"]-1)*100, 2),
                   pct=round((r["c"]/r["pc"]-1)*100, 2)))
ho = sorted([x for x in fl if x["gap"] > 0.3], key=lambda x: x["ratio"])
quint = []
if len(ho) >= 50:
    k = len(ho)//5
    for i in range(5):
        seg = ho[i*k:(i+1)*k] if i < 4 else ho[4*k:]
        quint.append(dict(q=i+1, lo=round(seg[0]["ratio"]*100, 1), hi=round(seg[-1]["ratio"]*100, 1),
                          n=len(seg), intra=round(sum(x["intra"] for x in seg)/len(seg), 2),
                          win=round(sum(1 for x in seg if x["intra"] > 0)/len(seg)*100)))
c_ratio = corr([x["ratio"] for x in fl], [x["intra"] for x in fl])
c_ratio_ho = corr([x["ratio"] for x in ho], [x["intra"] for x in ho]) if len(ho) > 10 else None
sig_hi = [x for x in fl if x["ratio"] >= 0.07]
sig_lo = [x for x in fl if x["ratio"] <= -0.07]

def next_k(d):
    i = kd.index(d) if d in K else -1
    return kd[i+1] if 0 <= i < len(kd)-1 else None
def fwd(d):
    n = next_k(d)
    if not n: return None
    r = K[n]; i = kd.index(n)
    out = dict(gap=(r["o"]/r["pc"]-1)*100, intra=(r["c"]/r["o"]-1)*100, full=(r["c"]/r["pc"]-1)*100)
    if i+1 < len(kd): out["n2o"] = (K[kd[i+1]]["o"]/r["o"]-1)*100
    if i+4 < len(kd): out["h5"] = (K[kd[i+4]]["c"]/r["o"]-1)*100
    return out
def agg(sig):
    outs = [fwd(x["d"]) for x in sig]; outs = [o for o in outs if o]
    def col(k):
        return [o[k] for o in outs if k in o]
    return dict(n=len(sig), gap=tstat([v/100 for v in col("gap")]), intra=tstat([v/100 for v in col("intra")]),
                full=tstat([v/100 for v in col("full")]), next_open=tstat([v/100 for v in col("n2o")]),
                hold5=tstat([v/100 for v in col("h5")]))
rt_hi = sig_hi
rt_oc = tstat([x["intra"]/100 for x in rt_hi])
rt = dict(sig=len(rt_hi), oc=rt_oc, next_open=agg(rt_hi)["next_open"])
bt_flow_hi = agg(rt_hi); bt_flow_lo = agg(sig_lo)

big = []
for i in range(1, len(kd)):
    r = K[kd[i]]
    if r["pct"] >= 4.0:
        d = kd[i]
        qprev = None
        qp = [x for x in sorted(QR) if x < d]
        if qp: qprev = round(QR[qp[-1]]*100, 2)
        flr = next((x["ratio"] for x in fl if x["d"] == d), None)
        big.append(dict(d=d, pct=round(r["pct"], 2), qqq_prev=qprev,
                        ratio=round(flr*100, 1) if flr is not None else None,
                        gap=round((r["o"]/r["pc"]-1)*100, 2)))

def pack(vals): return dict(vals=[round(x, 2) for x in vals], st=stats(vals))
outs_hi = [o for o in (fwd(x["d"]) for x in sig_hi) if o]
outs_lo = [o for o in (fwd(x["d"]) for x in sig_lo) if o]
dist = dict(
    up_gap=pack([o["gap"] for o in outs_hi]), up_intra=pack([o["intra"] for o in outs_hi]),
    up_fn=pack([o["full"] for o in outs_hi]),
    dn_gap=pack([o["gap"] for o in outs_lo]), dn_intra=pack([o["intra"] for o in outs_lo]),
    dn_fn=pack([o["full"] for o in outs_lo]),
    rup_intra=pack([x["intra"] for x in rt_hi]),
    ho_pos=pack([x["intra"] for x in ho if x["ratio"] > 0]),
    ho_neg=pack([x["intra"] for x in ho if x["ratio"] <= 0]),
    all_ret=pack([r["pct"] for r in rows[-800:]]),
)
ffsc = sorted([[round(x["ratio"]*100, 1), x["intra"]] for x in ho], key=lambda x: x[0])
step = max(1, len(ffsc)//600); ffsc = ffsc[::step]

def strat_ma(n, samp=250):
    i0 = len(kd)-samp; nav = 1.0; pos = 0; trades = 0
    for i in range(i0+n, len(kd)):
        prev = kd[i-1]
        ma_n_prev = sum(K[kd[j]]["c"] for j in range(i-n, i))/n
        newpos = 1 if K[prev]["c"] > ma_n_prev else 0
        if newpos != pos:
            trades += 1; nav *= (1-0.0015); pos = newpos
        if pos: nav *= K[kd[i]]["c"]/K[prev]["c"]
    return dict(nav=round(nav, 2), bh=round(K[kd[-1]]["c"]/K[kd[i0]]["c"], 2), trades=trades)
ma20s = strat_ma(20); ma60s = strat_ma(60)

t_touch = 0; t_days = 0; t_sum = []
for i in range(len(kd)-120, len(kd)):
    d = kd[i]; pv = K[kd[i-1]]["c"]; r = K[d]
    t_days += 1
    lim = min(r["o"], pv)*0.985
    if r["l"] <= lim:
        t_touch += 1; t_sum.append(r["c"]/lim - 1)
intra_all = [(K[d]["c"]/K[d]["o"]-1)*100 for d in kd[-120:]]
t_stats = dict(days=t_days, touch=t_touch, touch_rate=round(t_touch/t_days*100, 1),
               avg=round(sum(t_sum)/len(t_sum)*100, 2) if t_sum else None,
               win=round(sum(1 for x in t_sum if x > 0)/len(t_sum)*100) if t_sum else None)
intra_stats = dict(avg=round(sum(intra_all)/len(intra_all), 2),
                   win=round(sum(1 for x in intra_all if x > 0)/len(intra_all)*100), n=len(intra_all))
gap_up = sum(1 for g in gaps60 if g > 0.003); gap_dn = sum(1 for g in gaps60 if g < -0.003)

holders = json.load(open(B + "/holders.json"))
hrows = [dict(name=x["HOLDER_NAME"], pct=round(x["FREE_HOLDNUM_RATIO"], 2), chg=x.get("HOLD_NUM_CHANGE"),
              rank=x.get("HOLDER_RANK"), typ=x.get("HOLDER_TYPE") or "") for x in holders[:10]]
hdate = holders[0]["END_DATE"][:10]
hn = json.load(open(B + "/holder_num.json"))[0]
org = [x for x in json.load(open(B + "/org.json")) if x.get("ORG_TYPE_NAME") in ("基金", "QFII", "券商")]
bl = json.load(open(B + "/block.json"))
pl = json.load(open(B + "/pledge.json"))
pr = json.load(open(B + "/predict.json"))
jm = json.load(open(B + "/jmas.json"))[0]
lhb = json.load(open(B + "/lhb.json"))
fin = {}
for f in ("2026-09-30.csv.gz", "2026-06-30.csv.gz", "2025-12-31.csv.gz", "2025-09-30.csv.gz"):
    p = "/root/quant/data/fin/" + f
    if not os.path.exists(p): continue
    with gzip.open(p, "rt") as fh:
        hh = fh.readline().strip().split(",")
        for line in fh:
            if line.startswith("603288,"):
                rec = dict(zip(hh, line.strip().split(",")))
                fin[f[:10]] = dict(roe=rec.get("WEIGHTAVG_ROE"), net=rec.get("PARENT_NETPROFIT"),
                                   rev=rec.get("TOTAL_OPERATE_INCOME"), eps=rec.get("BASIC_EPS"),
                                   notice=(rec.get("NOTICE_DATE") or "")[:10])
                break
rz = json.load(open(B + "/rzrq.json"))
rz0 = rz[0] if rz else None
ext = dict(
    holder_num=dict(date=hn["END_DATE"][:10], num=hn["HOLDER_NUM"], pre=hn["PRE_HOLDER_NUM"],
                    chg=round(hn["HOLDER_NUM_RATIO"], 1), pre_date=hn["PRE_END_DATE"][:10],
                    avg=round(hn["AVG_HOLD_NUM"], 0)),
    org=[dict(date=x["REPORT_DATE"][:10], type=x["ORG_TYPE_NAME"], n=x["HOULD_NUM"],
              shares=round(x["TOTAL_SHARES"]/1e4, 1), free_pct=round(x["FREESHARES_RATIO"], 2),
              chg=x.get("HOLDCHA"), chg_num=round((x.get("HOLDCHA_NUM") or 0)/1e4, 1)) for x in org[:6]],
    rz=dict(date=rz0["DATE"][:10], rzye=round(rz0["RZYE"]/1e8, 2), rzyezb=round(rz0["RZYEZB"], 2),
            rzmre=round(rz0["RZMRE"]/1e8, 2), rqye=round(rz0["RQYE"]/1e8, 2)) if rz0 else None,
    block=[dict(date=x["TRADE_DATE"][:10], price=x["DEAL_PRICE"], prem=round(x["PREMIUM_RATIO"]*100, 2),
                amt=round(x["DEAL_AMT"]/1e4, 0), buyer=(x["BUYER_NAME"] or "")[:16],
                seller=(x["SELLER_NAME"] or "")[:16]) for x in bl[:5]],
    pledge_last=[dict(date=x["TRADE_DATE"][:10], ratio=x["PLEDGE_RATIO"], bal=round(x.get("REPURCHASE_BALANCE") or 0, 1)) for x in pl[:1]],
    predict=[dict(report=x["REPORT_DATE"][:10], notice=x["NOTICE_DATE"][:10], type=x.get("PREDICT_TYPE", ""),
                  lo=round(x["PREDICT_AMT_LOWER"]/1e8, 2) if x["PREDICT_AMT_LOWER"] > 1e6 else x["PREDICT_AMT_LOWER"],
                  hi=round(x["PREDICT_AMT_UPPER"]/1e8, 2) if x["PREDICT_AMT_UPPER"] > 1e6 else x["PREDICT_AMT_UPPER"],
                  txt=(x.get("PREDICT_CONTENT") or "")[:80]) for x in pr[:2]],
    pe=round(jm.get("PE_DYNAMIC") or 0, 1), super_in=round(jm.get("SUPERDEAL_INFLOW", 0)/1e8, 2),
    super_out=round(jm.get("SUPERDEAL_OUTFLOW", 0)/1e8, 2), prime_in=round(jm.get("PRIME_INFLOW", 0)/1e8, 2),
    org_part=jm.get("ORG_PARTICIPATE"), prime_cost=round(jm.get("PRIME_COST") or 0, 2),
    lhb=dict(times=lhb.get("times"), inst_net=round((lhb.get("inst_net") or 0)/1e8, 2),
             hot_net=round((lhb.get("hot_net") or 0)/1e4, 0), leader=lhb.get("leader"),
             list=[dict(date=x["date"], pct=x["pct"], net=round(x["net"]/1e8, 2), explain=x["explain"]) for x in lhb.get("list", [])],
             seats=[dict(date=x["date"], nick=x["nick"], dept=x["dept"], net=round(x["net"]/1e4, 0)) for x in lhb.get("seats", [])]),
)

vars_ = [
    dict(name="ratioamount(主力占比)", src="新浪 MoneyFlow", n=len(fl), res="corr(占比,开盘→收)=%.3f" % round(c_ratio, 3),
         t=round(c_ratio*math.sqrt(len(fl)), 2), verdict="filter", note=""),
    dict(name="高开+主力占比", src="新浪+baostock", n=len(ho),
         res=("高开日占比五分位 Q1 %.2f%% → Q5 %.2f%%" % (quint[0]['intra'], quint[-1]['intra'])) if quint else "样本少",
         t=round(c_ratio_ho*math.sqrt(len(ho)), 2) if c_ratio_ho is not None else None, verdict="filter", note=""),
    dict(name="主力占比≥7%", src="新浪", n=len(rt_hi), res="当日开→收 %s%%（胜 %s%%）" % (rt_oc['avg'], rt_oc['win']),
         t=rt_oc["t"], verdict="filter", note="信号当日同向"),
    dict(name="同类相关性", src="新浪K", n=250,
         res="%s %.3f / %s %.3f" % (peer_rows[0]['name'], peer_rows[0]['corr250'], peer_rows[1]['name'], peer_rows[1]['corr250']),
         t=None, verdict="filter", note="28 只调味品/食饮同类"),
    dict(name="MA20 择时(250日)", src="baostock", n=250,
         res="策略 %sx vs 持有 %sx（%d笔）" % (ma20s['nav'], ma20s['bh'], ma20s['trades']), t=None,
         verdict="dead", note="无 t，样本单边"),
    dict(name="MA60 择时(250日)", src="baostock", n=250,
         res="策略 %sx vs 持有 %sx（%d笔）" % (ma60s['nav'], ma60s['bh'], ma60s['trades']), t=None,
         verdict="dead", note="无 t"),
    dict(name="日内T(-1.5%挂单)", src="baostock 120日", n=t_stats["days"],
         res="触发率 %s%% 均 %s%% 胜 %s%%" % (t_stats['touch_rate'], t_stats['avg'], t_stats['win']), t=None, verdict="dead",
         note="触发后收盘表现"),
    dict(name="财务Q3 ROE", src="东财 fin csv", n=1,
         res="ROE %s%% 净利 %s 亿" % (fin.get('2026-09-30', {}).get('roe', '—'), round(float(fin.get('2026-09-30', {}).get('net', 0))/1e8, 2)),
         t=None, verdict="note", note="排雷层"),
]

kline = [[d, K[d]["o"], K[d]["c"], K[d]["h"], K[d]["l"], round(K[d]["v"]/1e4, 1)] for d in kd[-260:]]
fl60 = fl[-60:]

t_intra = (lastr["c"]/lastr["o"]-1)*100
t_gap = (lastr["o"]/lastr["pc"]-1)*100
today = dict(d=last, o=lastr["o"], h=lastr["h"], l=lastr["l"], c=lastr["c"], pc=lastr["pc"],
             gap=round(t_gap, 2), intra=round(t_intra, 2), pct=round(lastr["pct"], 2),
             high_ret=round((lastr["h"]/lastr["pc"]-1)*100, 2),
             from_high=round((lastr["c"]/lastr["h"]-1)*100, 2),
             amount_yi=round(lastr["amt"]/1e8, 1), turnover=round(lastr["turn"], 2),
             amp=round((lastr["h"]-lastr["l"])/lastr["pc"]*100, 2))

OUT = dict(kpi=kpi, peer=peer_rows, heat=heat, norm=norm, roll=roll, lag=lag, fl=fl60, quint=quint,
           corr_ratio=round(c_ratio, 3), corr_ratio_ho=round(c_ratio_ho, 3) if c_ratio_ho is not None else None,
           rt=rt, bt=dict(flow_hi=bt_flow_hi, flow_lo=bt_flow_lo), big=big, dist=dist, ffsc=ffsc,
           ma20s=ma20s, ma60s=ma60s, t_stats=t_stats, intra_stats=intra_stats, gap_up=gap_up, gap_dn=gap_dn,
           holders=hrows, hdate=hdate, fin=fin, ext=ext, vars=vars_, kline=kline, today=today,
           fl_range=[fl[0]["d"], fl[-1]["d"]])
json.dump(OUT, open(B + "/data.json", "w"), ensure_ascii=False)
print("kpi", json.dumps(kpi, ensure_ascii=False))
print("peer", json.dumps(peer_rows[:6], ensure_ascii=False))
print("heat", heat[:4], heat[-1])
print("quint", quint)
print("corr", OUT["corr_ratio"], OUT["corr_ratio_ho"], "rt", json.dumps(rt, ensure_ascii=False))
print("bt hi", json.dumps(bt_flow_hi, ensure_ascii=False)); print("bt lo", json.dumps(bt_flow_lo, ensure_ascii=False))
print("big", len(big), "qqq>=3", sum(1 for x in big if (x["qqq_prev"] or 0) >= 3), "ratio>=7", sum(1 for x in big if (x["ratio"] or 0) >= 7))
print("dist up_gap", dist["up_gap"]["st"], "up_intra", dist["up_intra"]["st"])
print("dist dn_gap", dist["dn_gap"]["st"], "dn_intra", dist["dn_intra"]["st"])
print("t", t_stats, intra_stats, "ma", ma20s, ma60s)
print("today", today)
print("lag QQQ", lag["QQQ"])
print("roll last", {k: v["v"][-1] for k, v in roll.items()})
print("ext", json.dumps(ext, ensure_ascii=False)[:1200])
