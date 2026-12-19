# -*- coding: utf-8 -*-
"""002119 康强电子 · 单股量化标准页（16 块，18 图）"""
import json, time, html

D = json.load(open("/root/tmp/002119/data.json", encoding="utf-8"))
XIT = json.load(open("/root/tmp/002119/exit.json", encoding="utf-8"))
NW = json.load(open("/root/tmp/002119/news.json", encoding="utf-8"))
ECH = open("/root/amcp/sim/echarts.min.js", encoding="utf-8").read()
def esc(s): return html.escape(str(s))

K = D["kpi"]; E = D["ext"]; T = D["today"]; X = D["dist"]
CSS = """
*{box-sizing:border-box}
html,body{overflow-x:hidden}
body{margin:0;background:#0e1116;color:#dbe3ee;font:14px/1.55 -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,'PingFang SC','Microsoft YaHei',sans-serif}
header{padding:18px 20px 10px;border-bottom:1px solid #1f2937}
h1{margin:0 0 4px;font-size:20px}
.sub{color:#7d8aa0;font-size:12px;line-height:1.7}
.wrap{max-width:1180px;margin:0 auto;padding:16px}
.toc{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 14px}
.toc a{font-size:11.5px;color:#93c5fd;text-decoration:none;padding:2px 9px;border:1px solid #1f2937;border-radius:99px;background:#121821}
.kpis{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px;margin-bottom:16px}
.kpi{background:#151b24;border:1px solid #1f2937;border-radius:10px;padding:10px 14px}
.kpi b{display:block;font-size:18px}
.kpi span{color:#7d8aa0;font-size:12px}
.up{color:#f05252}.dn{color:#22c55e}
.card{background:#151b24;border:1px solid #1f2937;border-radius:12px;padding:14px;margin-bottom:18px;overflow-x:auto}
.card h2{margin:0 0 8px;font-size:16px}
.card h3{margin:14px 0 6px;font-size:13px;color:#93c5fd}
.take{background:#121a24;border-left:3px solid #93c5fd;border-radius:8px;padding:10px 12px;margin:8px 0 10px;font-size:13px;color:#c7d2e0}
.take b{color:#fff}
.verdict{margin:14px 0 6px;border-radius:14px;border:1px solid #7f1d1d;background:linear-gradient(135deg,#1a1418,#151b24);padding:14px 16px}
.verdict .row{display:flex;flex-wrap:wrap;gap:10px}
.vbox{flex:1 1 160px;min-width:150px;border-radius:10px;padding:10px 12px;border:1px solid #1f2937;background:#121821}
.vbox .k{font-size:11px;color:#7d8aa0}
.vbox .v{font-size:19px;font-weight:700;margin-top:2px}
.vbox .n{font-size:11.5px;color:#8b98ad;margin-top:3px;line-height:1.5}
.v-red{border-color:#7f1d1d;background:linear-gradient(180deg,#2a1416,#121821)}
.v-yel{border-color:#a16207;background:linear-gradient(180deg,#2a2110,#121821)}
.v-grn{border-color:#166534;background:linear-gradient(180deg,#0f2418,#121821)}
.dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;vertical-align:1px}
.dot.r{background:#f05252}.dot.y{background:#fbbf24}.dot.g{background:#22c55e}
.chart{width:100%;height:440px}
.chart2{width:100%;height:330px}
table{width:100%;border-collapse:collapse;font-size:12.5px}
th,td{padding:5px 8px;border-bottom:1px solid #1f2937;text-align:right;white-space:nowrap}
th{color:#7d8aa0;font-weight:600}
td:first-child,th:first-child{text-align:left;white-space:normal}
tr:hover{background:#1a2230}
.tag{display:inline-block;font-size:11px;padding:0 6px;border-radius:99px;border:1px solid #334155;color:#93c5fd}
.tag.dead{color:#94a3b8;border-color:#475569}
.tag.live{color:#f05252;border-color:#7f1d1d}
.chartimg{width:100%;height:auto;display:block;border-radius:8px}
footer{color:#5b6779;font-size:12px;padding:10px 20px 30px;text-align:center}
"""
body = []
body.append("<header><h1>002119 康强电子 · 单股量化研究</h1>")
body.append(f"<div class='sub'>日线 {K['start']} ~ {K['last']}（{K['n']} 根，baostock 全历史）· 主力资金 {D['fl_range'][0]} ~ {D['fl_range'][1]}（新浪 MoneyFlow，{D['vars'][0]['n']} 日）<br>"
            "同类 22 只：晶方科技 / 士兰微 / 甬矽电子 / 富创精密 / 华天科技 / 气派科技 / 长电科技 / 通富微电 / 利扬芯片 / 颀中科技 / 蓝箭电子 / 大港股份 / 苏州固锝 / 华微电子 / 扬杰科技 / 捷捷微电 / 新洁能 / 斯达半导 / 时代电气 / 半导体ETF + 创业板指 / 上证指数 + QQQ<br>"
            f"股东 东财 F10（{D['hdate']}）· 龙虎榜 astock.lhb · 生成 {time.strftime('%Y-%m-%d %H:%M')} · 按 stock-quant-page 16 块标准</div></header>")
body.append("<div class='wrap'>")

# verdict
body.append("<section class='verdict' id='verdict'><div style='font-size:13px;color:#93c5fd;font-weight:600;margin-bottom:8px'>阶段结论 · 现在什么状态</div><div class='row'>")
body.append(f"<div class='vbox v-red'><div class='k'><span class='dot r'></span>信号</div><div class='v'>主力占比 66.6% · 涨停</div><div class='n'>12-18 新浪主力占比 66.6%（净额 11.63 亿）· 历史 ≥7% 的 {D['rt']['sig']} 次当日开→收 +{D['rt']['oc']['avg']}%（胜 {D['rt']['oc']['win']}% t {D['rt']['oc']['t']}）</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>今日(12-18)</div><div class='v'>开 20.32 → 收 21.92（涨停）</div><div class='n'>高开 {T['gap']}% · 开→收 +{T['intra']}% · 最低 20.09 · 收在最高 · 换手 {T['turnover']}% · 额 {T['amount_yi']} 亿 · 振幅 {T['amp']}%</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>趋势</div><div class='v'>站 MA5/10/20/60 · MA250 压</div><div class='n'>收 {K['close']} · MA5 {K['ma5']} · MA20 {K['ma20']} · MA60 {K['ma60']} · MA120 {K['ma120']} · MA250 {K['ma250']} · 距 52 周高 {K['hi52']} 跌 {K['dd_hi']}%</div></div>")
body.append(f"<div class='vbox v-grn'><div class='k'><span class='dot g'></span>动作</div><div class='v'>不追板 · 隔夜是抛硬币</div><div class='n'>次日缺口 +{D['bt']['flow_hi']['gap']['avg']}%（t {D['bt']['flow_hi']['gap']['t']}）、开→收 +{D['bt']['flow_hi']['intra']['avg']}%（t {D['bt']['flow_hi']['intra']['t']}）· PE {E['pe']} · 20日 +{K['ret20']}% · 250日 +{K['ret250']}%</div></div>")
body.append(f"</div><div class='sub' style='margin-top:8px'>灯：主力占比 corr {D['corr_ratio']}（高开日 {D['corr_ratio_ho']}）只解释当天｜同类 22 只最高 corr 0.637（晶方）/ 0.623（士兰微）/ 0.62（甬矽）· 半导体ETF 0.474｜QQQ corr 0.087 不跟美股｜大阳 63 次前夜 QQQ≥3% {sum(1 for x in D['big'] if (x['qqq_prev'] or 0) >= 3)} 次｜MA20 择时 {D['ma20s']['nav']}x vs 持有 {D['ma20s']['bh']}x（无 t）｜PE {E['pe']}、质押 {E['pledge_last'][0]['ratio']}%、近 90 天 8 次龙虎榜机构净卖 {abs(E['lhb']['inst_net'])} 亿</div></section>")

