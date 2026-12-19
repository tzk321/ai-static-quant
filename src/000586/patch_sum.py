# -*- coding: utf-8 -*-
p = '/root/tmp/000586/mk_000586.py'
s = open(p, encoding='utf-8').read()

# 1) CSS for summary index
css_key = "footer{color:#5b6779;font-size:12px;padding:10px 20px 30px;text-align:center}\n"
css_add = """.sums{background:#151b24;border:1px solid #1f2937;border-radius:12px;padding:12px 14px;margin:0 0 16px}
.sums h2{margin:0 0 4px;font-size:15px}
.sums .sub{margin-bottom:10px}
.srow{display:flex;align-items:flex-start;gap:8px;text-decoration:none;color:inherit;padding:7px 6px;border-top:1px solid #1c2430}
.srow:first-of-type{border-top:0}
.srow .nm{flex:0 0 86px;color:#93c5fd;font-size:12.5px;font-weight:600}
.srow .tx{flex:1;font-size:12.5px;color:#c7d2e0;line-height:1.5}
.srow .go{flex:0 0 auto;color:#4b5563;font-size:12px}
.stag{display:inline-block;font-size:10.5px;font-weight:700;padding:1px 6px;border-radius:5px;margin-right:5px;vertical-align:1px}
.stag.y{color:#f05252;border:1px solid #7f1d1d;background:#2a1416}
.stag.n{color:#22c55e;border:1px solid #166534;background:#0f2418}
.stag.d{color:#94a3b8;border:1px solid #475569;background:#121821}
.stag.w{color:#fbbf24;border:1px solid #a16207;background:#2a2110}
"""
if 'class=\'sums\'' not in s:
    if css_key not in s:
        print('MISS css'); raise SystemExit
    s = s.replace(css_key, css_key + css_add, 1)

# 2) summary card after verdict (before # 0 today)
marker = "# 0 today\n"
if "id='sums'" not in s:
    if marker not in s:
        print('MISS marker'); raise SystemExit
    sumcode = r'''# ===== 首屏板块结论索引（点一条跳一块） =====
ROWS = [
    ("s05", "出场", "y", "拿了什么时候出", "高开>5% 开盘卖均 +8.63% 胜 100%；没高开就开盘走（−0.78% 胜 39%）"),
    ("s0", "今日", "y", "12-18 高开 9.95% 炸到 11.62 回封", "开→收 +0.08%、换手 24.96%；占比 25.3% 只对当天"),
    ("s4", "主力占比", "y", "有", f"corr(占比,开→收) {D['corr_ratio']} t {D['vars'][0]['t']}；≥7% 的 {D['rt']['sig']} 次当日 +{D['rt']['oc']['avg']}% 胜 {D['rt']['oc']['win']}%"),
    ("s5", "五档", "y", "单调", f"高开日 Q1 {D['quint'][0]['intra']}% → Q5 +{D['quint'][4]['intra']}%（25.3% 在 Q5 中下部）"),
    ("s6", "信号次日", "n", "隔夜不显著", f"≥7% 次日缺口 +{D['bt']['flow_hi']['gap']['avg']}% t {D['bt']['flow_hi']['gap']['t']}、开→收 {D['bt']['flow_hi']['intra']['avg']}% t {D['bt']['flow_hi']['intra']['t']}"),
    ("s3", "相关性", "n", "同日 0.555 / 次日全 0", "亨通 0.555 · 中天 0.545 · 通信ETF 0.28 · QQQ 0.161 不跟美股"),
    ("s7", "做 T", "d", "死", f"−1.5% 挂单触发 {D['t_stats']['touch_rate']}% 均 {D['t_stats']['avg']}% 胜 {D['t_stats']['win']}%"),
    ("s8", "MA 择时", "d", "死", f"MA20 {D['ma20s']['nav']}x vs 持有 {D['ma20s']['bh']}x（无 t）"),
    ("s9", "反向信号", "d", "不认", f"≤−7% {D['vars'][0]['n']} 日 流出后次日缺口 t<2 不认"),
    ("s10", "大阳", "n", "跟美股无关", f"{len(D['big'])} 次大阳前夜 QQQ≥3% 仅 {sum(1 for x in D['big'] if (x['qqq_prev'] or 0) >= 3)} 次"),
    ("s11", "领先滞后", "n", "当天同步，没人提前", "lag0 0.30~0.32，lag+1 掉到 −0.01；QQQ lag0 0.126"),
    ("s16", "新闻", "n", "零预测力", "126 条全是复盘稿；corr(条数, 次日) 0.176 样本小不认"),
    ("s17", "公告", "n", "无方向", f"有公告日 {AN['t']['avg']}% t {AN['t']['t']}，只是披露节奏"),
    ("s18", "连板分层", "y", "3 板次日 +3.33%", "晋级 48.4% / 跌停 10.6%；12-18 炸板率 39.8% 分歧档"),
    ("s19", "席位", "n", "无溢价", f"买一 开源西安西大街 次日 {MIC['seat']['nxt']['avg']}% t {MIC['seat']['nxt']['t']}；机构净卖 −1558 万"),
    ("s20", "盘口", "w", "烂板", "炸 5 次、封单 2408 万（0.1% 流通）、末封 14:48:51"),
    ("s12", "结论", "y", "不追板 · 高开>5% 就出", "五维评分卡 + 6 步漏斗 + 方案①不追等回踩 MA5/MA20"),
    ("s13", "排雷", "w", "差", "Q3 亏 1832 万 ROE −5.82% · 两股东 14.3%/13.9% · 质押 0.6%"),
    ("s14", "变量库", "n", "7 个变量 4 filter 3 dead", "只留能过 t 的，死因已记"),
    ("s15", "分布", "n", "均值被尾部拉偏", "看中位 + P10~P90（占比≥7% 次日开→收中位 0.0%）"),
]
body.append("<section class='sums' id='sums'><h2>板块结论 · 点一条跳下去</h2><div class='sub'>每条 = 一句话判决 + 关键数。标签：<span class='stag y'>有</span>信号可做 / <span class='stag n'>无</span>不成立 / <span class='stag d'>死</span>判死 / <span class='stag w'>差</span>风险</div>")
_lb = {'y': '有', 'n': '无', 'd': '死', 'w': '差'}
for _id, _nm, _tag, _v, _tx in ROWS:
    body.append(f"<a class='srow' href='#{_id}'><span class='nm'>{_nm}</span><span class='tx'><span class='stag {_tag}'>{_lb[_tag]}</span><b>{_v}</b> · {_tx}</span><span class='go'>›</span></a>")
body.append("</section>")

'''
    s = s.replace(marker, sumcode + marker, 1)

open(p, 'w', encoding='utf-8').write(s)
print('ok', len(s))
