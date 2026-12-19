# -*- coding: utf-8 -*-
"""603288 复算验证：一步（从源文件独立重算 vs data.json vs 页面） / 二步（样本外）"""
import json, math, gzip, re, sys

B = "/root/tmp/603288"
HTML = sys.argv[1] if len(sys.argv) > 1 else B + "/603288-v1.html"

# ---------- 源 1：baostock 日线 gz ----------
rows = []
with gzip.open("/root/quant/data/all_daily_bs/603288.sh.csv.gz", "rt") as f:
    f.readline()
    for l in f:
        v = l.strip().split(",")
        if v[10] != "1":
            continue
        rows.append(dict(d=v[0], o=float(v[2]), h=float(v[3]), l=float(v[4]), c=float(v[5]),
                         pc=float(v[6]), amt=float(v[8]), pct=float(v[11])))
kd = [r["d"] for r in rows]
K = {r["d"]: r for r in rows}
last = kd[-1]
c = K[last]["c"]

def std(xs):
    n = len(xs); m = sum(xs) / n
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1)) if n > 1 else 0.0
def corr(xs, ys):
    n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
    sx = math.sqrt(sum((x - mx) ** 2 for x in xs)); sy = math.sqrt(sum((y - my) ** 2 for y in ys))
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / (sx * sy) if sx * sy else 0.0
def tstat(v):
    n = len(v); m = sum(v) / n; sd = std(v)
    return dict(n=n, avg=round(m * 100, 2), t=round(m / (sd / math.sqrt(n)), 2) if sd else None,
                win=round(sum(1 for x in v if x > 0) / n * 100))
def ma(n):
    return round(sum(K[d]["c"] for d in kd[-n:]) / n, 2)

hi52 = max(K[d]["h"] for d in kd[-250:]); lo52 = min(K[d]["l"] for d in kd[-250:])
r60 = [K[kd[i]]["c"] / K[kd[i - 1]]["c"] - 1 for i in range(len(kd) - 60, len(kd))]
peak = 0; mdd = 0
for d in kd[-60:]:
    peak = max(peak, K[d]["h"]); mdd = min(mdd, K[d]["c"] / peak - 1)
recomp = dict(
    close=round(c, 2),
    pct=round((c / K[kd[-2]]["c"] - 1) * 100, 2),
    ret20=round((c / K[kd[-21]]["c"] - 1) * 100, 2),
    ret60=round((c / K[kd[-61]]["c"] - 1) * 100, 2),
    ret250=round((c / K[kd[-251]]["c"] - 1) * 100, 2),
    hi52=round(hi52, 2), lo52=round(lo52, 2), dd_hi=round((c / hi52 - 1) * 100, 2),
    ma20=ma(20), ma60=ma(60), ma120=ma(120), ma250=ma(250),
    vol60=round(std(r60) * math.sqrt(252) * 100, 1), mdd60=round(mdd * 100, 2), n=len(kd),
)

# ---------- 源 2：新浪 MoneyFlow ----------
MF = json.load(open(B + "/mf.json"))
MF = [x for x in MF if float(x.get("trade") or 0) > 0 and x.get("ratioamount") not in (None, "", "0")]
MF.sort(key=lambda x: x["opendate"])
fl = []
for x in MF:
    d = x["opendate"]
    if d not in K: continue
    r = K[d]
    fl.append(dict(d=d, ratio=float(x["ratioamount"]), intra=(r["c"] / r["o"] - 1) * 100,
                   gap=(r["o"] / r["pc"] - 1) * 100))
recomp["corr_ratio"] = round(corr([x["ratio"] for x in fl], [x["intra"] for x in fl]), 3)
recomp["fl_n"] = len(fl)

def fwd(d):
    i = kd.index(d)
    if i >= len(kd) - 1: return None
    n = kd[i + 1]; r = K[n]; j = i + 1
    o = dict(gap=(r["o"] / r["pc"] - 1) * 100, intra=(r["c"] / r["o"] - 1) * 100, full=(r["c"] / r["pc"] - 1) * 100)
    if j + 1 < len(kd): o["n2o"] = (K[kd[j + 1]]["o"] / r["o"] - 1) * 100
    if j + 4 < len(kd): o["h5"] = (K[kd[j + 4]]["c"] / r["o"] - 1) * 100
    return o
