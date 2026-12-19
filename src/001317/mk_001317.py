# -*- coding: utf-8 -*-
"""001317 三羊马 · 单股量化标准页（16 块，18 图）"""
import json, time, html

D = json.load(open("/root/tmp/001317/data.json", encoding="utf-8"))
XIT = json.load(open("/root/tmp/001317/exit.json", encoding="utf-8"))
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
body.append("<header><h1>001317 三羊马 · 单股量化研究</h1>")
body.append(f"<div class='sub'>日线 {K['start']} ~ {K['last']}（{K['n']} 根，baostock 全历史 + 12-18 腾讯 qt 快照）· 主力资金 {D['fl_range'][0]} ~ {D['fl_range'][1]}（新浪 MoneyFlow，{D['vars'][0]['n']} 日）<br>"
            f"同类 28 只：万林物流 / 音飞储存 / 飞马国际 / 长久物流 / 福然德 / 恒基达鑫 / 宏川智慧 / 东方嘉盛 / 申通快递 / 顺丰控股 / 韵达 / 华贸 / 中国外运 / 密尔克卫 / 嘉友国际 / 中创物流 / 西上海 / 原尚 / 保税科技 / 圆通 / 传化智联 / 怡亚通 / 今天国际 / 诺力 / 新宁 / 浙商中拓 + 创业板指 / 上证 + QQQ<br>"
            f"持有 东财 F10（{D['hdate']}）· 生成 {time.strftime('%Y-%m-%d %H:%M')} · 按 stock-quant-page 16 块标准</div></header>")
body.append("<div class='wrap'>")

# verdict
body.append("<section class='verdict' id='verdict'><div style='font-size:13px;color:#93c5fd;font-weight:600;margin-bottom:8px'>阶段结论 · 现在什么状态</div><div class='row'>")
body.append(f"<div class='vbox v-red'><div class='k'><span class='dot r'></span>信号</div><div class='v'>两连板 · 主力占比 37% → 8.8%</div><div class='n'>12-17 占比 37.2% 涨停，12-18 占比 8.8% 再涨停 · 历史 ≥7% 的 {D['rt']['sig']} 次当日开→收 +{D['rt']['oc']['avg']}%（胜 {D['rt']['oc']['win']}% t {D['rt']['oc']['t']}）</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>今日(12-18)</div><div class='v'>开 43.00 → 收 44.96（涨停）</div><div class='n'>高开 {T['gap']}% 后封板 · 开→收 +{T['intra']}% · 最低 42.00 · 换手 {T['turnover']}% · 额 {T['amount_yi']} 亿 · 振幅 {T['amp']}%</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>趋势</div><div class='v'>站 MA5/10/20 · 均线还在压</div><div class='n'>收 {K['close']} · MA5 {K['ma5']} · MA20 {K['ma20']} · MA60 {K['ma60']} · MA120 {K['ma120']} · MA250 {K['ma250']}</div></div>")
body.append(f"<div class='vbox v-grn'><div class='k'><span class='dot g'></span>动作</div><div class='v'>不追高 · 连板不接</div><div class='n'>距 52 周高 {K['hi52']} 跌 {K['dd_hi']}% · 20日 +{K['ret20']}% · 60日 {K['ret60']}% · 250日 +{K['ret250']}% · PE {E['pe']}</div></div>")
body.append(f"</div><div class='sub' style='margin-top:8px'>灯：主力占比 corr {D['corr_ratio']}（高开日 {D['corr_ratio_ho']}）当日有效、次日开 −{abs(D['rt']['next_open']['avg'])}% 无 t｜同类 28 只最高 corr 0.406（万林）弱｜QQQ corr 0.104 不跟美股｜大阳 58 次前夜 QQQ≥3% {sum(1 for x in D['big'] if (x['qqq_prev'] or 0) >= 3)} 次｜MA 择时跑输持有｜1 人持 58.65%、PE 392、Q3 净利 736 万</div></section>")

# 0 today
body.append("<section class='card' id='s0'><h2>0 · 今日验证：12-18 收盘 vs 历史信号</h2>"
            f"<table><thead><tr><th>项</th><th>今日实际</th><th>历史（主力占比≥7% 次日 n={D['bt']['flow_hi']['n']}）</th></tr></thead><tbody>")
