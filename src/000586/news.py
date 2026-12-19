# -*- coding: utf-8 -*-
"""000586 新闻/公告关联（东财搜索 360 条 + 东财公告 1400 条）"""
import json, math, gzip, collections

B = "/root/tmp/000586"
N = json.load(open(B + "/news_kq.json"))
A = json.load(open(B + "/ann_all.json"))

rows = []
with gzip.open("/root/quant/data/all_daily_bs/000586.sz.csv.gz", "rt") as f:
    f.readline()
    for l in f:
        v = l.strip().split(",")
        try:
            rows.append(dict(d=v[0], o=float(v[2]), h=float(v[3]), l=float(v[4]), c=float(v[5]),
                             pc=float(v[6]), amt=float(v[8]), turn=float(v[9]), pct=float(v[11])))
        except Exception:
            pass
K = {r["d"]: r for r in rows}; kd = sorted(K)

def nxt(d):
    i = kd.index(d)
    return kd[i+1] if i+1 < len(kd) else None
def corr(xs, ys):
    n = len(xs); mx = sum(xs)/n; my = sum(ys)/n
    sx = math.sqrt(sum((x-mx)**2 for x in xs)); sy = math.sqrt(sum((y-my)**2 for y in ys))
    return sum((a-mx)*(b-my) for a, b in zip(xs, ys))/(sx*sy) if sx*sy else 0
def tstat(v):
    n = len(v)
    if n < 2: return dict(n=n, avg=None, t=None, win=None)
    m = sum(v)/n; sd = math.sqrt(sum((x-m)**2 for x in v)/(n-1))
    return dict(n=n, avg=round(m, 2), t=round(m/(sd/math.sqrt(n)), 2) if sd else None,
                win=round(sum(1 for x in v if x > 0)/n*100))

nc = collections.Counter(x["date"] for x in N)
ac = collections.Counter(x["date"] for x in A)
nstart, nend = min(x["date"] for x in N), max(x["date"] for x in N)
ds = [d for d in kd if nstart <= d <= nend]

# 日序列（带新闻条数、涨幅、次日）
series = []
for d in ds:
    n_ = nxt(d)
    series.append(dict(d=d, n=nc.get(d, 0), pct=round(K[d]["pct"], 2),
                       gap=round((K[d]["o"]/K[d]["pc"]-1)*100, 2) if K[d]["pc"] else 0,
                       intra=round((K[d]["c"]/K[d]["o"]-1)*100, 2),
                       nxt=round(K[n_]["pct"], 2) if n_ else None,
                       ngap=round((K[n_]["o"]/K[n_]["pc"]-1)*100, 2) if n_ else None))

# 分档
buckets = []
for lo, hi, lbl in [(0, 0, "0 条"), (1, 1, "1 条"), (2, 4, "2~4 条"), (5, 9, "5~9 条"),
                    (10, 19, "10~19 条"), (20, 999, "≥20 条")]:
    seg = [x for x in series if lo <= x["n"] <= hi]
    if not seg: continue
    sp = [x["pct"] for x in seg]
    nx = [x["nxt"] for x in seg if x["nxt"] is not None]
    ng = [x["ngap"] for x in seg if x["ngap"] is not None]
    buckets.append(dict(lbl=lbl, lo=lo, hi=hi, n=len(seg), pct=round(sum(sp)/len(sp), 2),
                        win=round(sum(1 for v in sp if v > 0)/len(sp)*100),
                        nxt=round(sum(nx)/len(nx), 2) if nx else None,
                        ngap=round(sum(ng)/len(ng), 2) if ng else None,
                        nxt_win=round(sum(1 for v in nx if v > 0)/len(nx)*100) if nx else None))

c_same = corr([x["n"] for x in series], [x["pct"] for x in series])
pair = [(x["n"], x["nxt"]) for x in series if x["nxt"] is not None]
c_next = corr([p[0] for p in pair], [p[1] for p in pair])
pairg = [(x["n"], x["ngap"]) for x in series if x["ngap"] is not None]
c_ngap = corr([p[0] for p in pairg], [p[1] for p in pairg])

# 涨停日/大涨日的新闻条数
big = [x for x in series if x["pct"] >= 9.8]
calm = [x for x in series if x["n"] == 0]
news_days = [x for x in series if x["n"] >= 10]

# 公告：2024 起
ds2 = [d for d in kd if d >= "2024-01-01"]
ann_day = [K[d]["pct"] for d in ds2 if ac.get(d, 0) > 0]
non_day = [K[d]["pct"] for d in ds2 if ac.get(d, 0) == 0]
ann_next = [K[nxt(d)]["pct"] for d in ds2 if ac.get(d, 0) > 0 and nxt(d)]
ann = dict(n_days=len(ds2), ann_days=len(ann_day),
           t=tstat(ann_day), non=tstat(non_day), nxt=tstat(ann_next),
           corr_same=round(corr([ac.get(d, 0) for d in ds2], [K[d]["pct"] for d in ds2]), 3))
cols = collections.Counter(x["col"] for x in A).most_common(8)

# 今天新闻标题
today_news = [dict(time=x["time"], title=x["title"]) for x in N if x["date"] == nend]
recent_ann = [dict(date=x["date"], col=x["col"], title=x["title"]) for x in A[:14]]

OUT = dict(range=[nstart, nend], total=len(N), series=series, buckets=buckets,
           corr_same=round(c_same, 3), corr_next=round(c_next, 3), corr_ngap=round(c_ngap, 3),
           t_same=tstat([x["n"] for x in series]), big_n=len(big), big_avg_n=round(sum(x["n"] for x in big)/len(big), 1) if big else None,
           news_n=len(news_days),
           news_days=[dict(d=x["d"], n=x["n"], pct=x["pct"], gap=x["gap"], nxt=x["nxt"], ngap=x["ngap"]) for x in news_days],
           zero_n=len(calm), zero_avg=round(sum(x["pct"] for x in calm)/len(calm), 2) if calm else None,
           ann=ann, ann_cols=[dict(col=c, n=v) for c, v in cols],
           ann_total=len(A), max_day=max(x["n"] for x in series), max_day_date=max(series, key=lambda x: x["n"])["d"],
           today_news=today_news, recent_ann=recent_ann)
json.dump(OUT, open(B + "/news.json", "w"), ensure_ascii=False)
print("rows", len(series), "total", len(N), "corr", OUT["corr_same"], OUT["corr_next"], OUT["corr_ngap"])
print("buckets", json.dumps(buckets, ensure_ascii=False))
print("big", OUT["big_n"], OUT["big_avg_n"], "zero", OUT["zero_n"], OUT["zero_avg"])
print("ann", json.dumps(ann, ensure_ascii=False))
print("news_days", json.dumps(OUT["news_days"], ensure_ascii=False)[:800])
print("today", len(today_news), today_news[:3])
