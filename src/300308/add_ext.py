# -*- coding: utf-8 -*-
"""300308 · 把 ext（排雷）和 dist（分布）并回 data.json；analyze.py 重跑后要再跑一遍"""
import json, math, gzip, bisect

B = "/root/tmp/300308"
D = json.load(open(B + "/data.json"))

# ---- ext ----
hn = json.load(open(B + "/holder_num.json"))[0]
org = [x for x in json.load(open(B + "/org.json")) if x.get("ORG_TYPE_NAME") == "基金"][:3]
rz = json.load(open(B + "/rzrq.json"))[0]
bl = json.load(open(B + "/block.json"))
pl = json.load(open(B + "/pledge.json"))
jm = json.load(open(B + "/jmas.json"))[0]
pr = json.load(open(B + "/predict.json"))
D["ext"] = dict(
    holder_num=dict(date=hn["END_DATE"][:10], num=hn["HOLDER_NUM"], pre=hn["PRE_HOLDER_NUM"],
                    chg=round(hn["HOLDER_NUM_RATIO"], 1), pre_date=hn["PRE_END_DATE"][:10],
                    avg=round(hn["AVG_HOLD_NUM"], 0), avg_mv=round(hn["AVG_MARKET_CAP"], 0)),
    org=[dict(date=x["REPORT_DATE"][:10], type=x["ORG_TYPE_NAME"], n=x["HOULD_NUM"],
              shares=round(x["TOTAL_SHARES"]/1e4, 1), free_pct=round(x["FREESHARES_RATIO"], 2),
              chg=x["HOLDCHA"], chg_num=round(x["HOLDCHA_NUM"]/1e4, 1), chg_ratio=x.get("HOLDCHA_RATIO")) for x in org],
    rz=dict(date=rz["DATE"][:10], rzye=round(rz["RZYE"]/1e8, 2), rqye=round(rz["RQYE"]/1e8, 2),
            zzb=round(rz["RZYEZB"], 2), mre=round(rz["RZMRE"]/1e8, 2), che=round(rz["RZCHE"]/1e8, 2)),
    block=[dict(date=x["TRADE_DATE"][:10], price=x["DEAL_PRICE"], prem=x["PREMIUM_RATIO"],
                amt=round(x["DEAL_AMT"]/1e4, 0), buyer=(x["BUYER_NAME"] or "")[:16],
                seller=(x["SELLER_NAME"] or "")[:16]) for x in bl[:6]],
    block_total=round(sum(x["DEAL_AMT"] for x in bl)/1e8, 2),
    pledge_last=[dict(date=x["TRADE_DATE"][:10], ratio=x["PLEDGE_RATIO"]) for x in pl[:1]],
    predict=[dict(report=x["REPORT_DATE"][:10], notice=x["NOTICE_DATE"][:10], type=x["PREDICT_TYPE"],
                  lo=round(x["PREDICT_AMT_LOWER"]/1e8, 1), hi=round(x["PREDICT_AMT_UPPER"]/1e8, 1),
                  txt=(x.get("PREDICT_CONTENT") or "")[:80]) for x in pr[:4]],
    pe=round(jm["PE_DYNAMIC"], 1), super_in=round(jm["SUPERDEAL_INFLOW"]/1e8, 1),
    super_out=round(jm["SUPERDEAL_OUTFLOW"]/1e8, 1), lhb_n=0, lhb_note="近 60 天无龙虎榜",
)

# ---- dist ----
rows = []
with gzip.open("/root/quant/data/all_daily_bs/300308.sz.csv.gz", "rt") as f:
    f.readline()
    for l in f:
        v = l.split(",")
        rows.append(dict(d=v[0], o=float(v[2]), h=float(v[3]), l=float(v[4]), c=float(v[5]),
                         pc=float(v[6]), pct=float(v[11]), st=v[10]))
rows = [r for r in rows if r["st"] == "1"]
bsd = {r["d"]: r for r in rows}; bd = [r["d"] for r in rows]
q = json.load(open("/root/tmp/qqq/qqq_oq.json"))
qk = q["data"]["usQQQ.OQ"].get("qfqday") or q["data"]["usQQQ.OQ"]["day"]
Q = {r[0]: float(r[2]) for r in qk}; qd = sorted(Q)
qr = {qd[i]: Q[qd[i]]/Q[qd[i-1]]-1 for i in range(1, len(qd))}
def next_a(d):
    i = bisect.bisect_left(bd, d)
    if i < len(bd) and bd[i] == d:
        return bd[i+1] if i+1 < len(bd) else None
    return bd[i] if i < len(bd) else None
up = []; seen = set()
for d in qd:
    if qr.get(d, 0) >= 0.03:
        a = next_a(d)
        if a and a not in seen and a in bsd: seen.add(a); up.append((d, a))
dn = []; seen = set()
for d in qd:
    if qr.get(d, 0) <= -0.03:
        a = next_a(d)
        if a and a not in seen and a in bsd: seen.add(a); dn.append((d, a))
def pack(pairs):
    return ([(bsd[a]["c"]/bsd[a]["pc"]-1)*100 for _, a in pairs],
            [(bsd[a]["o"]/bsd[a]["pc"]-1)*100 for _, a in pairs],
            [(bsd[a]["c"]/bsd[a]["o"]-1)*100 for _, a in pairs])
f_up, g_up, i_up = pack(up); f_dn, g_dn, i_dn = pack(dn)
FL = {x["opendate"]: float(x["ratioamount"]) for x in json.load(open(B + "/sina.json"))
      if x.get("ratioamount") not in (None, "")}
FLd = sorted(FL)
rup = [d for i, d in enumerate(FLd) if FL[d] >= 0.07 and i+1 < len(FLd)]
ho = [d for d in FLd if d in bsd and bsd[d]["o"]/bsd[d]["pc"]-1 > 0.003]
def stats(v):
    n = len(v); m = sum(v)/n
    sv = sorted(v)
    return dict(n=n, avg=round(m, 2), med=round(sv[n//2], 2),
                p10=round(sv[int(n*0.1)], 2), p90=round(sv[int(n*0.9)], 2),
                pos=round(sum(1 for x in v if x > 0)/n*100))
def pack2(vals): return dict(vals=[round(x, 2) for x in vals], st=stats(vals))
rup_next = [(bsd[next_a(d)]["c"]/bsd[next_a(d)]["pc"]-1)*100 for d in rup if next_a(d) and next_a(d) in bsd]
D["dist"] = dict(
    up_fn=pack2(f_up), up_gap=pack2(g_up), up_intra=pack2(i_up),
    dn_fn=pack2(f_dn), dn_gap=pack2(g_dn), dn_intra=pack2(i_dn),
    rup_intra=pack2([(bsd[d]["c"]/bsd[d]["o"]-1)*100 for d in rup]), rup_next=pack2(rup_next),
    ho_intra=pack2([(bsd[d]["c"]/bsd[d]["o"]-1)*100 for d in ho]),
    ho_pos=pack2([(bsd[d]["c"]/bsd[d]["o"]-1)*100 for d in ho if FL[d] > 0]),
    ho_neg=pack2([(bsd[d]["c"]/bsd[d]["o"]-1)*100 for d in ho if FL[d] <= 0]),
    all_ret=pack2([r["pct"] for r in rows[-800:]]),
)
json.dump(D, open(B + "/data.json", "w"), ensure_ascii=False)
print("ext+dist ok", len(D["ext"]["block"]), D["dist"]["up_gap"]["st"])
