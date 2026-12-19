# -*- coding: utf-8 -*-
"""300308 · 12-18 盘后验证：把今天实际数字与 33 个历史信号比，写进 data.json 的 today"""
import json

B = "/root/tmp/300308"
D = json.load(open(B + "/data.json"))
K = json.load(open(B + "/k.json"))["data"]["sz300308"]["qfqday"]
k = {r[0]: [float(x) for x in r[1:6]] for r in K}
d = "2026-12-18"; p = "2026-12-17"
o, c, h, l, v = k[d]
pc = k[p][1]
gap = (o/pc - 1)*100
intra = (c/o - 1)*100
full = (c/pc - 1)*100
# 同类
peers = {}
import os
for code, fn, nm in [("sz300502", "k_sz300502.json", "新易盛 300502"), ("sz300394", "k_sz300394.json", "天孚通信 300394"),
                     ("sh515880", "k_sh515880.json", "通信ETF 515880"), ("sz399006", "k_sz399006.json", "创业板指"),
                     ("sh000001", "k_sh000001.json", "上证指数")]:
    kk = json.load(open(B + "/" + fn))["data"][code]
    arr = kk.get("qfqday") or kk.get("day")
    dd = {r[0]: [float(x) for x in r[1:6]] for r in arr}
    if d in dd:
        oo, cc, hh, ll, vv = dd[d]; pcc = dd[sorted(dd)[-2]][1]
        peers[code] = dict(name=nm, open=oo, close=cc, prev=pcc, gap=round((oo/pcc-1)*100, 2),
                           intra=round((cc/oo-1)*100, 2), pct=round((cc/pcc-1)*100, 2))
ug = D["dist"]["up_gap"]["vals"]; ui = D["dist"]["up_intra"]["vals"]; uf = D["dist"]["up_fn"]["vals"]
def rank(vals, x):  # 百分比位（有多少比例的历史值 <= x）
    return round(sum(1 for z in vals if z <= x)/len(vals)*100)
today = dict(d=d, prev=p, open=o, close=c, high=h, low=l, vol=v, prev_close=pc,
             gap=round(gap, 2), intra=round(intra, 2), pct=round(full, 2),
             gap_rank=rank(ug, gap), intra_rank=rank(ui, intra), full_rank=rank(uf, full),
             intra_worse=sum(1 for z in ui if z < intra), intra_n=len(ui),
             gap_better=sum(1 for z in ug if z < gap), gap_n=len(ug),
             high_ret=round((h/pc-1)*100, 2), low_ret=round((l/pc-1)*100, 2),
             from_high=round((c/h-1)*100, 2), from_open=round((c/o-1)*100, 2),
             amount_yi=164.67, turnover=3.24, amp=round((h-l)/pc*100, 2),
             hist_gap_avg=D["dist"]["up_gap"]["st"]["avg"], hist_gap_med=D["dist"]["up_gap"]["st"]["med"],
             hist_intra_avg=D["dist"]["up_intra"]["st"]["avg"], hist_intra_med=D["dist"]["up_intra"]["st"]["med"],
             hist_full_avg=D["dist"]["up_fn"]["st"]["avg"], hist_full_med=D["dist"]["up_fn"]["st"]["med"],
             peers=peers)
D["today"] = today
json.dump(D, open(B + "/data.json", "w"), ensure_ascii=False)
print(json.dumps(today, ensure_ascii=False)[:700])