# 0 today
body.append("<section class='card' id='s0'><h2>0 · 今日验证：12-18 收盘 vs 历史信号</h2>"
            f"<table><thead><tr><th>项</th><th>今日实际</th><th>历史（主力占比≥7% 次日 n={D['bt']['flow_hi']['n']}）</th></tr></thead><tbody>")
body.append(f"<tr><td>开盘缺口</td><td class='up'>+{T['gap']}%</td><td>均 +{D['bt']['flow_hi']['gap']['avg']}%（胜 {D['bt']['flow_hi']['gap']['win']}% t {D['bt']['flow_hi']['gap']['t']}）</td></tr>")
body.append(f"<tr><td>开盘→收盘</td><td class='up'>+{T['intra']}%</td><td>均 +{D['bt']['flow_hi']['intra']['avg']}%（t {D['bt']['flow_hi']['intra']['t']}）</td></tr>")
body.append(f"<tr><td>全日涨跌</td><td class='up'>+{T['pct']}%</td><td>均 +{D['bt']['flow_hi']['full']['avg']}%</td></tr>")
body.append(f"<tr><td>开 / 高 / 低 / 收</td><td>{T['o']} / {T['h']} / {T['l']} / {T['c']}</td><td>收在最高 · 从最高回撤 {T['from_high']}%</td></tr>")
body.append(f"<tr><td>成交额 / 换手</td><td>{T['amount_yi']} 亿 / {T['turnover']}%</td><td>12-18 主力占比 66.6%（净额 11.63 亿）</td></tr></tbody></table>")
body.append(f"<div class='take'><b>今天是强信号当天：</b>主力占比 66.6%（净额 11.63 亿、超大单流入 8.2 亿）+ 涨停。历史上占比≥7% 的 {D['rt']['sig']} 次，当日开→收 +{D['rt']['oc']['avg']}% 胜 {D['rt']['oc']['win']}%——<b>信号在同一天全额兑现</b>。次日缺口只剩 +{D['bt']['flow_hi']['gap']['avg']}%（t {D['bt']['flow_hi']['gap']['t']}）、开→收 +{D['bt']['flow_hi']['intra']['avg']}%（t {D['bt']['flow_hi']['intra']['t']}）——<b>隔夜抛硬币</b>。涨停后次日只有 18/62 继续涨停、0/62 跌停，开盘均 +2.08%（胜 73%），但别按平均数做。</div></section>")

# 0.5 出场
body.append("<section class='card' id='s16'><h2>0.5 · 拿了什么时候出（出场规则）</h2>")
body.append(f"<table><thead><tr><th>卖法（涨停日收盘买入，n={XIT['next_open']['n']}）</th><th>n</th><th>均值</th><th>中位</th><th>t</th><th>胜率</th></tr></thead><tbody>")
def xr(nm, x, extra=""):
    return f"<tr><td>{nm}{extra}</td><td>{x['n']}</td><td>{x['avg']}%</td><td>{x['med']}%</td><td>{x['t']}</td><td>{x['win']}%</td></tr>"
body.append(xr("次日开盘卖", XIT["next_open"]))
body.append(xr("次日收盘卖", XIT["next_close"]))
body.append(xr("次日高开&gt;5% 开盘卖", XIT["hi5_open"]))
body.append(xr("次日高开&gt;5% 收盘卖", XIT["hi5_close"]))
body.append(xr("次日高开≤5% 开盘卖", XIT["lo5_open"]))
body.append(xr("次日高开≤5% 收盘卖", XIT["lo5_close"]))
body.append(xr("持到断板（不再涨停收盘卖）", XIT["hold_until_break"], f" · 均持 {XIT['hold_until_break_days']} 天"))
body.append(xr("跌破 MA5 收盘卖", XIT["ma5_break"], f" · 均持 {XIT['ma5_break_days']} 天"))
for n in (1, 2, 3, 5, 10, 20):
    body.append(xr(f"固定持 {n} 日", XIT["hold%d" % n]))
body.append("</tbody></table>")
body.append(f"<div class='take'><b>默认卖法：</b>次日高开 &gt;5% 就开盘卖（{XIT['hi5_open']['n']} 次均 +{XIT['hi5_open']['avg']}% 胜 {XIT['hi5_open']['win']}%）；没高开就看盘：开在 +2% 附近不急着砸，收盘卖均 +{XIT['lo5_close']['avg']}% 胜 {XIT['lo5_close']['win']}%——<b>拿一天就行</b>。次日继续涨停 {XIT['next_limit_up']}/62、跌停 {XIT['next_limit_down']}/62；持到断板均 +{XIT['hold_until_break']['avg']}% 但平均只 1.4 天；持 20 日均 {XIT['hold20']['avg']}% 中位 {XIT['hold20']['med']}%，别恋战。</div></section>")

TOC = [("s0", "0 今日"), ("s16", "出场"), ("s1", "1 K线"), ("s2", "2 归一化"), ("s3", "3 相关性"), ("s4", "4 主力占比"), ("s5", "5 五档"),
       ("s6", "6 信号次日"), ("s7", "7 做T"), ("s8", "8 回测"), ("s9", "9 反向"), ("s10", "10 大阳"), ("s11", "11 领先滞后"),
       ("s12", "12 结论"), ("s13", "13 排雷"), ("s14", "14 变量库"), ("s15", "15 分布"), ("s16", "16 新闻"), ("s17", "17 公告")]
body.append("<div class='toc'>" + "".join(f"<a href='#{i}'>{n}</a>" for i, n in TOC) + "</div>")

kpis = [("收盘", f"{K['close']}"), ("涨跌", f"+{K['pct']}%"), ("换手", f"{K['turn_last']}%"), ("成交额", f"{K['amt_last']} 亿"),
        ("20日", f"+{K['ret20']}%"), ("60日", f"{K['ret60']}%"), ("250日", f"+{K['ret250']}%"),
        ("距52周高", f"{K['dd_hi']}%"), ("52周高/低", f"{K['hi52']} / {K['lo52']}"),
        ("MA5/20/60", f"{K['ma5']} / {K['ma20']} / {K['ma60']}"), ("MA120/250", f"{K['ma120']} / {K['ma250']}"),
        ("年化波动20/60", f"{K['vol20']}% / {K['vol60']}%"), ("60日最大回撤", f"{K['mdd60']}%"), ("中位振幅", f"{K['amp_med']}%")]
body.append("<div class='kpis'>" + "".join(f"<div class='kpi'><span>{a}</span><b>{b}</b></div>" for a, b in kpis) + "</div>")

body.append("<section class='card' id='s1'><h2>1 · 日K + 均线</h2><div class='chart' id='chK'></div>")
body.append(f"<div class='take'>9 月 23-24 两连板从 24 拉到 29.6 之后一路砸到 11 月底 16.47（−44%），12 月才爬回 20 附近。今天涨停 21.92 站回 MA60 {K['ma60']}，头上有 MA250 {K['ma250']}、MA120 {K['ma120']}，52 周高 {K['hi52']} 距离还远（{K['dd_hi']}%）。60 日最大回撤 {K['mdd60']}%——波动巨大，不是慢牛。</div></section>")