sig = [x for x in fl if x["ratio"] >= 0.07]
outs = [fwd(x["d"]) for x in sig]; outs = [o for o in outs if o]
recomp["sig_n"] = len(sig)
recomp["sig_oc_avg"] = round(sum(x["intra"] for x in sig) / len(sig), 2)
recomp["sig_oc_t"] = tstat([x["intra"] / 100 for x in sig])["t"]
recomp["sig_oc_win"] = tstat([x["intra"] / 100 for x in sig])["win"]
recomp["sig_gap_avg"] = tstat([o["gap"] / 100 for o in outs])["avg"]
recomp["sig_intra_avg"] = tstat([o["intra"] / 100 for o in outs])["avg"]
recomp["sig_hold5_avg"] = tstat([o["h5"] / 100 for o in outs if "h5" in o])["avg"]

# ---------- 源 3：新浪 K（交叉源）----------
sina = json.load(open(B + "/k.json"))
sina_last = [x for x in sina if x["day"] == last][0]
recomp["sina_close"] = round(float(sina_last["close"]), 2)
recomp["sina_n"] = len(sina)

D = json.load(open(B + "/data.json"))
hm = open(HTML, encoding="utf-8").read()

PAIRS = [
    ("收盘", "kpi.close", recomp["close"], [D["kpi"]["close"]], "%s", "baostock gz 末行 close"),
    ("涨跌%", "kpi.pct", recomp["pct"], [D["kpi"]["pct"]], "%s", "c / prev close − 1"),
    ("20日%", "kpi.ret20", recomp["ret20"], [D["kpi"]["ret20"]], "%s", "c / kd[-21] − 1"),
    ("60日%", "kpi.ret60", recomp["ret60"], [D["kpi"]["ret60"]], "%s", "c / kd[-61] − 1"),
    ("250日%", "kpi.ret250", recomp["ret250"], [D["kpi"]["ret250"]], "%s", "c / kd[-251] − 1"),
    ("MA20", "kpi.ma20", recomp["ma20"], [D["kpi"]["ma20"]], "%s", "近 20 日 close 均"),
    ("MA60", "kpi.ma60", recomp["ma60"], [D["kpi"]["ma60"]], "%s", "近 60 日 close 均"),
    ("MA250", "kpi.ma250", recomp["ma250"], [D["kpi"]["ma250"]], "%s", "近 250 日 close 均"),
    ("距52周高%", "kpi.dd_hi", recomp["dd_hi"], [D["kpi"]["dd_hi"]], "%s", "c / max(h,250) − 1"),
    ("60日波动%", "kpi.vol60", recomp["vol60"], [D["kpi"]["vol60"]], "%s", "std(r60)*√252"),
    ("60日回撤%", "kpi.mdd60", recomp["mdd60"], [D["kpi"]["mdd60"]], "%s", "min(c/peak−1), 60日"),
    ("样本数", "vars[0].n", recomp["fl_n"], [D["vars"][0]["n"]], "%s", "MoneyFlow 去重后有效交易日"),
    ("corr(占比,开→收)", "corr_ratio", recomp["corr_ratio"], [D["corr_ratio"], D["vars"][0]["res"]], "%s", "Pearson，全样本"),
    ("≥7% 信号次数", "rt.sig", recomp["sig_n"], [D["rt"]["sig"]], "%s", "ratio ≥ 0.07 交易日数"),
    ("≥7% 当日开→收%", "rt.oc.avg", recomp["sig_oc_avg"], [D["rt"]["oc"]["avg"]], "%s", "mean(intra)"),
    ("≥7% t", "rt.oc.t", recomp["sig_oc_t"], [D["rt"]["oc"]["t"], D["vars"][2]["t"]], "%s", "mean/(sd/√n)"),
    ("≥7% 胜率%", "rt.oc.win", recomp["sig_oc_win"], [D["rt"]["oc"]["win"]], "%s", "intra>0 占比"),
    ("次日缺口均%", "bt.flow_hi.gap.avg", recomp["sig_gap_avg"], [D["bt"]["flow_hi"]["gap"]["avg"]], "%s", "次日 o/pc−1"),
    ("次日开→收均%", "bt.flow_hi.intra.avg", recomp["sig_intra_avg"], [D["bt"]["flow_hi"]["intra"]["avg"]], "%s", "次日 c/o−1"),
    ("持5日均%", "bt.flow_hi.hold5.avg", recomp["sig_hold5_avg"], [D["bt"]["flow_hi"]["hold5"]["avg"]], "%s", "次日开 → 第4日后收"),
]

