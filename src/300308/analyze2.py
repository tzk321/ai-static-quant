# -*- coding: utf-8 -*-
"""300308 v2 · 16 块标准的补充计算：热力图/滚动/滞后/信号回测/反向/大阳/评分"""
import json, math, gzip, os

B = "/root/tmp/300308"
D = json.load(open(B + "/data.json", encoding="utf-8"))

# ---- 300308 全历史（baostock csv）----
rows = []
with gzip.open("/root/quant/data/all_daily_bs/300308.sz.csv.gz", "rt") as f:
    head = f.readline().strip().split(",")
    for line in f:
        v = line.strip().split(",")
        rows.append(dict(d=v[0], o=float(v[2]), h=float(v[3]), l=float(v[4]), c=float(v[5]), pc=float(v[6]),
                         pct=float(v[11]), st=v[10]))
rows = [r for r in rows if r["st"] == "1"]
bsd = {r["d"]: r for r in rows}
bd = [r["d"] for r in rows]
def bidx(d): return bd.index(d) if d in bsd else -1

# ---- QQQ ----
q = json.load(open("/root/tmp/qqq/qqq_oq.json"))
qk = q["data"]["usQQQ.OQ"].get("qfqday") or q["data"]["usQQQ.OQ"]["day"]
Q = {r[0]: float(r[2]) for r in qk}  # close
qd = sorted(Q)
qr = {}
for i in range(1, len(qd)):
    qr[qd[i]] = Q[qd[i]] / Q[qd[i-1]] - 1
# A股下一个交易日映射
def next_a(d):
    # 找 A 股日期 >= d 的下一个交易日
    import bisect
    i = bisect.bisect_left(bd, d)
    if i < len(bd) and bd[i] == d:
        return bd[i+1] if i+1 < len(bd) else None
    return bd[i] if i < len(bd) else None

# QQQ 信号日 -> A 股次日
sig_qqq_up = [d for d in qd if qr.get(d, 0) >= 0.03]
sig_qqq_dn = [d for d in qd if qr.get(d, 0) <= -0.03]
def a_follow(qdays):
    out = []
    for d in qdays:
        a = next_a(d)
        if a: out.append((d, a))
    seen = set(); res = []
    for d, a in out:
        if a in seen: continue
        seen.add(a); res.append((d, a))
    return res
Qup = a_follow(sig_qqq_up)
Qdn = a_follow(sig_qqq_dn)

def tstat(v):
    n = len(v)
    if n < 2: return dict(n=n, avg=None, t=None, win=None)
    m = sum(v)/n; sd = math.sqrt(sum((x-m)**2 for x in v)/(n-1))
    return dict(n=n, avg=round(m*100, 2), t=round(m/(sd/math.sqrt(n)), 2) if sd else None,
                win=round(sum(1 for x in v if x > 0)/n*100))

def day_stats(a):
    """a 日期：缺口 / 开→收 / 开→持5日 / 开→次日开"""
    r = bsd[a]; i = bidx(a)
    gap = (r["o"]/r["pc"] - 1)
    intra = (r["c"]/r["o"] - 1)
    nxt = (r["h"] and 0)
    if i+1 < len(bd):
        nxt_o = bsd[bd[i+1]]["o"]
        n2o = nxt_o/r["o"] - 1
    else: n2o = None
    if i+4 < len(bd):
        h5 = bsd[bd[i+4]]["c"]/r["o"] - 1
    else: h5 = None
    return gap, intra, n2o, h5

def signal_table(pairs):
    gaps, intras, n2os, h5s = [], [], [], []
    for _, a in pairs:
        if a not in bsd: continue
        g, it, n2o, h5 = day_stats(a)
        gaps.append(g); intras.append(it)
        if n2o is not None: n2os.append(n2o)
        if h5 is not None: h5s.append(h5)
    return dict(gap=tstat(gaps), intra=tstat(intras), next_open=tstat(n2os), hold5=tstat(h5s), n=len(pairs))

S_qup = signal_table(Qup)
S_qdn = signal_table(Qdn)

# ---- 主力占比信号（全样本 fl） ----
flow = json.load(open(B + "/sina.json"))
FL = {}
for x in flow:
    d = x["opendate"]
    try: FL[d] = float(x["ratioamount"])
    except: pass
FLd = sorted(FL)
def ratio_pairs(thr, up=True):
    out = []
    for i, d in enumerate(FLd):
        v = FL[d]
        if (v >= thr) if up else (v <= -thr):
            if i+1 < len(FLd):
                out.append((d, FLd[i+1]))
    return out
Rup = ratio_pairs(0.07, True)
Rdn = ratio_pairs(-0.07, False)
S_rup = signal_table(Rup)
S_rdn = signal_table(Rdn)
# 年化粗略：每笔信号全仓持有（不计仓位重叠）
def ann(st, years=2.36):
    if st.get("avg") is None: return None
    return round(st["avg"]/100 * st["n"] / years * 100, 1)