body.append("<section class='card' id='s2'><h2>2 · 同类归一化（250 日）</h2><div class='chart2' id='chNorm'></div>")
body.append("<div class='take'>250 日它相对半导体ETF +136.4%（ETF 自己也在涨）、相对华天 +9.7%、通富 +17.3%、长电 −10.2%——同类一年内涨跌分化极大（斯达 +98.5%、富创 −27.6%），不是齐涨板块。12-18 涨停还是单票资金驱动。</div></section>")

body.append("<section class='card' id='s3'><h2>3 · 相关性三图</h2>")
body.append("<h3>3.1 同日 / 次日 corr（热力图，22 同类 + QQQ）</h3><div class='chart2' id='chHeat'></div>")
body.append("<h3>3.2 60 日滚动相关</h3><div class='chart2' id='chRoll'></div>")
body.append("<h3>3.3 滞后互相关（lag −5~+5）</h3><div class='chart2' id='chLag'></div>")
body.append("<h3>3.4 同类明细（按 corr250 排）</h3><table><thead><tr><th>名称</th><th>corr250</th><th>corr60</th><th>beta</th><th>250日相对强弱</th></tr></thead><tbody>")
for p in D["peer"]:
    body.append(f"<tr><td>{p['name']} {p['code']}</td><td>{p['corr250']}</td><td>{p['corr60']}</td><td>{p['beta']}</td><td>{p['rs250']}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>22 只封测/功率半导体同类：最高 corr 0.637（晶方科技）、0.623（士兰微）、0.620（甬矽电子）、0.618（富创精密）、0.614（华天科技），比 001317 那种 0.7 的略低但同量级，但<b>次日 corr 全是 0</b>（−0.01~0.06）——同日共振、次日不传。半导体ETF 同日 0.474 / corr60 0.691（最近更粘）。QQQ 同日 0.087、lag +1 0.006——不跟美股。</div></section>")

body.append("<section class='card' id='s4'><h2>4 · 主力资金占比（新浪 MoneyFlow）</h2><div class='chart' id='chFlow'></div>")
body.append(f"<div class='take'>12-18 占比 66.6%（净额 11.63 亿、r0 占 50.1%）、12-17 −11.3%、12-15 +5.5%、12-14 −18.5%。全样本 corr(占比, 开盘→收) = {D['corr_ratio']}（t {D['vars'][0]['t']}，n {D['vars'][0]['n']}）——比 001317（0.737）略低、比 000818（0.645）高，<b>这票主力占比几乎决定当天走势</b>。但它是收盘后才有的数，只能做纪律：占比转负就走。</div></section>")

body.append("<section class='card' id='s5'><h2>5 · 高开日主力占比五分位</h2><div class='chart2' id='chFfq'></div><div class='chart2' id='chFfsc'></div>")
body.append("<table><thead><tr><th>档</th><th>占比区间</th><th>n</th><th>开盘→收</th><th>收阳率</th></tr></thead><tbody>")
for q in D["quint"]:
    body.append(f"<tr><td>Q{q['q']}</td><td>{q['lo']}% ~ {q['hi']}%</td><td>{q['n']}</td><td>{q['intra']}%</td><td>{q['win']}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>高开日（gap&gt;0.3%）按主力占比分五档：Q1（{D['quint'][0]['lo']}~{D['quint'][0]['hi']}%）开→收 {D['quint'][0]['intra']}% 收阳率 {D['quint'][0]['win']}%、Q2 {D['quint'][1]['intra']}% 也 0% 收阳；Q3 才转正 {D['quint'][2]['intra']}%（{D['quint'][2]['win']}%）；Q4 {D['quint'][3]['intra']}%（{D['quint'][3]['win']}%）；Q5（{D['quint'][4]['lo']}~{D['quint'][4]['hi']}%）+{D['quint'][4]['intra']}% 收阳率 {D['quint'][4]['win']}%。<b>今天 66.6% 是 Q5 里最顶上的</b>。</div></section>")

body.append("<section class='card' id='s6'><h2>6 · 信号次日反应：主力占比≥7% vs ≤−7%</h2><div class='chart2' id='chSig'></div>")
BH = D["bt"]["flow_hi"]; BL = D["bt"]["flow_lo"]
body.append("<table><thead><tr><th>信号</th><th>n</th><th>次日缺口</th><th>开→收</th><th>全日</th><th>开→次日开</th><th>开→持5日</th></tr></thead><tbody>")
for nm, B in (("占比≥7%", BH), ("占比≤−7%", BL)):
    body.append(f"<tr><td>{nm}</td><td>{B['n']}</td><td>{B['gap']['avg']}%（胜{B['gap']['win']}% t{B['gap']['t']}）</td><td>{B['intra']['avg']}%（t{B['intra']['t']}）</td><td>{B['full']['avg']}%</td><td>{B['next_open']['avg']}%（t{B['next_open']['t']}）</td><td>{B['hold5']['avg']}%（t{B['hold5']['t']}）</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'><b>信号只在当天有效：</b>≥7% 的 {D['rt']['sig']} 次，当日开→收 +{D['rt']['oc']['avg']}%（胜 {D['rt']['oc']['win']}% t {D['rt']['oc']['t']}），次日缺口 +{BH['gap']['avg']}%（t {BH['gap']['t']}）、开→收 +{BH['intra']['avg']}%（t {BH['intra']['t']}）、全日 +{BH['full']['avg']}%（t {BH['full']['t']}）——<b>全不显著</b>；持 5 日 +{BH['hold5']['avg']}%（t {BH['hold5']['t']}）勉强。反向 ≤−7% 的 {BL['n']} 次次日缺口 {BL['gap']['avg']}%（t {BL['gap']['t']}，低开不显著），开→收 +{BL['intra']['avg']}%（t {BL['intra']['t']}）、持 5 日 +{BL['hold5']['avg']}%（t {BL['hold5']['t']}）——<b>流出后反而有修复，别按“主力跑了”去追空</b>。</div></section>")

body.append("<section class='card' id='s7'><h2>7 · 做 T：振幅 + −1.5% 挂单</h2><div class='chart2' id='chT'></div>")
TS = D["t_stats"]; IS = D["intra_stats"]
body.append(f"<table><thead><tr><th>口径（近 120 日）</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>−1.5% 挂单触发天数</td><td>{TS['touch']} / {TS['days']}（{TS['touch_rate']}%）</td></tr>"
            f"<tr><td>触发后平均收益</td><td>{TS['avg']}%（胜 {TS['win']}%）</td></tr>"
            f"<tr><td>全样本开盘→收</td><td>{IS['avg']}%（胜 {IS['win']}%）</td></tr>"
            f"<tr><td>近 60 日高开 / 低开 0.3% 以上</td><td>{D['gap_up']} 天 / {D['gap_dn']} 天</td></tr></tbody></table>")
body.append(f"<div class='take'>−1.5% 挂单触发率 {TS['touch_rate']}%，触发后平均 {TS['avg']}%（胜 {TS['win']}%）——<b>机械挂单低吸是负期望</b>。中位振幅 {K['amp_med']}%、波动大；要用就得盯主力占比，占比当天转正才接，别提前挂。</div></section>")

body.append("<section class='card' id='s8'><h2>8 · 回测：MA 择时 vs 持有（250 日）</h2><div class='chart2' id='chBt'></div>")
M20 = D["ma20s"]; M60 = D["ma60s"]
body.append(f"<table><thead><tr><th>策略</th><th>净值</th><th>持有</th><th>交易笔数</th><th>判决</th></tr></thead><tbody>"
            f"<tr><td>MA20 择时</td><td>{M20['nav']}x</td><td>{M20['bh']}x</td><td>{M20['trades']}</td><td><span class='tag dead'>dead</span> 无 t、单边样本</td></tr>"
            f"<tr><td>MA60 择时</td><td>{M60['nav']}x</td><td>{M60['bh']}x</td><td>{M60['trades']}</td><td><span class='tag dead'>dead</span> 无 t</td></tr></tbody></table>")