body.append(f"<tr><td>开盘缺口</td><td class='up'>+{T['gap']}%</td><td>均 +{D['bt']['flow_hi']['gap']['avg']}%（胜 {D['bt']['flow_hi']['gap']['win']}%）</td></tr>")
body.append(f"<tr><td>开盘→收盘</td><td class='up'>+{T['intra']}%</td><td>均 +{D['bt']['flow_hi']['intra']['avg']}%（t {D['bt']['flow_hi']['intra']['t']}）</td></tr>")
body.append(f"<tr><td>全日涨跌</td><td class='up'>+{T['pct']}%</td><td>均 +{D['bt']['flow_hi']['full']['avg']}%</td></tr>")
body.append(f"<tr><td>开 / 高 / 低 / 收</td><td>{T['o']} / {T['h']} / {T['l']} / {T['c']}</td><td colspan='1'>最高 +{T['high_ret']}% → 收 {T['from_high']}%（封板收盘）</td></tr>")
body.append(f"<tr><td>成交额 / 换手</td><td>{T['amount_yi']} 亿 / {T['turnover']}%</td><td colspan='1'>量比 2.59 · 12-18 主力占比 8.8%（新浪已出）</td></tr></tbody></table>")
body.append("<div class='take'><b>今天是高开封板：</b>高开 5.21% 后直接封死到收盘。但主力占比≥7% 的信号，次日开→收均值只有 +0.14%（t 0.51）、胜 51%——<b>信号当日很强（开→收 +4.02% 胜 97%），隔夜就是抛硬币</b>。两连板后追高纯赌。</div></section>")

# ---- 16 出场 ----
body.append("<section class='card' id='s16'><h2>0.5 · 拿了什么时候出（出场规则）</h2>")
body.append("<table><thead><tr><th>卖法（涨停日收盘买入，n=57）</th><th>n</th><th>均值</th><th>中位</th><th>t</th><th>胜率</th></tr></thead><tbody>")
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
body.append(f"<div class='take'><b>默认卖法：</b>次日高开 &gt;5% 就开盘卖（{XIT['hi5_open']['n']} 次均 +{XIT['hi5_open']['avg']}% 胜 {XIT['hi5_open']['win']}%）；没高开就等：封板继续拿、断板当日收盘卖（持到断板均 +{XIT['hold_until_break']['avg']}% 中位 +{XIT['hold_until_break']['med']}%）。次日继续涨停 {XIT['next_limit_up']}/57、次日跌停 {XIT['next_limit_down']}/57；持 20 日中位转负 −{abs(XIT['hold20']['med'])}%，别恋战。</div></section>")

TOC = [("s0", "0 今日"), ("s16", "出场"), ("s1", "1 K线"), ("s2", "2 归一化"), ("s3", "3 相关性"), ("s4", "4 主力占比"), ("s5", "5 五档"),
       ("s6", "6 信号次日"), ("s7", "7 做T"), ("s8", "8 回测"), ("s9", "9 反向"), ("s10", "10 大阳"), ("s11", "11 领先滞后"),
       ("s12", "12 结论"), ("s13", "13 排雷"), ("s14", "14 变量库"), ("s15", "15 分布")]
body.append("<div class='toc'>" + "".join(f"<a href='#{i}'>{n}</a>" for i, n in TOC) + "</div>")

kpis = [("收盘", f"{K['close']}"), ("涨跌", f"+{K['pct']}%"), ("换手", f"{K['turn_last']}%"), ("成交额", f"{K['amt_last']} 亿"),
        ("20日", f"+{K['ret20']}%"), ("60日", f"{K['ret60']}%"), ("250日", f"+{K['ret250']}%"),
        ("距52周高", f"{K['dd_hi']}%"), ("52周高/低", f"{K['hi52']} / {K['lo52']}"),
        ("MA5/20/60", f"{K['ma5']} / {K['ma20']} / {K['ma60']}"), ("MA120/250", f"{K['ma120']} / {K['ma250']}"),
        ("年化波动20/60", f"{K['vol20']}% / {K['vol60']}%"), ("60日最大回撤", f"{K['mdd60']}%"), ("中位振幅", f"{K['amp_med']}%")]