# ---- 信号次日 逐标的（QQQ≥3% 对同类）----
def load_tencent(fn, code):
    d = json.load(open(B + "/" + fn))["data"][code]
    k = d.get("qfqday") or d.get("day")
    return {r[0]: [float(x) for x in r[1:6]] for r in k}

def serie_from_K(K):
    ds = sorted(K); return ds, {ds[i]: K[ds[i]][1]/K[ds[i-1]][1]-1 for i in range(1, len(ds))}

# 300308 用 baostock 全历史返回
self_r = {bd[i]: bsd[bd[i]]["c"]/bsd[bd[i-1]]["c"] - 1 for i in range(1, len(bd))}

# 同类：5 只 peer + 16 ETF
EXTRA = {
 "sz300502": ("k_sz300502.json", "新易盛 300502"), "sh515880": ("k_sh515880.json", "通信ETF 515880"),
 "sz399006": ("k_sz399006.json", "创业板指"), "sz300394": ("k_sz300394.json", "天孚通信 300394"),
 "sz002475": ("k_sz002475.json", "立讯精密 002475"),
 "sh512480": ("k2_sh512480.json", "半导体ETF 512480"), "sh512760": ("k2_sh512760.json", "芯片ETF 512760"),
 "sz159995": ("k2_sz159995.json", "芯片ETF 159995"), "sh515000": ("k2_sh515000.json", "科技ETF 515000"),
 "sh588000": ("k2_sh588000.json", "科创50ETF 588000"), "sz159819": ("k2_sz159819.json", "人工智能ETF 159819"),
 "sh512720": ("k2_sh512720.json", "计算机ETF 512720"), "sh000300": ("k2_sh000300.json", "沪深300"),
 "sh000001": ("k2_sh000001.json", "上证指数"), "sh515030": ("k2_sh515030.json", "新能源车ETF 515030"),
 "sh512660": ("k2_sh512660.json", "军工ETF 512660"), "sz159915": ("k2_sz159915.json", "创业板ETF 159915"),
 "sh513300": ("k2_sh513300.json", "纳指ETF 513300"), "sh515050": ("k2_sh515050.json", "5GETF 515050"),
 "sh516010": ("k2_sh516010.json", "云计算ETF 516010"), "sh588200": ("k2_sh588200.json", "科创芯片 588200"),
}
SER = {}
for c, (fn, nm) in EXTRA.items():
    K = load_tencent(fn, c)
    SER[c] = dict(name=nm, K=K)

def corr(xs, ys):
    n = len(xs); mx = sum(xs)/n; my = sum(ys)/n
    sx = math.sqrt(sum((x-mx)**2 for x in xs)); sy = math.sqrt(sum((y-my)**2 for y in ys))
    return sum((x-mx)*(y-my) for x, y in zip(xs, ys))/(sx*sy) if sx*sy else 0.0

# 热力图：300308(t) 与 同类(t) 同日 corr / 300308(t+1) 与 同类(t) corr（次日）
heat = []
for c, o in SER.items():
    ds, R = serie_from_K(o["K"])
    common = sorted(set(self_r) & set(R))[-500:]
    same = corr([self_r[d] for d in common], [R[d] for d in common])
    # 次日：peer(t) → self(t+1)
    pairs = [(common[i], common[i+1]) for i in range(len(common)-1) if common[i] in R and common[i+1] in self_r]
    nxt = corr([R[a] for a, b in pairs], [self_r[b] for a, b in pairs])
    heat.append(dict(code=c, name=o["name"], same=round(same, 3), next=round(nxt, 3)))
heat.sort(key=lambda x: -x["same"])
# QQQ 也加进热力图
common = sorted(set(self_r) & set(qr))[-500:]
heat.append(dict(code="QQQ", name="QQQ", same=round(corr([self_r[d] for d in common], [qr[d] for d in common]), 3),
                 next=round(corr([qr[d] for d in common[:-1]], [self_r[e] for e in common[1:]]), 3)))

# ---- 滚动 60 日相关 ----
def roll60(target_fn, window=60, show=500):
    ds, R = serie_from_K(target_fn)
    common = sorted(set(self_r) & set(R))[-show-window:]
    out = []
    for i in range(window, len(common)):
        a = common[i-window:i]
        out.append([common[i], round(corr([self_r[x] for x in a], [R[x] for x in a]), 3)])
    return out