def fmt(v):
    return ("{:.2f}".format(v)).rstrip("0").rstrip(".") if isinstance(v, float) else str(v)

rows_out = []
for name, path, rv, dvs, f, expr in PAIRS:
    diffs = [abs(rv - dv) if isinstance(dv, (int, float)) else None for dv in dvs]
    ok = all(d is None or d <= 0.015 for d in diffs)
    # 页面出现检查：数字文本（去掉负号变体）
    cands = set()
    for dv in dvs:
        if isinstance(dv, (int, float)):
            for p in (fmt(dv), fmt(abs(dv))):
                cands.add(p)
    html_ok = any(p in hm for p in cands) if cands else None
    rows_out.append(dict(name=name, path=path, recompute=rv, data=dvs[0], diff=(diffs[0] if diffs else None),
                         ok=bool(ok and (html_ok if html_ok is not None else True)), html_ok=html_ok,
                         expr=expr, src="baostock gz + 新浪 MoneyFlow"))

# ---------- 二步：样本外（前后半 / 换窗口） ----------
half = len(fl) // 2
h1, h2 = fl[:half], fl[half:]
oos = []
oos.append(dict(name="corr(占比,开→收) 前半", val=round(corr([x["ratio"] for x in h1], [x["intra"] for x in h1]), 3), note="n=%d" % len(h1)))
oos.append(dict(name="corr(占比,开→收) 后半", val=round(corr([x["ratio"] for x in h2], [x["intra"] for x in h2]), 3), note="n=%d" % len(h2)))
s1 = [x for x in h1 if x["ratio"] >= 0.07]; s2 = [x for x in h2 if x["ratio"] >= 0.07]
oos.append(dict(name="≥7% 当日开→收 前半", val=round(sum(x["intra"] for x in s1) / len(s1), 2), note="n=%d 胜%.0f%%" % (len(s1), sum(1 for x in s1 if x["intra"] > 0) / len(s1) * 100)))
oos.append(dict(name="≥7% 当日开→收 后半", val=round(sum(x["intra"] for x in s2) / len(s2), 2), note="n=%d 胜%.0f%%" % (len(s2), sum(1 for x in s2 if x["intra"] > 0) / len(s2) * 100)))
# 阈值敏感性：0.05 / 0.07 / 0.10
for th in (0.05, 0.07, 0.10):
    ss = [x for x in fl if x["ratio"] >= th]
    oo = [fwd(x["d"]) for x in ss]; oo = [o for o in oo if o]
    oos.append(dict(name="阈值≥%.0f%% 当日开→收" % (th * 100), val=round(sum(x["intra"] for x in ss) / len(ss), 2),
                    note="n=%d 次日缺口均 %s%% 持5日均 %s%%" % (len(ss), tstat([o["gap"] / 100 for o in oo])["avg"], tstat([o["h5"] / 100 for o in oo if "h5" in o])["avg"])))
# 次日方向：正/负占比
oos.append(dict(name="次日缺口>0 占比", val=round(sum(1 for o in outs if o["gap"] > 0) / len(outs) * 100), note="n=%d（抛硬币≈50）" % len(outs)))

V = dict(gen=__import__("time").strftime("%Y-%m-%d %H:%M"), rows=rows_out, oos=oos,
         n_pass=sum(1 for r in rows_out if r["ok"]), n_total=len(rows_out),
         sources=["baostock /root/quant/data/all_daily_bs/603288.sh.csv.gz",
                  "新浪 MoneyFlow money.finance.sina.com.cn/quotes_service/api/json_v2.php/MoneyFlow.ssl_qsfx_zjlrqs (600 条)",
                  "新浪 K CN_MarketData.getKLineData scale=240 datalen=800 (k.json，交叉源)",
                  "腾讯 qt.gtimg.cn 12-18 快照（today）"])
json.dump(V, open(B + "/verify.json", "w"), ensure_ascii=False)

# 打印
w = max(len(r["name"]) for r in rows_out)
for r in rows_out:
    print(("PASS" if r["ok"] else "FAIL"), r["name"].ljust(18), "重算", str(r["recompute"]).ljust(8), "data", str(r["data"]).ljust(8), "diff", r["diff"], "html", r["html_ok"])
print("---- 二步 样本外 ----")
for o in oos:
    print(o["name"], o["val"], o["note"])
print("pass %d/%d" % (V["n_pass"], V["n_total"]))