body.append("<div class='kpis'>" + "".join(f"<div class='kpi'><span>{a}</span><b>{b}</b></div>" for a, b in kpis) + "</div>")

body.append("<section class='card' id='s1'><h2>1 · 日K + 均线</h2><div class='chart' id='chK'></div>")
body.append(f"<div class='take'>12-17、12-18 两连板，从 37.15 拉到 44.96（+21%）。但 52 周高 {K['hi52']}、MA60 {K['ma60']}、MA250 {K['ma250']} 全在头顶，60 日最大回撤 {K['mdd60']}%——这是小盘题材票的脉冲，不是趋势。</div></section>")

body.append("<section class='card' id='s2'><h2>2 · 同类归一化（250 日）</h2><div class='chart2' id='chNorm'></div>")
body.append("<div class='take'>250 日它跑赢了一堆同行（相对万林 +82%、飞马 +158% 那是飞马涨更多），但同类基本各走各的。这波两连板没有板块共振。</div></section>")

body.append("<section class='card' id='s3'><h2>3 · 相关性三图</h2>")
body.append("<h3>3.1 同日 / 次日 corr（热力图，28 同类 + QQQ）</h3><div class='chart2' id='chHeat'></div>")
body.append("<h3>3.2 60 日滚动相关</h3><div class='chart2' id='chRoll'></div>")
body.append("<h3>3.3 滞后互相关（lag −5~+5）</h3><div class='chart2' id='chLag'></div>")
body.append("<h3>3.4 同类明细（按 corr250 排）</h3><table><thead><tr><th>名称</th><th>corr250</th><th>corr60</th><th>beta</th><th>250日相对强弱</th></tr></thead><tbody>")
for p in D["peer"]:
    body.append(f"<tr><td>{p['name']} {p['code']}</td><td>{p['corr250']}</td><td>{p['corr60']}</td><td>{p['beta']}</td><td>{p['rs250']}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>拉了 28 只物流/仓储/快递同类，最高才 corr 0.406（万林物流）、0.397（音飞储存）、0.366（飞马国际）——全是小票之间的“情绪同频”，不是真联动。大盘权重顺丰 0.092、圆通 0.098 基本不相关。QQQ 0.104、lag 0 后立刻归零，不跟美股。</div></section>")

body.append("<section class='card' id='s4'><h2>4 · 主力资金占比（新浪 MoneyFlow）</h2><div class='chart' id='chFlow'></div>")
body.append(f"<div class='take'>12-17 占比 37.2%（净额 0.98 亿）、12-18 占比 8.8%（净额 0.44 亿）。全样本 corr(占比, 开盘→收) = {D['corr_ratio']}（t {D['vars'][0]['t']}）——比 000818 还高，这票主力占比对当日走势的解释力极强。</div></section>")

body.append("<section class='card' id='s5'><h2>5 · 高开日主力占比五分位</h2><div class='chart2' id='chFfq'></div><div class='chart2' id='chFfsc'></div>")
body.append("<table><thead><tr><th>档</th><th>占比区间</th><th>n</th><th>开盘→收</th><th>收阳率</th></tr></thead><tbody>")
for q in D["quint"]:
    body.append(f"<tr><td>Q{q['q']}</td><td>{q['lo']}% ~ {q['hi']}%</td><td>{q['n']}</td><td>{q['intra']}%</td><td>{q['win']}%</td></tr>")
body.append("</tbody></table>")
body.append("<div class='take'>更陡：Q1（−35.7~−11.5%）开→收 −2.95% 收阳率 0%；Q5（11.0~58.6%）+3.67% 收阳率 97%。今天占比 8.8% 落在 Q4（2.8~10.9%，+0.96% 胜 75%）——还在正区间，但不是最强的 Q5。</div></section>")