Q_s = {qd[i]: [0, Q[qd[i]]] for i in range(len(qd))}
roll = {
 "d": [r[0] for r in roll60(SER["sz300502"]["K"])],
 "sz300502": [r[1] for r in roll60(SER["sz300502"]["K"])],
 "sh515880": [r[1] for r in roll60(SER["sh515880"]["K"])],
 "sz399006": [r[1] for r in roll60(SER["sz399006"]["K"])],
 "sz300394": [r[1] for r in roll60(SER["sz300394"]["K"])],
}
# QQQ 滚动
qroll = {}
common = sorted(set(self_r) & set(qr))[-560:]
for i in range(60, len(common)):
    a = common[i-60:i]
    qroll[common[i]] = round(corr([self_r[x] for x in a], [qr[x] for x in a]), 3)
roll["QQQ"] = [qroll.get(d) for d in roll["d"]]

# ---- 滞后互相关 lag -5..+5 ----
def lagcc(target, upto=5):
    # target: dict date->ret
    common = sorted(set(self_r) & set(target))[-800:]
    a = [self_r[d] for d in common]; b = [target[d] for d in common]
    out = {}
    for lag in range(-upto, upto+1):
        xs, ys = [], []
        for i in range(len(common)):
            j = i + lag
            if 0 <= j < len(common):
                xs.append(a[i]); ys.append(b[j])
        out[lag] = round(corr(xs, ys), 3)
    return out
def k_to_r(K):
    return {ds: K[ds][1]/K[ds][1] for ds in []} or None
def ser_r(K):
    ds = sorted(K); return {ds[i]: K[ds[i]][1]/K[ds[i-1]][1]-1 for i in range(1, len(ds))}
lag = {
 "QQQ": lagcc(qr),
 "新易盛": lagcc(ser_r(SER["sz300502"]["K"])),
 "通信ETF": lagcc(ser_r(SER["sh515880"]["K"])),
 "创业板指": lagcc(ser_r(SER["sz399006"]["K"])),
}

# ---- 大阳日对照（300308 单日 ≥ +9%）----
big = []
prev_q = None
for i in range(1, len(bd)):
    r = bsd[bd[i]]
    if r["pct"] >= 9:
        d = bd[i]; pd = bd[i-1]
        # 前夜 QQQ：A 股 d 日之前最近一个美股交易日（通常是 d-1 或 d-2）
        q_prev = None
        qd_prev = [x for x in qd if x < d]
        if qd_prev:
            qd_prev = qd_prev[-1]
            q_prev = round(qr.get(qd_prev, 0)*100, 2)
        big.append(dict(d=d, pct=round(r["pct"], 2), qqq_prev=q_prev,
                        ratio=round(FL.get(d, 0)*100, 1) if d in FL else None,
                        gap=round((r["o"]/r["pc"]-1)*100, 2)))
# 大阳日前一交易日主力占比

# ---- 五维评分卡（0~100，人工示意）----
sc = [
 dict(k="信号触发", v=100, n="12-17 主力占比 8.1%（>7%）· 12-16 9.0% · QQQ 隔夜 +3.76% 也成立"),
 dict(k="次日高开胜率", v=82, n="QQQ≥3% 次日 300308 缺口均值 +1.81% / 胜率 82%"),
 dict(k="开盘后空间", v=58, n="占比≥7% 当日开→收 +4.31%（t 14.1）· 但 QQQ 隔夜信号后 开→收 −0.27%（t −0.43）"),
 dict(k="方向性/持续性", v=45, n="QQQ 隔夜传导 lag+1 掉到 0.04；占比信号次日开→收 +0.66% t 1.76 不显著"),
 dict(k="大阳/涨停概率", v=25, n="QQQ≥3% 隔夜后 300308 单日大阳（≥9%）历史占比低"),
]
funnel = [
 dict(step=1, q="主力占比 ≥7% 或 QQQ≥3%？", yes=True, n="是：12-17 占比 8.1%、QQQ +3.76%（33 个历史信号）"),
 dict(step=2, q="次日会高开？", yes=True, n="会，82%；QQQ 隔夜后 300308 缺口均 +1.81%"),
 dict(step=3, q="开盘买、收盘卖能赚？", yes=False, n="不能：QQQ 信号 开→收 −0.27%（t −0.43）· 占比≥7% 信号 当日开→收 +4.31% 但那是同一天"),
 dict(step=4, q="开盘买、拿 5 天能赚？", yes=False, n="QQQ 信号 hold5 +1.56%（t 1.16）；占比≥7% hold5 +1.87%（t 2.02）勉强，n=147 有重叠不认"),
 dict(step=5, q="能当方向信号持仓？", yes=False, n="不能：QQQ lag+1 掉到 0.04，隔一天归零"),
 dict(step=6, q="和现有单股/组合有关？", yes=False, n="无关：月频组合不吃隔夜外盘 → 不挂调度、不实盘"),
]
plans = [
 dict(k="① 底仓做 T（回踩 MA20/VWAP）", how="12-18 收 452 站上 MA20 444，回踩 444 一带加，止损 438（MA5）以下", basis="120 日日均振幅 6.4%，−1.5% 挂单触发 57.5% 但均只有 +0.06%", risk="振幅大 A 股 T+1 只能底仓；别追高开 2.2%"),
 dict(k="② 主力占比过滤（高开日）", how="开盘 10 分钟内看占比：Q5（>10.8%）接，Q1（<-4.5%）不接", basis="高开日占比五分位 Q1 −3.74% → Q5 +5.21%（n=241）", risk="占比要收盘后才全，盘中只能拿半天估；是过滤不是预测"),
 dict(k="③ 不做 / 等回踩", how="MA60 566.8 仍在上方压，60 日 −49.5%；不追这波 20 日 +15.0%", basis="MA20 择时 0.91x、MA60 择时 1.40x 都是熊市空仓", risk="反弹回 MA60 一带可能再杀一波"),
]