body.append(f"<div class='take'>MA20 {M20['nav']}x 略跑赢持有 {M20['bh']}x（{M20['trades']} 笔），MA60 {M60['nav']}x 直接腰斩——波动票上均线择时只是运气，没有 t，不进实盘。</div></section>")

body.append("<section class='card' id='s9'><h2>9 · 反向信号：主力占比 ≤ −7%</h2><div class='chart2' id='chRev'></div>")
body.append(f"<div class='take'>{BL['n']} 次，次日缺口 {BL['gap']['avg']}%（t {BL['gap']['t']}），开→收 +{BL['intra']['avg']}%（t {BL['intra']['t']}）、持 5 日 +{BL['hold5']['avg']}%（t {BL['hold5']['t']}）——流出后平均有修复但 t 刚过 2，且大部分来自 9 月那种行情，只能当参考。</div></section>")

body.append("<section class='card' id='s10'><h2>10 · 历史大阳（≥+9.8%）对照</h2><div class='chart2' id='chBig'></div>")
BG = D["big"]
qq3 = sum(1 for x in BG if (x["qqq_prev"] or 0) >= 3); rt7 = sum(1 for x in BG if (x["ratio"] or 0) >= 7)
body.append(f"<table><thead><tr><th>统计</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>大阳总次数</td><td>{len(BG)}</td></tr>"
            f"<tr><td>前夜 QQQ ≥ 3%</td><td>{qq3} 次</td></tr>"
            f"<tr><td>当日主力占比 ≥ 7%</td><td>{rt7} 次（{round(rt7/len(BG)*100)}%）</td></tr>"
            f"<tr><td>最近 3 次</td><td>" + " · ".join(f"{x['d'][5:]}（QQQ {x['qqq_prev']}%、占比 {x['ratio']}%）" for x in BG[-3:]) + "</td></tr></tbody></table>")
body.append(f"<div class='take'>63 次大阳里前夜 QQQ≥3% 只有 {qq3} 次（今天就是其中之一，12-17 QQQ +3.76%）；主力占比≥7% 的 22 次（35%）。<b>大阳的驱动是主力资金自己</b>——今天 QQQ 涨只是顺带，不是原因。</div></section>")

body.append("<section class='card' id='s11'><h2>11 · 领先滞后互相关</h2><div class='chart2' id='chLag2'></div>")
body.append("<div class='take'>华天/通富/半导体ETF 都是 lag0 0.52~0.62、lag+1 掉到 0.03~0.06——<b>当天同步、没有谁能提前一天预判它</b>。QQQ lag0 0.107 → lag+1 0.006，直接归零。</div></section>")

body.append("<section class='card' id='s12'><h2>12 · 结论：评分卡 + 漏斗 + 方案</h2>")
body.append("<h3>12.1 五维评分卡（0~100，人工示意）</h3><table><thead><tr><th>维度</th><th>分</th><th>依据</th></tr></thead><tbody>"
            f"<tr><td>信号强度</td><td>95</td><td>主力占比 66.6% 涨停，当日开→收 +{T['intra']}%；历史 ≥7% 当日 +{D['rt']['oc']['avg']}% t {D['rt']['oc']['t']} 胜 {D['rt']['oc']['win']}%</td></tr>"
            f"<tr><td>信号持久性</td><td>30</td><td>次日缺口 {BH['gap']['avg']}% t {BH['gap']['t']}、开→收 {BH['intra']['avg']}% t {BH['intra']['t']}；涨停后次日开盘均 +2.08% 但 18/62 封板</td></tr>"
            f"<tr><td>趋势位置</td><td>40</td><td>站 MA5/10/20/60，但 MA120 {K['ma120']}、MA250 {K['ma250']} 在上方，距高 {K['dd_hi']}%</td></tr>"
            f"<tr><td>筹码/基本面</td><td>35</td><td>PE {E['pe']}、Q3 净利 1.40 亿 ROE 9.92%、质押 {E['pledge_last'][0]['ratio']}%、近 90 天机构龙虎榜净卖 {abs(E['lhb']['inst_net'])} 亿</td></tr>"
            f"<tr><td>同类联动</td><td>45</td><td>22 只同类最高 corr 0.637（晶方）、半导体ETF 0.474，但次日 corr 全 0</td></tr></tbody></table>")
body.append("<h3>12.2 六步决策漏斗</h3><table><thead><tr><th>步</th><th>检查</th><th>结果</th></tr></thead><tbody>"
            "<tr><td>1</td><td>有没有信号</td><td>有：12-18 主力占比 66.6%（净额 11.63 亿）、涨停收在最高</td></tr>"
            f"<tr><td>2</td><td>信号可靠吗</td><td>占比 corr {D['corr_ratio']} t {D['vars'][0]['t']}，可靠（只对当天）</td></tr>"
            f"<tr><td>3</td><td>能不能吃隔夜</td><td>不能：次日缺口 {BH['gap']['avg']}% t {BH['gap']['t']}、开→收 {BH['intra']['avg']}% t {BH['intra']['t']}</td></tr>"
            f"<tr><td>4</td><td>趋势位置</td><td>跌 44% 后反弹，MA250 {K['ma250']} 仍压；反弹非反转</td></tr>"
            "<tr><td>5</td><td>排雷</td><td>PE 44、质押 20.7%、90 天 8 次龙虎榜（机构净卖 3.87 亿）、基金 09-30 减 845 万股</td></tr>"
            "<tr><td>6</td><td>结论</td><td>不追涨停板；次日看开盘/占比决定，做只做断板回踩</td></tr></tbody></table>")
body.append("<h3>12.3 方案表（按可行性排）</h3><table><thead><tr><th>方案</th><th>做法</th><th>风险</th></tr></thead><tbody>"
            f"<tr><td>① 不追板，等回踩（推荐）</td><td>今天收在 21.92 板价；次日若高开 &gt;5% 不接。等回踩 MA5 {K['ma5']} / MA20 {K['ma20']} 附近，分时确认主力占比转正再小仓</td><td>9 月 23-24 两连板到 29.6 后砸到 16.5（−44%），追高会被闷杀</td></tr>"
            "<tr><td>② 已经持有的：次日看开盘</td><td>高开 &gt;5% 开盘卖（13 次均 +8.0% 胜 100%）；高开 2% 附近收盘卖（49 次均 +2.03% 胜 67%）；断板当日收盘走</td><td>次日平均只涨 2~3%，贪到 20 日均 −2.9%</td></tr>"
            "<tr><td>③ 不做</td><td>PE 44、质押 20.7%、机构龙虎榜净卖 3.87 亿，不是配置票</td><td>错过情绪溢价</td></tr></tbody></table>")
body.append("<div class='take'><b>结论：</b>数据支持的是“<b>当天 66.6% 主力占比是天花板级信号（当天 +3.88% 胜 97%），隔夜就变抛硬币</b>”，趋势上刚站回均线、上有 MA250 压。要做只做方案①的断板回踩，或用方案②处理手里已有的。</div></section>")

body.append("<section class='card' id='s13'><h2>13 · 排雷：公司层 / 筹码层 / 情绪层</h2>")
HN = E["holder_num"]
body.append(f"<h3>13.1 股东户数（{HN['date']}）</h3><table><thead><tr><th>项</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>股东户数</td><td>{HN['num']}（上期 {HN['pre']}，{HN['chg']}%，区间换手 −35.4%）</td></tr>"
            f"<tr><td>人均持股</td><td>{HN['avg']} 股</td></tr></tbody></table>")