body.append("<section class='card' id='s6'><h2>6 · 信号次日反应：主力占比≥7% vs ≤−7%</h2><div class='chart2' id='chSig'></div>")
BH = D["bt"]["flow_hi"]; BL = D["bt"]["flow_lo"]
body.append("<table><thead><tr><th>信号</th><th>n</th><th>次日缺口</th><th>开→收</th><th>全日</th><th>开→次日开</th><th>开→持5日</th></tr></thead><tbody>")
for nm, B in (("占比≥7%", BH), ("占比≤−7%", BL)):
    body.append(f"<tr><td>{nm}</td><td>{B['n']}</td><td>{B['gap']['avg']}%（胜{B['gap']['win']}% t{B['gap']['t']}）</td><td>{B['intra']['avg']}%（t{B['intra']['t']}）</td><td>{B['full']['avg']}%</td><td>{B['next_open']['avg']}%（t{B['next_open']['t']}）</td><td>{B['hold5']['avg']}%（t{B['hold5']['t']}）</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'><b>信号只在当天有效：</b>≥7% 的 {D['rt']['sig']} 次，当日开→收 +{D['rt']['oc']['avg']}%（胜 {D['rt']['oc']['win']}% t {D['rt']['oc']['t']}），但次日缺口 +{BH['gap']['avg']}%（t {BH['gap']['t']}）、开→收 +{BH['intra']['avg']}%（t {BH['intra']['t']}）、持 5 日 {BH['hold5']['avg']}%——全不显著。反向 ≤−7% 的 {BL['n']} 次次日缺口 {BL['gap']['avg']}%（t {BL['gap']['t']}）低开显著，持 5 日 +{BL['hold5']['avg']}%（t {BL['hold5']['t']}）勉强有点回归。</div></section>")

body.append("<section class='card' id='s7'><h2>7 · 做 T：振幅 + −1.5% 挂单</h2><div class='chart2' id='chT'></div>")
TS = D["t_stats"]; IS = D["intra_stats"]
body.append(f"<table><thead><tr><th>口径（近 120 日）</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>−1.5% 挂单触发天数</td><td>{TS['touch']} / {TS['days']}（{TS['touch_rate']}%）</td></tr>"
            f"<tr><td>触发后平均收益</td><td>{TS['avg']}%（胜 {TS['win']}%）</td></tr>"
            f"<tr><td>全样本开盘→收</td><td>{IS['avg']}%（胜 {IS['win']}%）</td></tr>"
            f"<tr><td>近 60 日高开 / 低开 0.3% 以上</td><td>{D['gap_up']} 天 / {D['gap_dn']} 天</td></tr></tbody></table>")
body.append(f"<div class='take'>−1.5% 挂单触发率 {TS['touch_rate']}%，但触发后平均 {TS['avg']}%（胜 {TS['win']}%）——<b>触发就是继续跌，越接越低</b>。这票中位振幅 {K['amp_med']}%、波动大，T 不是不能做，但要等回踩确认，不能机械挂单接。</div></section>")

body.append("<section class='card' id='s8'><h2>8 · 回测：MA 择时 vs 持有（250 日）</h2><div class='chart2' id='chBt'></div>")
M20 = D["ma20s"]; M60 = D["ma60s"]
body.append(f"<table><thead><tr><th>策略</th><th>净值</th><th>持有</th><th>交易笔数</th><th>判决</th></tr></thead><tbody>"
            f"<tr><td>MA20 择时</td><td>{M20['nav']}x</td><td>{M20['bh']}x</td><td>{M20['trades']}</td><td><span class='tag dead'>dead</span> 无 t、单边样本</td></tr>"
            f"<tr><td>MA60 择时</td><td>{M60['nav']}x</td><td>{M60['bh']}x</td><td>{M60['trades']}</td><td><span class='tag dead'>dead</span> 无 t</td></tr></tbody></table>")
body.append(f"<div class='take'>MA20 {M20['nav']}x 打平持有 {M20['bh']}x，MA60 {M60['nav']}x 直接腰斩——这票均线择时没用，不显著不进实盘。</div></section>")

body.append("<section class='card' id='s9'><h2>9 · 反向信号：主力占比 ≤ −7%</h2><div class='chart2' id='chRev'></div>")
body.append(f"<div class='take'>{BL['n']} 次，次日缺口 {BL['gap']['avg']}%（t {BL['gap']['t']}，低开显著），开→收 +{BL['intra']['avg']}% 不显著，持 5 日 +{BL['hold5']['avg']}%（t {BL['hold5']['t']}）——流出后有一点点修复倾向，但 t 不够，只能当参考。</div></section>")