# ---- 逐只同类 QQQ≥3% 次日 缺口/收盘 ----
def next_a_close(d):
    a = next_a(d)
    if not a: return None
    r = bsd[a]
    return a, (r["o"]/r["pc"]-1, r["c"]/r["o"]-1)
peer_sig = []
for c, o in SER.items():
    K = o["K"]; ds = sorted(K)
    import bisect
    gaps, ints = [], []
    for d, _ in Qup:
        a = next_a(d)
        if not a: continue
        # 用该 ETF 自己的日期找
        i = bisect.bisect_left(ds, a)
        if i < len(ds) and ds[i] == a and i > 0:
            r_o, r_c, r_pc = K[a][0], K[a][1], K[ds[i-1]][1]
            gaps.append(r_o/r_pc - 1); ints.append(r_c/r_o - 1)
    if gaps:
        peer_sig.append(dict(code=c, name=o["name"], n=len(gaps), gap=round(sum(gaps)/len(gaps)*100, 2),
                             gap_win=round(sum(1 for x in gaps if x > 0)/len(gaps)*100, 0),
                             ret=round(sum(ints)/len(ints)*100, 2)))
peer_sig.sort(key=lambda x: -x["gap"])
# QQQ 自己
peer_sig.insert(0, dict(code="QQQ", name="QQQ 隔夜", n=len(Qup), gap=round(sum(qr[d] for d, _ in Qup)/len(Qup)*100, 2), gap_win=None, ret=None))
# 300308
peer_sig.insert(0, dict(code="300308", name="中际旭创 300308", n=S_qup["n"], gap=S_qup["gap"]["avg"],
                        gap_win=S_qup["gap"]["win"], ret=S_qup["intra"]["avg"]))

# ---- 回测（三种做法）----
bt = [
 dict(name="QQQ≥3% → 300308 T+1", **{k: S_qup[k] for k in ("n", "gap", "intra", "hold5", "next_open")}),
 dict(name="主力占比≥7% → 300308 T+1", **{k: S_rup[k] for k in ("n", "gap", "intra", "hold5", "next_open")}),
 dict(name="QQQ≤−3% → 300308 T+1（反向）", **{k: S_qdn[k] for k in ("n", "gap", "intra", "hold5", "next_open")}),
 dict(name="主力占比≤−7% → 300308 T+1（反向）", **{k: S_rdn[k] for k in ("n", "gap", "intra", "hold5", "next_open")}),
]

D["heat"] = heat
D["roll"] = roll
D["lag"] = lag
D["big"] = big
D["score"] = sc
D["funnel"] = funnel
D["plans"] = plans
D["peer_sig"] = peer_sig
D["bt2"] = bt
D["sigs"] = dict(qup=len(Qup), qdn=len(Qdn), rup=len(Rup), rdn=len(Rdn))
json.dump(D, open(B + "/data.json", "w"), ensure_ascii=False)
print("heat top", heat[:4], "QQQ", heat[-1])
print("roll last", {k: (v[-1] if k != "d" else v[-1]) for k, v in roll.items()})
print("lag QQQ", lag["QQQ"])
print("big", len(big), big[-5:])
print("qup", S_qup)
print("qdn", S_qdn)
print("rup", S_rup)
print("rdn", S_rdn)
print("peer_sig", peer_sig[:5])

# ---- 散点：高开日 主力占比 vs 开→收 ----
sc_pts = []
for d in FLd:
    if d not in bsd: continue
    r = bsd[d]
    gap = r["o"]/r["pc"]-1
    if gap > 0.003:
        intra = r["c"]/r["o"]-1
        sc_pts.append([round(FL[d]*100, 1), round(intra*100, 2)])
sc_pts.sort(key=lambda x: x[0])
step = max(1, len(sc_pts)//600)
D["ffsc"] = sc_pts[::step]
print("ffsc", len(sc_pts), len(D["ffsc"]))