body.append("<h3>13.2 十大流通股东（按持股排）</h3><table><thead><tr><th>股东</th><th>占流通%</th><th>变化</th></tr></thead><tbody>")
for h in sorted(D["holders"], key=lambda x: -x["pct"]):
    chg = str(h["chg"])
    body.append(f"<tr><td>{esc(h['name'][:36])}</td><td>{h['pct']}%</td><td>{chg}</td></tr>")
body.append("</tbody></table>")
body.append("<h3>13.3 机构持仓</h3><table><thead><tr><th>报告期</th><th>类型</th><th>家数</th><th>万股</th><th>占流通%</th><th>变化</th></tr></thead><tbody>")
for o in E["org"]:
    body.append(f"<tr><td>{o['date']}</td><td>{o['type']}</td><td>{o['n']}</td><td>{o['shares']}</td><td>{o['free_pct']}%</td><td>{o['chg']} {o['chg_num']} 万股</td></tr>")
body.append("</tbody></table>")
rz = E.get("rz")
rzline = "无两融数据" if not rz else f"融资余额 {rz['rzye']} 亿（占流通 {rz['rzyezb']}%）· 当日融资买入 {rz['rzmre']} 亿 · 融券 {rz['rqye']} 亿"
LB = E["lhb"]
body.append(f"<h3>13.4 两融 / 大宗 / 质押 / 龙虎榜</h3><table><tbody>"
            f"<tr><td>两融</td><td>{rzline}（{rz['date'] if rz else ''}）</td></tr>"
            f"<tr><td>大宗交易</td><td>最近 {E['block'][0]['date']} · {E['block'][0]['price']} 元 · 折价 {E['block'][0]['prem']}% · {E['block'][0]['amt']} 万 · {esc(E['block'][0]['buyer'])} → {esc(E['block'][0]['seller'])}</td></tr>"
            f"<tr><td>股权质押</td><td>{E['pledge_last'][0]['date']} 质押比例 {E['pledge_last'][0]['ratio']}%（{E['pledge_last'][0]['bal']} 万股）</td></tr>"
            f"<tr><td>龙虎榜（近90天）</td><td>{LB['times']} 次 · 机构净额 {LB['inst_net']} 亿 · 游资净额 {LB['hot_net']} 万 · {LB['leader']}</td></tr>"
            f"<tr><td>估值 / 资金（12-18）</td><td>PE 动态 {E['pe']} · 超大单流入 {E['super_in']} 亿 / 流出 {E['super_out']} 亿 · 主力流入 {E['prime_in']} 亿 · 主力成本 {E['prime_cost']}</td></tr></tbody></table>")
body.append("<table><thead><tr><th>龙虎榜日期</th><th>涨幅%</th><th>净额(亿)</th><th>说明</th></tr></thead><tbody>")
for x in LB["list"]:
    body.append(f"<tr><td>{x['date']}</td><td>{x['pct']}</td><td>{x['net']}</td><td style='white-space:normal'>{esc(x['explain'])}</td></tr>")
body.append("</tbody></table>")
if LB.get("seats"):
    body.append("<table><thead><tr><th>席位日期</th><th>游资</th><th>营业部</th><th>净额(万)</th></tr></thead><tbody>")
    for s in LB["seats"]:
        body.append(f"<tr><td>{s['date']}</td><td>{esc(s['nick'])}</td><td>{esc(s['dept'])}</td><td>{s['net']}</td></tr>")
    body.append("</tbody></table>")
body.append("<h3>13.5 业绩预告</h3><table><thead><tr><th>报告期</th><th>公告</th><th>类型</th><th>内容</th></tr></thead><tbody>")
for p in E["predict"]:
    body.append(f"<tr><td>{p['report']}</td><td>{p['notice']}</td><td>{p['type']}</td><td style='white-space:normal'>{esc(p['txt'])}</td></tr>")
if not E["predict"]:
    body.append("<tr><td>—</td><td>—</td><td>—</td><td>无近期预告</td></tr>")
body.append("</tbody></table>")
body.append("<h3>13.6 财务</h3><table><thead><tr><th>报告期</th><th>ROE%</th><th>净利(亿)</th><th>营收(亿)</th><th>EPS</th></tr></thead><tbody>")
for d_, f in D["fin"].items():
    body.append(f"<tr><td>{d_}</td><td>{f['roe']}</td><td>{round(float(f['net'])/1e8,2)}</td><td>{round(float(f['rev'])/1e8,2)}</td><td>{f['eps']}</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>筹码端：宁波普利赛思 19.72% 是控股股东、司麦司 3.57% 还在减；半导体设备 ETF 两只在买（广发 2.02% 增、易方达 1.0% 新进）、员工持股 1.6% 锁着；北向 1.74% 减 1200 万股、QFII（JPM/摩根士丹利新进、高盛减 465 万）小仓。基金 06-30 还有 61 家 5.27%，09-30 只剩 2 家 3.02%——<b>公募基本走光</b>。公司端：2026 Q3 ROE 9.92%、净利 1.40 亿同比 +44.7%（营收 24.1 亿，+14.9%），在回暖；PE 44、质押 {E['pledge_last'][0]['ratio']}%。龙虎榜 90 天 8 次，机构净卖 {abs(LB['inst_net'])} 亿、12-18 净买 2.58 亿「2 家机构买入」——机构日内反复做 T。12-11 大宗 775 万平价机构对倒。</div></section>")

body.append("<section class='card' id='s14'><h2>14 · 变量库</h2><table><thead><tr><th>变量</th><th>来源</th><th>n</th><th>结果</th><th>t</th><th>判决</th></tr></thead><tbody>")
for v in D["vars"]:
    tv = "—" if v["t"] is None else v["t"]
    cls = "live" if v["verdict"] in ("filter", "keep") else "dead"
    body.append(f"<tr><td>{esc(v['name'])}</td><td>{esc(v['src'])}</td><td>{v['n']}</td><td style='white-space:normal'>{esc(v['res'])}</td><td>{tv}</td><td><span class='tag {cls}'>{v['verdict']}</span></td></tr>")
body.append("</tbody></table></section>")

body.append("<section class='card' id='s15'><h2>15 · 分布图（直方 + 中位 / P10~P90）</h2>")
body.append("<div class='chart2' id='chH1'></div><div class='chart2' id='chH2'></div><div class='chart2' id='chH3'></div><div class='chart2' id='chH4'></div>")
body.append("<table><thead><tr><th>组</th><th>n</th><th>均值</th><th>中位</th><th>P10</th><th>P90</th><th>正占比</th></tr></thead><tbody>")
LBL = [("up_gap", "占比≥7% 次日缺口"), ("up_intra", "占比≥7% 次日开→收"), ("up_fn", "占比≥7% 次日全日"),
       ("dn_gap", "占比≤−7% 次日缺口"), ("dn_intra", "占比≤−7% 次日开→收"), ("dn_fn", "占比≤−7% 次日全日"),
       ("rup_intra", "占比≥7% 当日开→收"), ("ho_pos", "高开日·主力占比正 开→收"), ("ho_neg", "高开日·主力占比负 开→收"),
       ("all_ret", "全样本日涨跌")]