body.append("<section class='card' id='s10'><h2>10 · 历史大阳（≥+9.8%）对照</h2><div class='chart2' id='chBig'></div>")
BG = D["big"]
qq3 = sum(1 for x in BG if (x["qqq_prev"] or 0) >= 3); rt7 = sum(1 for x in BG if (x["ratio"] or 0) >= 7)
body.append(f"<table><thead><tr><th>统计</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>大阳总次数</td><td>{len(BG)}</td></tr>"
            f"<tr><td>前夜 QQQ ≥ 3%</td><td>{qq3} 次</td></tr>"
            f"<tr><td>当日主力占比 ≥ 7%</td><td>{rt7} 次（{round(rt7/len(BG)*100)}%）</td></tr>"
            f"<tr><td>最近 3 次</td><td>" + " · ".join(f"{x['d'][5:]}（QQQ {x['qqq_prev']}%、占比 {x['ratio']}%）" for x in BG[-3:]) + "</td></tr></tbody></table>")
body.append("<div class='take'>大阳和美股没关系（前夜 QQQ≥3% 只有 4 次），一半多是主力资金自己拉的（占比≥7% 占 38%）。这票是大股东持股 58.65% 的迷你盘，拉板成本低。</div></section>")

body.append("<section class='card' id='s11'><h2>11 · 领先滞后互相关</h2><div class='chart2' id='chLag2'></div>")
body.append("<div class='take'>lag −1 到 0 只有 0.11/0.10，lag +1 掉到 0.04——没有可交易的领先关系，别指望看别的票提前预判它。</div></section>")

body.append("<section class='card' id='s12'><h2>12 · 结论：评分卡 + 漏斗 + 方案</h2>")
body.append("<h3>12.1 五维评分卡（0~100，人工示意）</h3><table><thead><tr><th>维度</th><th>分</th><th>依据</th></tr></thead><tbody>"
            f"<tr><td>信号强度</td><td>90</td><td>主力占比≥7% 当日开→收 +{D['rt']['oc']['avg']}% t {D['rt']['oc']['t']} 胜 {D['rt']['oc']['win']}%</td></tr>"
            f"<tr><td>信号持久性</td><td>25</td><td>次日缺口 {BH['gap']['avg']}% t {BH['gap']['t']}、开→收 {BH['intra']['avg']}% t {BH['intra']['t']}，隔夜无优势</td></tr>"
            f"<tr><td>趋势位置</td><td>35</td><td>站 MA5/20，但 MA60 {K['ma60']}、MA250 {K['ma250']} 压顶，距高 {K['dd_hi']}%</td></tr>"
            f"<tr><td>筹码/基本面</td><td>20</td><td>PE {E['pe']}、Q3 净利 736 万、2025 亏 854 万、1 人持 58.65%</td></tr>"
            f"<tr><td>同类联动</td><td>35</td><td>28 只同类最高 corr 0.406，板块没共振</td></tr></tbody></table>")
body.append("<h3>12.2 六步决策漏斗</h3><table><thead><tr><th>步</th><th>检查</th><th>结果</th></tr></thead><tbody>"
            "<tr><td>1</td><td>有没有信号</td><td>有：12-17 占比 37.2%、12-18 占比 8.8%、两连板</td></tr>"
            f"<tr><td>2</td><td>信号可靠吗</td><td>占比 corr {D['corr_ratio']} t {D['vars'][0]['t']}，可靠</td></tr>"
            f"<tr><td>3</td><td>能不能吃隔夜</td><td>不能：次日缺口 {BH['gap']['avg']}% t {BH['gap']['t']}、开→收 {BH['intra']['avg']}% t {BH['intra']['t']}</td></tr>"
            f"<tr><td>4</td><td>趋势位置</td><td>MA60 {K['ma60']} 在上方，反弹非反转</td></tr>"
            "<tr><td>5</td><td>排雷</td><td>PE 392、无龙虎榜、QFII 小仓、1 人 58.65%、小盘易被砸</td></tr>"
            "<tr><td>6</td><td>结论</td><td>只做当日、不追连板、轻仓</td></tr></tbody></table>")
