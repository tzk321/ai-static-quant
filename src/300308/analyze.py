# -*- coding: utf-8 -*-
"""300308 中际旭创 · 单股量化标准 v1 · 数据层 + 六层"""
import json, math, gzip, os

BASE = "/root/tmp/300308"

def load_k(fn, code):
    d = json.load(open(os.path.join(BASE, fn)))["data"][code]
    k = d.get("qfqday") or d.get("day")
    return {r[0]: [float(x) for x in r[1:6]] for r in k}  # date -> [o,c,h,l,v]

K = load_k("k.json", "sz300308")
ks = sorted(K)
def rets(d, n=1):
    out = {}
    for i in range(n, len(d)):
        a, b = ks[i-n] if False else None, None
    return out
# daily return series
kr = {ks[i]: K[ks[i]][1]/K[ks[i-1]][1]-1 for i in range(1, len(ks))}
# 成交额 proxy = volume(手)*100*close
def amt(d):
    o,c,h,l,v = K[d]
    return v*100*c/1e8  # 亿

last = ks[-1]
lastc = K[last][1]
lasto = K[last][0]
lastp = K[ks[-2]][1]

def ma(n, d=last):
    i = ks.index(d)
    if i < n-1: return None
    return sum(K[ks[j]][1] for j in range(i-n+1, i+1))/n

def std(xs):
    m = sum(xs)/len(xs)
    return math.sqrt(sum((x-m)**2 for x in xs)/(len(xs)-1)) if len(xs)>1 else 0

def corr(xs, ys):
    n=len(xs); mx=sum(xs)/n; my=sum(ys)/n
    sx=math.sqrt(sum((x-mx)**2 for x in xs)); sy=math.sqrt(sum((y-my)**2 for y in ys))
    return sum((x-mx)*(y-my) for x,y in zip(xs,ys))/(sx*sy) if sx*sy else 0.0

# ---- KPI ----
c20 = K[ks[-21]][1]
c60 = K[ks[-61]][1]
c250 = K[ks[-251]][1] if len(ks)>251 else K[ks[0]][1]
hi52 = max(K[d][2] for d in ks[-250:]); lo52 = min(K[d][3] for d in ks[-250:])
r20 = [kr[d] for d in ks[-20:]]
r60 = [kr[d] for d in ks[-60:]]
vol20 = std(r20)*math.sqrt(252)*100
vol60 = std(r60)*math.sqrt(252)*100
# 最大回撤 60日
peak = 0; mdd = 0
for d in ks[-60:]:
    peak = max(peak, K[d][2] if K[d][2] else K[d][1])
    dd = K[d][1]/peak - 1
    mdd = min(mdd, dd)
# 振幅
amps = [(K[d][2]-K[d][3])/K[ks[ks.index(d)-1]][1] for d in ks[-60:] if ks.index(d)>0]
# 缺口
gaps = {ks[i]: K[ks[i]][0]/K[ks[i-1]][1]-1 for i in range(1, len(ks))}
gaps60 = [gaps[d] for d in ks[-60:]]
# 分位
def pct_of_last(xs, v):
    return sum(1 for x in xs if x <= v)/len(xs)*100 if xs else 0