for key, nm in LBL:
    s = X[key]["st"]
    body.append(f"<tr><td>{nm}</td><td>{s['n']}</td><td>{s['avg']}%</td><td>{s['med']}%</td><td>{s['p10']}%</td><td>{s['p90']}%</td><td>{s['pos']}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>均值会被尾部拉偏：占比≥7% 次日开→收 均值 +{X['up_intra']['st']['avg']}% 中位 +{X['up_intra']['st']['med']}%、{X['up_intra']['st']['pos']}% 正——真就是抛硬币；高开日主力占比正 均值 +{X['ho_pos']['st']['avg']}% 胜 {X['ho_pos']['st']['pos']}%，负 {X['ho_neg']['st']['avg']}% 胜 {X['ho_neg']['st']['pos']}%——跟 001317/000818 同结构。</div></section>")

body.append("<section class='card' id='s16'><h2>16 · 新闻关联（东财搜索，2026-06-18 ~ 12-18，360 条）</h2>")
body.append("<div class='chart2' id='chNews'></div>")
body.append("<table><thead><tr><th>当日新闻条数</th><th>天数</th><th>当日涨幅均</th><th>收阳率</th><th>次日涨幅均</th><th>次日缺口均</th><th>次日收阳率</th></tr></thead><tbody>")
for b in NW["buckets"]:
    body.append(f"<tr><td>{b['lbl']}</td><td>{b['n']}</td><td>{b['pct']}%</td><td>{b['win']}%</td><td>{b['nxt']}%</td><td>{b['ngap']}%</td><td>{b['nxt_win']}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>corr(当日新闻条数, 当日涨幅) = {NW['corr_same']}（同日镜像，新闻是结果不是原因）；corr(新闻条数, 次日涨幅) = {NW['corr_next']}、次日缺口 {NW['corr_ngap']} ——<b>新闻量对次日零预测力</b>。0 条/天 的 {NW['zero_n']} 天均值 {NW['zero_avg']}%；≥10 条 的 {sum(1 for x in NW['news_days'] if x['n']>=10)} 天当日均大涨但次日 {sum(1 for x in NW['news_days'] if x['n']>=10 and (x['nxt'] or 0)>0)}/{sum(1 for x in NW['news_days'] if x['n']>=10)} 阳、均 {round(sum((x['nxt'] or 0) for x in NW['news_days'] if x['n']>=10)/sum(1 for x in NW['news_days'] if x['n']>=10),2)}%。8 个 ≥10 条日中 {NW['big_n']} 个涨停，涨停日新闻均 {NW['big_avg_n']} 条（事后复盘稿）——<b>全是事后稿</b>。</div>")
body.append("<h3>16.1 新闻峰值日（≥10 条）</h3><table><thead><tr><th>日期</th><th>条数</th><th>当日涨幅</th><th>缺口</th><th>次日涨幅</th><th>次日缺口</th></tr></thead><tbody>")
for x in NW["news_days"]:
    body.append(f"<tr><td>{x['d']}</td><td>{x['n']}</td><td>{x['pct']}%</td><td>{x['gap']}%</td><td>{x['nxt']}%</td><td>{x['ngap']}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<h3>16.2 今天（12-18）{len(NW['today_news'])} 条新闻标题</h3><table><thead><tr><th>时间</th><th>标题</th></tr></thead><tbody>")
seen=set()
for t in NW["today_news"]:
    tt=t["title"]
    if tt in seen: continue
    seen.add(tt)
    body.append(f"<tr><td>{t['time']}</td><td style='white-space:normal'>{esc(tt)}</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>今天 39 条：正午前后是「半导体材料走强、康强涨停」「台积电投 1600 亿扩产」行业稿；盘后全是龙虎榜复盘（「2.58 亿抢筹」「3 机构现身」「深股通净买 1.05 亿」）。<b>没有一条是夜里突发的利好——涨停是资金先动、新闻后到</b>。</div></section>")

body.append("<section class='card' id='s17'><h2>17 · 公告关联（东财公告，2019 起 1400 条 / 2024 起 717 个交易日）</h2>")
AN = NW["ann"]
body.append("<table><thead><tr><th>口径（2024-01-01 起）</th><th>n</th><th>均涨幅</th><th>胜率</th><th>t</th></tr></thead><tbody>")
for nm, x in (("有公告日", AN["t"]), ("无公告日", AN["non"]), ("有公告次日", AN["nxt"])):
    body.append(f"<tr><td>{nm}</td><td>{x['n']}</td><td>{x['avg']}%</td><td>{x['win']}%</td><td>{x['t']}</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>公告日 {AN['t']['n']} 天均 {AN['t']['avg']}%（t {AN['t']['t']}）、无公告日 {AN['non']['avg']}%（t {AN['non']['t']}）；corr(公告数, 当日涨幅) = {AN['corr_same']}——<b>公告同样没有方向性</b>，只是披露节奏。近 90 天公告是回购进展/股东会/担保/审计变更，没利好利空大件。</div>")
body.append("<h3>17.1 最近公告</h3><table><thead><tr><th>日期</th><th>类型</th><th>标题</th></tr></thead><tbody>")
for a in NW["recent_ann"]:
    body.append(f"<tr><td>{a['date']}</td><td>{esc(a['col'])}</td><td style='white-space:normal'>{esc(a['title'][:70])}</td></tr>")
body.append("</tbody></table></section>")

body.append("</div><footer>002119 康强电子 · 数据：baostock 全历史 + 新浪 K/MoneyFlow + 东财 datacenter F10 + astock.lhb · 按 stock-quant-page 标准 · mk_002119.py + staticify.py</footer>")