body.append("<h3>12.3 方案表（按可行性排）</h3><table><thead><tr><th>方案</th><th>做法</th><th>风险</th></tr></thead><tbody>"
            "<tr><td>① 回踩做T（推荐）</td><td>不追两连板。等断板后回踩 MA5 40 附近 / MA20 38.1 附近，小仓底仓，分时确认再动</td><td>小盘迷你盘，断板容易直接跌停（前有 −9.25% 例子）</td></tr>"
            "<tr><td>② 开盘 10 分钟看主力占比过滤</td><td>只有占比 ≥ 7%（Q5）才碰；Q1（−11.5% 以下）直接放弃</td><td>新浪占比盘中不出，要等收盘后</td></tr>"
            "<tr><td>③ 不做</td><td>PE 392、刚扭亏、1 人 58.65%，不是配置票</td><td>错过情绪溢价</td></tr></tbody></table>")
body.append("<div class='take'><b>结论：</b>数据支持的是“当日强、隔夜抛硬币、基本面薄、高度控盘”。要做只做方案①的断板回踩小仓，别在涨停板上接。</div></section>")


body.append("<section class='card' id='s13'><h2>13 · 排雷：公司层 / 筹码层 / 情绪层</h2>")
HN = E["holder_num"]
body.append(f"<h3>13.1 股东户数（{HN['date']}）</h3><table><thead><tr><th>项</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>股东户数</td><td>{HN['num']}（上期 {HN['pre']}，{HN['chg']}%）</td></tr>"
            f"<tr><td>人均持股</td><td>{HN['avg']} 股</td></tr></tbody></table>")
body.append("<h3>13.2 十大流通股东</h3><table><thead><tr><th>股东</th><th>占流通%</th><th>变化</th></tr></thead><tbody>")
for h in D["holders"]:
    body.append(f"<tr><td>{esc(h['name'][:34])}</td><td>{h['pct']}%</td><td>{h['chg']}</td></tr>")
body.append("</tbody></table>")
body.append("<h3>13.3 机构持仓</h3><table><thead><tr><th>报告期</th><th>类型</th><th>家数</th><th>万股</th><th>占流通%</th><th>变化</th></tr></thead><tbody>")
for o in E["org"]:
    body.append(f"<tr><td>{o['date']}</td><td>{o['type']}</td><td>{o['n']}</td><td>{o['shares']}</td><td>{o['free_pct']}%</td><td>{o['chg']} {o['chg_num']} 万股</td></tr>")
body.append("</tbody></table>")
rzline = "无两融数据" if not E.get("rz") else f"融资余额 {E['rz']['rzye']} 亿（占流通 {E['rz']['zzb']}%）· 融券 {E['rz']['rqye']} 亿"
body.append(f"<h3>13.4 两融 / 大宗 / 质押 / 龙虎榜</h3><table><tbody>"
            f"<tr><td>两融</td><td>{rzline}</td></tr>"
            f"<tr><td>大宗交易</td><td>最近 {E['block'][0]['date']} · {E['block'][0]['price']} 元 · 折价 {E['block'][0]['prem']}% · {E['block'][0]['amt']} 万</td></tr>"
            f"<tr><td>股权质押</td><td>最后记录 {E['pledge_last'][0]['date']}（{E['pledge_last'][0]['ratio']}%）</td></tr>"
            f"<tr><td>龙虎榜</td><td>{esc(E['lhb_note'])}</td></tr>"
            f"<tr><td>估值 / 资金（12-18）</td><td>PE 动态 {E['pe']} · 超大单流入 {E['super_in']} 亿 / 流出 {E['super_out']} 亿 · 主力流入 {E['prime_in']} 亿</td></tr></tbody></table>")
body.append("<h3>13.5 业绩预告</h3><table><thead><tr><th>报告期</th><th>公告</th><th>类型</th><th>内容</th></tr></thead><tbody>")
for p in E["predict"]:
    body.append(f"<tr><td>{p['report']}</td><td>{p['notice']}</td><td>{p['type']}</td><td style='white-space:normal'>{esc(p['txt'])}</td></tr>")
body.append("</tbody></table>")
body.append("<h3>13.6 财务</h3><table><thead><tr><th>报告期</th><th>ROE%</th><th>净利(亿)</th><th>营收(亿)</th><th>EPS</th></tr></thead><tbody>")
for d_, f in D["fin"].items():
    body.append(f"<tr><td>{d_}</td><td>{f['roe']}</td><td>{round(float(f['net'])/1e8,2)}</td><td>{round(float(f['rev'])/1e8,2)}</td><td>{f['eps']}</td></tr>")