amp_med = sorted(amps)[len(amps)//2]
amts = [amt(d) for d in ks[-60:]]

kpi = dict(last=last, close=round(lastc,2), open=round(lasto,2), pct=round((lastc/lastp-1)*100,2),
           ret20=round((lastc/c20-1)*100,2), ret60=round((lastc/c60-1)*100,2), ret250=round((lastc/c250-1)*100,2),
           hi52=round(hi52,2), lo52=round(lo52,2), dd_hi=round((lastc/hi52-1)*100,2),
           ma5=round(ma(5),2), ma10=round(ma(10),2), ma20=round(ma(20),2), ma60=round(ma(60),2),
           ma120=round(ma(120),2), ma250=round(ma(250),2),
           vol20=round(vol20,1), vol60=round(vol60,1), mdd60=round(mdd*100,2),
           amp_med=round(amp_med*100,2), amp_last=round(amps[-1]*100,2),
           gap_last=round(gaps[last]*100,2), amt_last=round(amts[-1],1), amt_med=round(sorted(amts)[len(amts)//2],1),
           n=len(ks), start=ks[0])

# ---- 同类相关 ----
PEERS = {"sz399006": "创业板指", "sh515880": "通信ETF 515880", "sz300502": "新易盛 300502",
         "sz002475": "立讯精密 002475", "sz300394": "天孚通信 300394"}
peer_k = {"sz300308": K}
for c in PEERS:
    peer_k[c] = load_k("k_%s.json" % c, c)
def rseries(D):
    ds = sorted(D)
    return ds, {ds[i]: D[ds[i]][1]/D[ds[i-1]][1]-1 for i in range(1, len(ds))}
peer_rows = []
for c, nm in PEERS.items():
    D = peer_k[c]; ds, R = rseries(D)
    common = sorted(set(kr) & set(R))[-250:]
    xs = [kr[d] for d in common]; ys = [R[d] for d in common]
    # 60日滚动相关最后值
    c60v = corr(xs[-60:], ys[-60:])
    c250v = corr(xs, ys)
    # beta
    bx = sum((x-sum(xs)/len(xs))*0 for x in xs)
    mx=sum(xs)/len(xs); my=sum(ys)/len(ys)
    beta = sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs)
    # 相对强弱 250日
    rs = (K[last][1]/K[common[0]][1]) / (D[common[-1]][1]/D[common[0]][1]) - 1
    peer_rows.append(dict(code=c, name=nm, corr250=round(c250v,3), corr60=round(c60v,3),
                          beta=round(beta,2), rs250=round(rs*100,1)))
peer_rows.sort(key=lambda x: -x["corr250"])

# 归一化 250 日
norm_d = [d for d in ks[-250:]]
norm = {"d": norm_d,
        "self": [round(K[d][1]/K[norm_d[0]][1], 3) for d in norm_d]}
for c in PEERS:
    D = peer_k[c]
    norm[c] = [round(D[d][1]/D[norm_d[0]][1], 3) if d in D else None for d in norm_d]

# ---- 主力资金 ----
S = json.load(open(os.path.join(BASE, "sina.json")))
S = sorted([x for x in S if float(x.get("trade") or 0) > 0 and x.get("ratioamount") not in (None, "", "0")],
           key=lambda x: x["opendate"])
fl = []
for x in S:
    d = x["opendate"]
    if d not in gaps: continue
    fl.append(dict(d=d, ratio=round(float(x["ratioamount"]),4), net=round(float(x["netamount"])/1e8,2),
                   intra=round((K[d][1]/K[d][0]-1)*100,2) if d in K else None,
                   gap=round(gaps[d]*100,2), turnover=round(float(x["turnover"])/1e4,2)))
# 分五档（全样本 高开日 gap>0.3）
ho = sorted([x for x in fl if x["gap"] > 0.3 and x["intra"] is not None], key=lambda x: x["ratio"])
quint = []
if len(ho) >= 50:
    k = len(ho)//5
    for i in range(5):
        seg = ho[i*k:(i+1)*k] if i < 4 else ho[4*k:]
        quint.append(dict(q=i+1, lo=round(seg[0]["ratio"]*100,1), hi=round(seg[-1]["ratio"]*100,1), n=len(seg),
                          intra=round(sum(x["intra"] for x in seg)/len(seg),2),
                          win=round(sum(1 for x in seg if x["intra"]>0)/len(seg)*100)))
c_ratio = corr([x["ratio"] for x in fl], [x["intra"] for x in fl]) if len(fl)>10 else None
c_ratio_ho = corr([x["ratio"] for x in ho], [x["intra"] for x in ho]) if len(ho)>10 else None

# 主力占比信号回测：ratio>=0.07 当日 与 次日
def bt_ratio(thr=0.07):
    sig = [x for x in fl if x["ratio"] >= thr]
    oc = [x["intra"]/100 for x in sig if x["intra"] is not None]
    ns = []
    for x in sig:
        i = ks.index(x["d"])
        if i+1 < len(ks):
            ns.append(K[ks[i+1]][1]/K[ks[i+1]][0]-1)
    def st(v):
        if len(v)<2: return dict(n=len(v), avg=round(sum(v)/len(v)*100,2) if v else None)
        avg=sum(v)/len(v); sd=std(v); t=avg/(sd/math.sqrt(len(v))) if sd else 0
        return dict(n=len(v), avg=round(avg*100,2), win=round(sum(1 for x in v if x>0)/len(v)*100),
                    t=round(t,2))
    return dict(sig=len(sig), oc=st(oc), next_open=st(ns))
rt = bt_ratio(0.07)
rt_neg = bt_ratio(-0.07)

# ---- 做T层 ----
# 假设：日内只做底仓 T，-1.5% 挂单买入（保守法），收盘同价卖
t_touch = 0; t_days = 0; t_sum = []
for i in range(len(ks)-120, len(ks)):
    d = ks[i]; pv = K[ks[i-1]][1]; o,c,h,l,v = K[d]
    t_days += 1
    lim = min(o, pv) * 0.985  # -1.5% from min(open, prev close)
    if l <= lim:
        t_touch += 1
        t_sum.append(K[d][1]/lim - 1)  # 收盘卖出 vs 挂单价
t_stats = dict(days=t_days, touch=t_touch, touch_rate=round(t_touch/t_days*100,1),
               avg=round(sum(t_sum)/len(t_sum)*100,2) if t_sum else None,
               win=round(sum(1 for x in t_sum if x>0)/len(t_sum)*100) if t_sum else None)
# 平均日内 开盘→收盘
intra_all = [(K[ks[i]][1]/K[ks[i]][0]-1)*100 for i in range(len(ks)-120, len(ks))]
intra_stats = dict(avg=round(sum(intra_all)/len(intra_all),2),
                   win=round(sum(1 for x in intra_all if x>0)/len(intra_all)*100),
                   pos=round(sum(1 for x in intra_all if x>0),0), n=len(intra_all))
# 开盘缺口分布 60 日
gap_up = sum(1 for g in gaps60 if g>0.003); gap_dn = sum(1 for g in gaps60 if g<-0.003)

# ---- 回测：均线择时 vs 买入持有 ----
def strat_ma_wait(n=20, samp=250):
    # 收盘站上 MA_n 买入，跌破卖出（次日开盘换，0.15% 单边）
    i0 = len(ks)-samp
    nav = 1.0; pos = 0; trades = 0
    for i in range(i0+max(n,1), len(ks)):
        d = ks[i]; prev = ks[i-1]
        ma_n = sum(K[ks[j]][1] for j in range(i-n+1, i+1))/n
        ma_n_prev = sum(K[ks[j]][1] for j in range(i-n, i))/n
        sig = 1 if K[prev][1] > ma_n_prev else 0
        newpos = sig
        if newpos != pos:
            trades += 1
            nav *= (1 - 0.0015 if newpos else 1 - 0.0015)
            pos = newpos
        if pos:
            nav *= K[d][1]/K[prev][1]
    bh = K[last][1]/K[ks[i0]][1]
    return dict(nav=round(nav,2), bh=round(bh,2), trades=trades)
ma20s = strat_ma_wait(20, 250)
ma60s = strat_ma_wait(60, 250)

# ---- 筹码 / 股东 ----
H = json.load(open(os.path.join(BASE, "holders.json")))
rows = (H.get("result") or {}).get("data") or []
if rows:
    top = rows[:10]
    holders = [dict(name=x["HOLDER_NAME"], pct=round(x["FREE_HOLDNUM_RATIO"],2),
                    chg=x.get("HOLD_NUM_CHANGE"), rank=x.get("HOLDER_RANK"),
                    typ=x.get("HOLDER_TYPE") or "") for x in top]
    hdate = rows[0]["END_DATE"][:10]
    hholders = holders
else:
    hdate = None; hholders = []

# ---- 财务 ----
fin = {}
for f in ("2026-09-30.csv.gz", "2026-06-30.csv.gz", "2025-12-31.csv.gz", "2025-09-30.csv.gz"):
    p = "/root/quant/data/fin/" + f
    if not os.path.exists(p): continue
    with gzip.open(p, "rt") as fh:
        head = fh.readline().strip().split(",")
        for line in fh:
            if line.startswith("300308,"):
                vals = line.strip().split(",")
                rec = dict(zip(head, vals))
                fin[f[:10]] = dict(roe=rec.get("WEIGHTAVG_ROE"), net=rec.get("PARENT_NETPROFIT"),
                                   rev=rec.get("TOTAL_OPERATE_INCOME"), eps=rec.get("BASIC_EPS"),
                                   bps=rec.get("BPS"), notice=(rec.get("NOTICE_DATE") or "")[:10],
                                   name=rec.get("SECURITY_NAME_ABBR"))
                break

# kline 250
kline = [[d, round(K[d][0],2), round(K[d][1],2), round(K[d][2],2), round(K[d][3],2), round(K[d][4],1)] for d in ks[-260:]]
# 主力占比 最近 60 条
fl60 = fl[-60:]

# 变量库
def vrow(name, src, n, res, t, verdict, note=""):
    return dict(name=name, src=src, n=n, res=res, t=t, verdict=verdict, note=note)
OOS_CUT = ks[-250] if len(ks)>250 else ks[0]
in_s = [x for x in fl if x["d"] < OOS_CUT]; out_s = [x for x in fl if x["d"] >= OOS_CUT]
vars_ = [
    vrow("ratioamount(主力占比)", "新浪 MoneyFlow", len(fl), "corr(占比,开盘→收)=%s" % (round(c_ratio,3) if c_ratio is not None else "—"),
         round(c_ratio*math.sqrt(len(fl)),2) if c_ratio is not None else None, "filter", f"占比≥7% 当日开→收 {rt['oc']['avg']}%"),
    vrow("高开+主力占比", "新浪+腾讯K", len(ho), (f"高开日占比五分位 Q1 {quint[0]['intra']}% → Q5 {quint[-1]['intra']}%" if quint else "样本少"),
         round(c_ratio_ho*math.sqrt(len(ho)),2) if c_ratio_ho is not None else None, "filter" if quint else "dead"),
    vrow("同行/同类相关性", "腾讯 fqkline", 250, f"创业板指 {peer_rows[0]['corr250']} / 通信ETF {peer_rows[1]['corr250'] if len(peer_rows)>1 else '—'}",
         None, "filter", "板块属性和你说的同类/子母关联"),
    vrow("MA20 择时(250日)", "腾讯K", 250, f"策略 {ma20s['nav']}x vs 买入持有 {ma20s['bh']}x（{ma20s['trades']}笔）",
         None, "dead", "熊市空仓，样本单边"),
    vrow("MA60 择时(250日)", "腾讯K", 250, f"策略 {ma60s['nav']}x vs 买入持有 {ma60s['bh']}x（{ma60s['trades']}笔）",
         None, "dead", "6 笔 n<10 不认，熊市空仓"),
    vrow("日内T(-1.5%挂单)", "腾讯K 120日", t_stats["days"], f"触发率 {t_stats['touch_rate']}% 均 {t_stats['avg']}% 胜 {t_stats['win']}%",
         None, "filter", "T+1 只能底仓做T"),
    vrow("财务Q3 ROE", "东财 fin csv", 1, f"ROE {fin.get('2026-09-30',{}).get('roe','—')}% 净利 {round(float(fin.get('2026-09-30',{}).get('net','0'))/1e8,2) if fin.get('2026-09-30') else '—'} 亿",
         None, "note", "排雷层，不进信号"),
]

out = dict(kpi=kpi, peer=peer_rows, norm=norm, fl=fl60, quint=quint, rt=rt, rt_neg=rt_neg,
           t_stats=t_stats, intra_stats=intra_stats, gap_up=gap_up, gap_dn=gap_dn,
           ma20s=ma20s, ma60s=ma60s, holders=hholders, hdate=hdate, fin=fin,
           kline=kline, vars=vars_, corr_ratio=(round(c_ratio,3) if c_ratio is not None else None),
           corr_ratio_ho=(round(c_ratio_ho,3) if c_ratio_ho is not None else None),
           fl_range=[fl[0]["d"], fl[-1]["d"]] if fl else None)
json.dump(out, open(os.path.join(BASE, "data.json"), "w"), ensure_ascii=False)
print("kpi", json.dumps(kpi, ensure_ascii=False))
print("peer", json.dumps(peer_rows, ensure_ascii=False))
print("quint", json.dumps(quint, ensure_ascii=False))
print("rt", rt, "corr_ratio", out["corr_ratio"], "corr_ho", out["corr_ratio_ho"])
print("t", t_stats, "intra", intra_stats)
print("ma", ma20s, ma60s)
print("fin", json.dumps(fin, ensure_ascii=False))
print("holders", hdate, len(hholders))