JS = r"""
const D = __DATA__;
D.news = D.news || {};
const C=(id)=>{const el=document.getElementById(id);if(!el||!window.echarts)return null;return echarts.init(el,null,{renderer:'canvas'})};
const RO=(c)=>window.addEventListener('resize',()=>c.resize());
function ma(a,n){const o=[];let s=0;for(let i=0;i<a.length;i++){s+=a[i];if(i>=n)s-=a[i-n];o.push(i>=n-1?+(s/n).toFixed(2):null)}return o}
const AX={axisLabel:{color:'#7d8aa0',fontSize:9},axisLine:{lineStyle:{color:'#334155'}},axisTick:{show:false}};
const TIP={trigger:'axis',backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11}};
const SPL={splitLine:{lineStyle:{color:'#1f2937'}}};

(function(){const k=D.kline,d=k.map(r=>r[0]),o=k.map(r=>[r[1],r[2],r[4],r[3]]),c=k.map(r=>r[2]),v=k.map(r=>r[5]);
const ch=C('chK');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{trigger:'axis',axisPointer:{type:'cross'},backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11}},
 legend:{data:['MA5','MA10','MA20','MA60','MA120','MA250'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},
 grid:[{left:58,right:14,top:30,height:270},{left:58,right:14,top:330,height:80}],
 xAxis:[{type:'category',data:d,gridIndex:0,axisLabel:{show:false},axisLine:AX.axisLine,axisTick:AX.axisTick},{type:'category',data:d,gridIndex:1,axisLabel:{color:'#7d8aa0',fontSize:9,interval:Math.floor(d.length/6)},axisLine:AX.axisLine,axisTick:AX.axisTick}],
 yAxis:[{scale:true,gridIndex:0,...SPL,axisLabel:{color:'#7d8aa0',fontSize:10}},{scale:true,gridIndex:1,splitNumber:2,...SPL,axisLabel:{color:'#7d8aa0',fontSize:9}}],
 dataZoom:[{type:'inside',xAxisIndex:[0,1],start:50,end:100}],
 series:[{name:'K',type:'candlestick',data:o,itemStyle:{color:'#f05252',color0:'#22c55e',borderColor:'#f05252',borderColor0:'#22c55e'}},
  {name:'MA5',type:'line',data:ma(c,5),symbol:'none',lineStyle:{width:1,color:'#fbbf24'}},{name:'MA10',type:'line',data:ma(c,10),symbol:'none',lineStyle:{width:1,color:'#60a5fa'}},
  {name:'MA20',type:'line',data:ma(c,20),symbol:'none',lineStyle:{width:1,color:'#f472b6'}},{name:'MA60',type:'line',data:ma(c,60),symbol:'none',lineStyle:{width:1,color:'#a78bfa'}},
  {name:'MA120',type:'line',data:ma(c,120),symbol:'none',lineStyle:{width:1,color:'#2dd4bf'}},{name:'MA250',type:'line',data:ma(c,250),symbol:'none',lineStyle:{width:1,color:'#94a3b8'}},
  {name:'量',type:'bar',xAxisIndex:1,yAxisIndex:1,data:v,itemStyle:{color:'#475569'}}]});RO(ch)})();

(function(){const N=D.norm,ch=C('chNorm');if(!ch)return;
const S=[['self','002119','#f472b6'],['sz002185','华天科技','#fbbf24'],['sz002156','通富微电','#60a5fa'],['sh512480','半导体ETF','#22c55e'],['sz399006','创业板指','#94a3b8']];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,
 legend:{data:S.map(x=>x[1]),top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:48,right:12,top:36,bottom:30},
 xAxis:{type:'category',data:N.d,boundaryGap:false,axisLabel:{color:'#7d8aa0',fontSize:9,interval:Math.floor(N.d.length/6)},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{scale:true,axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}x'},...SPL},
 series:S.map(x=>({name:x[1],type:'line',data:N[x[0]],symbol:'none',lineStyle:{width:x[0]==='self'?2:1.3,color:x[2]},itemStyle:{color:x[2]}}))});RO(ch)})();

(function(){const H=D.heat,ch=C('chHeat');if(!ch)return;
const names=H.map(x=>x.name).reverse(),same=H.map(x=>x.same).reverse(),nxt=H.map(x=>x.next).reverse();
const pts=[];same.forEach((v,i)=>pts.push([0,i,v]));nxt.forEach((v,i)=>pts.push([1,i,v]));
ch.setOption({animation:false,backgroundColor:'transparent',
 tooltip:{backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11},formatter:p=>names[p.value[1]]+'<br>'+(p.value[0]?'次日 corr ':'同日 corr ')+p.value[2]},
 grid:{left:110,right:60,top:26,bottom:24},
 xAxis:{type:'category',data:['同日 corr','次日 corr'],position:'top',axisLabel:{color:'#7d8aa0',fontSize:10},axisLine:AX.axisLine},
 yAxis:{type:'category',data:names,axisLabel:{color:'#7d8aa0',fontSize:9},axisLine:AX.axisLine},
 visualMap:{min:-0.1,max:0.5,orient:'horizontal',left:'center',bottom:0,calculable:false,textStyle:{color:'#7d8aa0',fontSize:9},
   inRange:{color:['#1d4ed8','#0e7490','#15803d','#facc15','#f05252']}},
 series:[{type:'heatmap',data:pts,label:{show:true,color:'#fff',fontSize:8,formatter:p=>p.value[2]},emphasis:{itemStyle:{borderColor:'#fff'}}}]});RO(ch)})();

(function(){const R=D.roll,ch=C('chRoll');if(!ch)return;
const S=[['sz002185','华天科技','#fbbf24'],['sz002156','通富微电','#60a5fa'],['sh512480','半导体ETF','#22c55e'],['sz399006','创业板指','#a78bfa'],['QQQ','QQQ','#94a3b8']];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,
 legend:{data:S.map(x=>x[1]),top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:28},
 xAxis:{type:'category',data:R.sz002185.d,axisLabel:{color:'#7d8aa0',fontSize:9,interval:Math.floor(R.sz002185.d.length/6)},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{min:-0.2,max:1,axisLabel:{color:'#7d8aa0',fontSize:10},...SPL},
 series:S.map(x=>({name:x[1],type:'line',data:R[x[0]].v,symbol:'none',lineStyle:{width:1.4,color:x[2]},itemStyle:{color:x[2]}}))});RO(ch)})();

function lagChart(id){const L=D.lag,ch=C(id);if(!ch)return;
const S=[['QQQ','QQQ','#94a3b8'],['华天科技','华天科技','#fbbf24'],['通富微电','通富微电','#60a5fa'],['半导体ETF','半导体ETF','#22c55e'],['创业板指','创业板指','#a78bfa']];
const lags=[-5,-4,-3,-2,-1,0,1,2,3,4,5];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis',axisPointer:{type:'shadow'}},
 legend:{data:S.map(x=>x[1]),top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:28},
 xAxis:{type:'category',data:lags.map(x=>'lag '+x),axisLabel:{color:'#7d8aa0',fontSize:9},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{min:-0.2,max:0.7,axisLabel:{color:'#7d8aa0',fontSize:10},...SPL},
 series:S.map(x=>({name:x[1],type:'bar',data:lags.map(l=>L[x[0]][String(l)]),itemStyle:{color:x[2]}}))});RO(ch)}
lagChart('chLag');lagChart('chLag2');

(function(){const F=D.fl,ch=C('chFlow');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis',axisPointer:{type:'shadow'},
  formatter:p=>{const i=p[0].dataIndex,x=F[i];return x.d+'<br>占比 '+(x.ratio*100).toFixed(1)+'%<br>净额 '+x.net+' 亿<br>开→收 '+x.intra+'%'}},
 legend:{data:['主力占比%','开盘→收%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:48,right:48,top:30,bottom:56},
 xAxis:{type:'category',data:F.map(x=>x.d.slice(5)),axisLabel:{color:'#7d8aa0',fontSize:9,rotate:45,interval:2},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:[{type:'value',axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},{type:'value',axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},splitLine:{show:false}}],
 series:[{name:'主力占比%',type:'bar',data:F.map(x=>+(x.ratio*100).toFixed(1)),itemStyle:{color:p=>p.value>=0?'#f05252':'#22c55e'}},
         {name:'开盘→收%',type:'line',yAxisIndex:1,data:F.map(x=>x.intra),symbol:'none',lineStyle:{width:1.5,color:'#fbbf24'}}]});RO(ch)})();

(function(){const Q=D.quint,ch=C('chFfq');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis',axisPointer:{type:'shadow'}},
 legend:{data:['开盘→收%','收阳率%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:48,right:48,top:30,bottom:30},
 xAxis:{type:'category',data:Q.map(x=>'Q'+x.q+' '+x.lo+'~'+x.hi),axisLabel:{color:'#7d8aa0',fontSize:9,rotate:15},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:[{type:'value',axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},{type:'value',min:0,max:100,axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},splitLine:{show:false}}],
 series:[{name:'开盘→收%',type:'bar',data:Q.map(x=>x.intra),itemStyle:{color:p=>p.value>=0?'#f05252':'#22c55e'}},
         {name:'收阳率%',type:'line',yAxisIndex:1,data:Q.map(x=>x.win),symbolSize:6,lineStyle:{color:'#fbbf24',width:2},itemStyle:{color:'#fbbf24'}}]});RO(ch)})();

(function(){const P=D.ffsc,ch=C('chFfsc');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',
 tooltip:{backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11},formatter:p=>'占比 '+p.value[0]+'% → 开→收 '+p.value[1]+'%'},
 grid:{left:48,right:16,top:20,bottom:34},
 xAxis:{type:'value',name:'主力占比%',nameTextStyle:{color:'#7d8aa0',fontSize:10},axisLabel:{color:'#7d8aa0',fontSize:9},splitLine:{lineStyle:{color:'#1f2937'}}},
 yAxis:{type:'value',name:'开→收%',nameTextStyle:{color:'#7d8aa0',fontSize:10},axisLabel:{color:'#7d8aa0',fontSize:9},...SPL},
 series:[{type:'scatter',data:P,symbolSize:5,itemStyle:{color:'#60a5fa',opacity:0.6}}]});RO(ch)})();

(function(){const B=D.bt,ch=C('chSig');if(!ch)return;
const names=['占比≥7%','占比≤−7%'],cols=['gap','intra','full','next_open','hold5'],lbl=['次日缺口','开→收','全日','开→次日开','开→持5日'];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis',axisPointer:{type:'shadow'}},
 legend:{data:lbl,top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:28},
 xAxis:{type:'category',data:names,axisLabel:{color:'#7d8aa0',fontSize:10},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},
 series:lbl.map((nm,i)=>({name:nm,type:'bar',data:[B.flow_hi[cols[i]].avg,B.flow_lo[cols[i]].avg],itemStyle:{color:['#60a5fa','#f05252','#fbbf24','#22c55e','#a78bfa'][i]}}))});RO(ch)})();

(function(){const k=D.kline.slice(-60),d=k.map(r=>r[0].slice(5)),amp=k.map((r,i)=>+( (r[3]-r[4])/(i?k[i-1][2]:r[2])*100 ).toFixed(2));
const ch=C('chT');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis'},grid:{left:44,right:12,top:26,bottom:44},
 xAxis:{type:'category',data:d,axisLabel:{color:'#7d8aa0',fontSize:9,rotate:45,interval:3},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},
 series:[{type:'bar',name:'日振幅%',data:amp,itemStyle:{color:'#fbbf24'}}]});RO(ch)})();

(function(){const M=[D.ma20s,D.ma60s],ch=C('chBt');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis',axisPointer:{type:'shadow'}},
 legend:{data:['策略净值','持有净值'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:28},
 xAxis:{type:'category',data:['MA20 择时','MA60 择时'],axisLabel:{color:'#7d8aa0',fontSize:10},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}x'},...SPL},
 series:[{name:'策略净值',type:'bar',data:M.map(x=>x.nav),itemStyle:{color:'#60a5fa'}},{name:'持有净值',type:'bar',data:M.map(x=>x.bh),itemStyle:{color:'#475569'}}]});RO(ch)})();

(function(){const B=D.bt.flow_lo,ch=C('chRev');if(!ch)return;
const lbl=['次日缺口','开→收','全日','开→次日开','开→持5日'],cols=['gap','intra','full','next_open','hold5'];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis',axisPointer:{type:'shadow'}},
 grid:{left:44,right:12,top:20,bottom:28},
 xAxis:{type:'category',data:lbl,axisLabel:{color:'#7d8aa0',fontSize:9},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},
 series:[{type:'bar',data:cols.map(c=>B[c].avg),itemStyle:{color:p=>p.value>=0?'#f05252':'#22c55e'}}]});RO(ch)})();

(function(){const B=D.big,ch=C('chBig');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{trigger:'axis',backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11}},
 legend:{data:['002119 涨幅%','前夜 QQQ%','主力占比%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:44,top:34,bottom:40},
 xAxis:{type:'category',data:B.map(x=>x.d.slice(2)),axisLabel:{color:'#7d8aa0',fontSize:8,interval:3},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:[{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},splitLine:{show:false}}],
 series:[{name:'002119 涨幅%',type:'bar',data:B.map(x=>x.pct),itemStyle:{color:p=>p.value>=15?'#f05252':'#f97316'}},
         {name:'前夜 QQQ%',type:'line',yAxisIndex:1,data:B.map(x=>x.qqq_prev),symbol:'none',lineStyle:{width:1.2,color:'#60a5fa'}},
         {name:'主力占比%',type:'bar',yAxisIndex:1,data:B.map(x=>x.ratio),itemStyle:{color:'rgba(168,85,247,0.45)'}}]});RO(ch)})();

(function(){const S=D.news.series,ch=C('chNews');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis'},
 legend:{data:['新闻条数','当日涨幅%','次日涨幅%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:40,right:40,top:34,bottom:44},
 xAxis:{type:'category',data:S.map(x=>x.d.slice(2)),axisLabel:{color:'#7d8aa0',fontSize:8,interval:Math.floor(S.length/8)},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:[{type:'value',axisLabel:{color:'#7d8aa0',fontSize:9},...SPL},{type:'value',axisLabel:{color:'#7d8aa0',fontSize:9,formatter:'{value}%'},splitLine:{show:false}}],
 series:[{name:'新闻条数',type:'bar',data:S.map(x=>x.n),itemStyle:{color:'#60a5fa'}},
  {name:'当日涨幅%',type:'line',yAxisIndex:1,data:S.map(x=>x.pct),symbol:'none',lineStyle:{width:1.4,color:'#f05252'}},
  {name:'次日涨幅%',type:'line',yAxisIndex:1,data:S.map(x=>x.nxt),symbol:'none',lineStyle:{width:1.2,color:'#22c55e'}}]});RO(ch)})();

function histChart(id, sets){
  const ch=C(id); if(!ch) return;
  const lo=-10, hi=10, step=1, nb=(hi-lo)/step;
  const cats=[...Array(nb)].map((_,i)=>lo+i);
  const series=sets.map(s=>{const b=new Array(nb).fill(0); s.vals.forEach(v=>{if(v<lo||v>=hi)return;b[Math.floor((v-lo)/step)]++}); return {name:s.name,type:'bar',data:b,itemStyle:{color:s.color}};});
  ch.setOption({animation:false,backgroundColor:'transparent',
    tooltip:{trigger:'axis',backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11}},
    legend:sets.length>1?{data:sets.map(x=>x.name),top:0,textStyle:{color:'#7d8aa0',fontSize:10}}:undefined,
    grid:{left:40,right:12,top:sets.length>1?30:16,bottom:34},
    xAxis:{type:'category',data:cats,axisLabel:{color:'#7d8aa0',fontSize:9,formatter:v=>v+'%'},axisLine:AX.axisLine,axisTick:AX.axisTick},
    yAxis:{type:'value',axisLabel:{color:'#7d8aa0',fontSize:9},...SPL},
    series:series}); RO(ch)};
(function(){const X=D.dist;
 histChart('chH1',[{name:'占比≥7% 次日缺口%',vals:X.up_gap.vals,color:'#60a5fa'},{name:'次日全日%',vals:X.up_fn.vals,color:'#f05252'},{name:'次日开→收%',vals:X.up_intra.vals,color:'#22c55e'}]);
 histChart('chH2',[{name:'占比≤−7% 次日缺口%',vals:X.dn_gap.vals,color:'#22c55e'}]);
 histChart('chH3',[{name:'占比≥7% 当日开→收%',vals:X.rup_intra.vals,color:'#f05252'}]);
 histChart('chH4',[{name:'高开·主力占比正%',vals:X.ho_pos.vals,color:'#f05252'},{name:'高开·主力占比负%',vals:X.ho_neg.vals,color:'#22c55e'}]);
})();
"""
D2 = dict(D); D2["news"] = NW
doc = ("<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
       "<title>002119 康强电子 · 单股量化研究</title>"
       f"<style>{CSS}</style></head><body>"
       + "\n".join(body) + f"<script>{ECH}</script><script>{JS.replace('__DATA__', json.dumps(D2, ensure_ascii=False, separators=(',', ':')))}</script></body></html>")
open("/root/tmp/002119/002119-v1.html", "w", encoding="utf-8").write(doc)
print("wrote", len(doc))