body.append("</tbody></table>")
body.append("<div class='take'>筹码端：1 个自然人邱红阳持 58.65% 流通股，绝对控盘；十大流通股东里全是 QFII 小仓（巴克莱、中信香港、美林、高盛、JPM）加散户，基金几乎没了（0.14%）。公司端：2025 年亏 854 万、2026 Q3 净利 736 万刚扭亏，PE 392 是纯估值泡沫。质押 7.82%（2025-10），大宗 2025-07 在 45.35 元成交过。</div></section>")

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
body.append("<div class='take'>均值会被尾部拉偏：占比≥7% 次日开→收均值 +0.14% 中位 +0.06%、51% 正——真就是抛硬币；高开日主力占比正 均值 +1.58% 胜 67%，负 −2.76% 胜 13%（跟 000818 同结构）。</div></section>")

body.append("</div><footer>001317 三羊马 · 数据：baostock 全历史 + 腾讯 qt 快照 12-18 + 新浪 MoneyFlow + 东财 datacenter F10 · 按 stock-quant-page 标准 · mk_001317.py + staticify.py</footer>")

JS = r"""
const D = __DATA__;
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
const S=[['self','001317','#f472b6'],['sz002930','宏川智慧','#fbbf24'],['sz002889','东方嘉盛','#60a5fa'],['sz002468','申通快递','#22c55e'],['sz002352','顺丰控股','#a78bfa'],['sz399006','创业板指','#94a3b8']];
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
const S=[['sz002930','宏川智慧','#fbbf24'],['sz002889','东方嘉盛','#60a5fa'],['sz002468','申通快递','#22c55e'],['sz399006','创业板指','#a78bfa'],['QQQ','QQQ','#94a3b8']];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,
 legend:{data:S.map(x=>x[1]),top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:28},
 xAxis:{type:'category',data:R.sz002930.d,axisLabel:{color:'#7d8aa0',fontSize:9,interval:Math.floor(R.sz002930.d.length/6)},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{min:-0.2,max:1,axisLabel:{color:'#7d8aa0',fontSize:10},...SPL},
 series:S.map(x=>({name:x[1],type:'line',data:R[x[0]].v,symbol:'none',lineStyle:{width:1.4,color:x[2]},itemStyle:{color:x[2]}}))});RO(ch)})();

function lagChart(id){const L=D.lag,ch=C(id);if(!ch)return;
const S=[['QQQ','QQQ','#94a3b8'],['宏川智慧','宏川智慧','#fbbf24'],['东方嘉盛','东方嘉盛','#60a5fa'],['申通快递','申通快递','#22c55e'],['创业板指','创业板指','#a78bfa']];
const lags=[-5,-4,-3,-2,-1,0,1,2,3,4,5];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis',axisPointer:{type:'shadow'}},
 legend:{data:S.map(x=>x[1]),top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:28},
 xAxis:{type:'category',data:lags.map(x=>'lag '+x),axisLabel:{color:'#7d8aa0',fontSize:9},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{min:-0.2,max:0.5,axisLabel:{color:'#7d8aa0',fontSize:10},...SPL},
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
 legend:{data:['001317 涨幅%','前夜 QQQ%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:44,top:34,bottom:40},
 xAxis:{type:'category',data:B.map(x=>x.d.slice(2)),axisLabel:{color:'#7d8aa0',fontSize:8,interval:3},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:[{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},splitLine:{show:false}}],
 series:[{name:'001317 涨幅%',type:'bar',data:B.map(x=>x.pct),itemStyle:{color:p=>p.value>=15?'#f05252':'#f97316'}},
         {name:'前夜 QQQ%',type:'line',yAxisIndex:1,data:B.map(x=>x.qqq_prev),symbol:'none',lineStyle:{width:1.2,color:'#60a5fa'}}]});RO(ch)})();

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
doc = ("<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
       "<title>001317 三羊马 · 单股量化研究</title>"
       f"<style>{CSS}</style></head><body>"
       + "\n".join(body) + f"<script>{ECH}</script><script>{JS.replace('__DATA__', json.dumps(D, ensure_ascii=False, separators=(',', ':')))}</script></body></html>")
open("/root/tmp/001317/001317-v1.html", "w", encoding="utf-8").write(doc)
print("wrote", len(doc))
