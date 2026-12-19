# -*- coding: utf-8 -*-
"""000586 汇源通信 · 单股量化标准页（16 块，18 图）"""
import json, time, html

D = json.load(open("/root/tmp/000586/data.json", encoding="utf-8"))
XIT = json.load(open("/root/tmp/000586/exit.json", encoding="utf-8"))
NW = json.load(open("/root/tmp/000586/news.json", encoding="utf-8"))
MIC = json.load(open("/root/tmp/000586/micro/micro2.json", encoding="utf-8"))
M5 = json.load(open("/root/tmp/000586/micro/m5_1218.json", encoding="utf-8"))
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
.sums{background:#151b24;border:1px solid #1f2937;border-radius:12px;padding:12px 14px;margin:0 0 16px}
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
body = []
body.append("<header><h1>000586 汇源通信 · 单股量化研究</h1>")
body.append(f"<div class='sub'>日线 {K['start']} ~ {K['last']}（{K['n']} 根，baostock 全历史）· 主力资金 {D['fl_range'][0]} ~ {D['fl_range'][1]}（新浪 MoneyFlow，{D['vars'][0]['n']} 日）<br>"
            "同类 16 只：中际旭创 / 新易盛 / 天孚通信 / 亨通光电 / 中天科技 / 光迅科技 / 烽火通信 / 日海智能 / 移远通信 / 星网锐捷 / 东信和平 / 恒宝股份 / 春兴精工 / 通信ETF + 创业板指 / 上证指数 + QQQ<br>"
            f"股东 东财 F10（{D['hdate']}）· 龙虎榜 astock.lhb · 生成 {time.strftime('%Y-%m-%d %H:%M')} · 按 stock-quant-page 19 块标准</div></header>")
body.append("<div class='wrap'>")

# verdict
body.append("<section class='verdict' id='verdict'><div style='font-size:13px;color:#93c5fd;font-weight:600;margin-bottom:8px'>阶段结论 · 现在什么状态</div><div class='row'>")
body.append(f"<div class='vbox v-red'><div class='k'><span class='dot r'></span>信号</div><div class='v'>3 连板 · T 字回封</div><div class='n'>12-16 首板 → 12-17 一字板 → 12-18 高开 +{T['gap']}% 炸到 {T['l']} 回封 · 占比 25.3%（净额 1.47 亿）· 历史 ≥7% 的 {D['rt']['sig']} 次当日开→收 +{D['rt']['oc']['avg']}%（胜 {D['rt']['oc']['win']}% t {D['rt']['oc']['t']}，含首板）</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>今日(12-18)</div><div class='v'>开 12.38 → 收 12.39（涨停）</div><div class='n'>高开 {T['gap']}% · 开→收 +{T['intra']}% · 最低 {T['l']}（炸板 −6.3%）· 收在最高 · 换手 {T['turnover']}% · 额 {T['amount_yi']} 亿 · 振幅 {T['amp']}%</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>趋势</div><div class='v'>站回全部均线 · 仅 MA250 压</div><div class='n'>收 {K['close']} · MA5 {K['ma5']} · MA20 {K['ma20']} · MA60 {K['ma60']} · MA120 {K['ma120']} · MA250 {K['ma250']} · 距 52 周高 {K['hi52']} 跌 {K['dd_hi']}%</div></div>")
body.append(f"<div class='vbox v-grn'><div class='k'><span class='dot g'></span>动作</div><div class='v'>不追板 · 高开>5% 就出</div><div class='n'>次日缺口 +{D['bt']['flow_hi']['gap']['avg']}%（t {D['bt']['flow_hi']['gap']['t']}）、开→收 {D['bt']['flow_hi']['intra']['avg']}%（t {D['bt']['flow_hi']['intra']['t']}）· PE {E['pe']}（Q3 亏）· 20日 +{K['ret20']}% · 250日 {K['ret250']}%</div></div>")
body.append(f"</div><div class='sub' style='margin-top:8px'>灯：主力占比 corr {D['corr_ratio']}（高开日 {D['corr_ratio_ho']}）只解释当天｜同类 16 只最高 corr 0.555（亨通）/ 0.545（中天）/ 0.526（烽火）· 通信ETF 0.28｜QQQ corr 0.161 不跟美股｜大阳 {len(D['big'])} 次前夜 QQQ≥3% {sum(1 for x in D['big'] if (x['qqq_prev'] or 0) >= 3)} 次｜MA20 择时 {D['ma20s']['nav']}x vs 持有 {D['ma20s']['bh']}x（无 t）｜PE {E['pe']}（2026 Q3 亏 1832 万）、质押 {E['pledge_last'][0]['ratio']}%、近 120 天 1 次龙虎榜净卖 {abs(E['lhb']['inst_net'])} 亿</div></section>")

# ===== 首屏板块结论索引（点一条跳一块） =====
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
    ("s17", "公告", "n", "无方向", f"有公告日 {NW['ann']['t']['avg']}% t {NW['ann']['t']['t']}，只是披露节奏"),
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

# 0 today
body.append("<section class='card' id='s0'><h2>0 · 今日验证：12-18 收盘 vs 历史信号</h2>"
            f"<table><thead><tr><th>项</th><th>今日实际</th><th>历史（主力占比≥7% 次日 n={D['bt']['flow_hi']['n']}）</th></tr></thead><tbody>")
body.append(f"<tr><td>开盘缺口</td><td class='up'>+{T['gap']}%</td><td>均 +{D['bt']['flow_hi']['gap']['avg']}%（胜 {D['bt']['flow_hi']['gap']['win']}% t {D['bt']['flow_hi']['gap']['t']}）</td></tr>")
body.append(f"<tr><td>开盘→收盘</td><td class='up'>+{T['intra']}%</td><td>均 {D['bt']['flow_hi']['intra']['avg']}%（t {D['bt']['flow_hi']['intra']['t']}）</td></tr>")
body.append(f"<tr><td>全日涨跌</td><td class='up'>+{T['pct']}%</td><td>均 +{D['bt']['flow_hi']['full']['avg']}%</td></tr>")
body.append(f"<tr><td>开 / 高 / 低 / 收</td><td>{T['o']} / {T['h']} / {T['l']} / {T['c']}</td><td>收在最高 · 从最高回撤 {T['from_high']}%</td></tr>")
body.append(f"<tr><td>成交额 / 换手</td><td>{T['amount_yi']} 亿 / {T['turnover']}%</td><td>12-18 主力占比 25.3%（净额 1.47 亿）· 12-17 一字板占比 −94.8%</td></tr></tbody></table>")
body.append(f"<div class='take'><b>今天是 T 字板：</b>高开 9.95% 顶板，盘中炸板到 11.62（−6.3%）再回封 12.39；占比 25.3%、净额 1.47 亿，但主力净额 −0.44 亿（超大单流入 1.12/流出 1.30 亿）。历史上占比≥7% 的 {D['rt']['sig']} 次，当日开→收 +{D['rt']['oc']['avg']}% 胜 {D['rt']['oc']['win']}%——<b>信号只对当天</b>；次日缺口 +{D['bt']['flow_hi']['gap']['avg']}%（t {D['bt']['flow_hi']['gap']['t']}）、开→收 {D['bt']['flow_hi']['intra']['avg']}%（t {D['bt']['flow_hi']['intra']['t']}）——<b>隔夜不显著</b>。涨停后次日 20/54 继续涨停、5/54 直接跌停，开盘均 +2.36%（胜 59%）——三连板后是分叉。</div></section>")

# 0.5 出场
body.append("<section class='card' id='s05'><h2>0.5 · 拿了什么时候出（出场规则）</h2>")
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
body.append(f"<div class='take'><b>默认卖法：</b>次日高开 &gt;5% 就开盘卖（{XIT['hi5_open']['n']} 次均 +{XIT['hi5_open']['avg']}% 胜 {XIT['hi5_open']['win']}%）；<b>没高开就别等</b>——开盘卖均 {XIT['lo5_open']['avg']}%（胜 {XIT['lo5_open']['win']}%）、收盘卖 {XIT['lo5_close']['avg']}%（胜 {XIT['lo5_close']['win']}%）。次日继续涨停 {XIT['next_limit_up']}/{XIT['next_open']['n']}、跌停 {XIT['next_limit_down']}/{XIT['next_open']['n']}；持到断板中位 {XIT['hold_until_break']['med']}%（均只 {XIT['hold_until_break_days']} 天）、跌 MA5 卖中位 {XIT['ma5_break']['med']}%、持 10 日 {XIT['hold10']['avg']}% / 20 日 {XIT['hold20']['avg']}%——<b>别恋战</b>。</div></section>")

TOC = [("s0", "0 今日"), ("s05", "出场"), ("s1", "1 K线"), ("s2", "2 归一化"), ("s3", "3 相关性"), ("s4", "4 主力占比"), ("s5", "5 五档"),
       ("s6", "6 信号次日"), ("s7", "7 做T"), ("s8", "8 回测"), ("s9", "9 反向"), ("s10", "10 大阳"), ("s11", "11 领先滞后"),
       ("s12", "12 结论"), ("s13", "13 排雷"), ("s14", "14 变量库"), ("s15", "15 分布"), ("s16", "16 新闻"), ("s17", "17 公告"), ("s18", "18 分层温度"), ("s19", "19 席位"), ("s20", "20 盘口")]
body.append("<div class='toc'>" + "".join(f"<a href='#{i}'>{n}</a>" for i, n in TOC) + "</div>")

kpis = [("收盘", f"{K['close']}"), ("涨跌", f"+{K['pct']}%"), ("换手", f"{K['turn_last']}%"), ("成交额", f"{K['amt_last']} 亿"),
        ("20日", f"+{K['ret20']}%"), ("60日", f"{K['ret60']}%"), ("250日", f"{K['ret250']}%"),
        ("距52周高", f"{K['dd_hi']}%"), ("52周高/低", f"{K['hi52']} / {K['lo52']}"),
        ("MA5/20/60", f"{K['ma5']} / {K['ma20']} / {K['ma60']}"), ("MA120/250", f"{K['ma120']} / {K['ma250']}"),
        ("年化波动20/60", f"{K['vol20']}% / {K['vol60']}%"), ("60日最大回撤", f"{K['mdd60']}%"), ("中位振幅", f"{K['amp_med']}%")]
body.append("<div class='kpis'>" + "".join(f"<div class='kpi'><span>{a}</span><b>{b}</b></div>" for a, b in kpis) + "</div>")

body.append("<section class='card' id='s1'><h2>1 · 日K + 均线</h2><div class='chart' id='chK'></div>")
body.append(f"<div class='take'>从 11 月底 8.5 附近 3 连板带到 12.39（20 日 +{K['ret20']}%）：12-16 首板 +9.99%、12-17 一字板 +9.96%（换手 4.34%）、12-18 T 字板 +10.04%（换手 24.96%）。站上 MA60 {K['ma60']}、MA120 {K['ma120']}，唯一压力 MA250 {K['ma250']}，距 52 周高 {K['hi52']} 还差 {K['dd_hi']}%；60 日最大回撤 {K['mdd60']}%。连板加速段，不是趋势段。</div></section>")

body.append("<section class='card' id='s2'><h2>2 · 同类归一化（250 日）</h2><div class='chart2' id='chNorm'></div>")
body.append("<div class='take'>250 日它 −7.2%，同类里居中偏强：弱于新易盛 +86.2%、天孚 +42.6%，强于亨通 −51.7%、中天 −31.6%、光迅 −41.8%——分化极大。<b>它不是板块龙头却 3 连板</b>——纯资金炒作，不是基本面跟随。</div></section>")

body.append("<section class='card' id='s3'><h2>3 · 相关性三图</h2>")
body.append("<h3>3.1 同日 / 次日 corr（热力图，16 同类 + QQQ）</h3><div class='chart2' id='chHeat'></div>")
body.append("<h3>3.2 60 日滚动相关</h3><div class='chart2' id='chRoll'></div>")
body.append("<h3>3.3 滞后互相关（lag −5~+5）</h3><div class='chart2' id='chLag'></div>")
body.append("<h3>3.4 同类明细（按 corr250 排）</h3><table><thead><tr><th>名称</th><th>corr250</th><th>corr60</th><th>beta</th><th>250日相对强弱</th></tr></thead><tbody>")
for p in D["peer"]:
    body.append(f"<tr><td>{p['name']} {p['code']}</td><td>{p['corr250']}</td><td>{p['corr60']}</td><td>{p['beta']}</td><td>{p['rs250']}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>16 只通信/光模块/专网同类：最高 corr 0.555（亨通光电）、0.545（中天科技）、0.526（烽火通信）、0.488 上证；光模块中际旭创 0.37。次日 corr 全是 0 或负（−0.04~0.01）——同日共振、次日不传。通信ETF 同日 0.28 / corr60 0.658（最近更粘）；QQQ 同日 0.161、lag+1 0.046——不跟美股。</div></section>")

body.append("<section class='card' id='s4'><h2>4 · 主力资金占比（新浪 MoneyFlow）</h2><div class='chart' id='chFlow'></div>")
body.append(f"<div class='take'>12-18 占比 25.3%（净额 1.47 亿）、12-17 一字板 −94.8%、12-16 42.8%、12-15 −1.3%。全样本 corr(占比, 开盘→收) = {D['corr_ratio']}（t {D['vars'][0]['t']}，n {D['vars'][0]['n']}）——<b>占比越高当日越强</b>；今天 25.3% 落在 Q5 中下部（14.2~96.6），主力净额 −0.44 亿。收盘后才有的数，只能做纪律：占比转负别接。</div></section>")

body.append("<section class='card' id='s5'><h2>5 · 高开日主力占比五分位</h2><div class='chart2' id='chFfq'></div><div class='chart2' id='chFfsc'></div>")
body.append("<table><thead><tr><th>档</th><th>占比区间</th><th>n</th><th>开盘→收</th><th>收阳率</th></tr></thead><tbody>")
for q in D["quint"]:
    body.append(f"<tr><td>Q{q['q']}</td><td>{q['lo']}% ~ {q['hi']}%</td><td>{q['n']}</td><td>{q['intra']}%</td><td>{q['win']}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>高开日（gap&gt;0.3%）按主力占比分五档：Q1（{D['quint'][0]['lo']}~{D['quint'][0]['hi']}%）开→收 {D['quint'][0]['intra']}% 收阳率 {D['quint'][0]['win']}%、Q2 {D['quint'][1]['intra']}% 收阳率 {D['quint'][1]['win']}%；Q3 才转正 {D['quint'][2]['intra']}%（{D['quint'][2]['win']}%）；Q4 {D['quint'][3]['intra']}%（{D['quint'][3]['win']}%）；Q5（{D['quint'][4]['lo']}~{D['quint'][4]['hi']}%）+{D['quint'][4]['intra']}% 收阳率 {D['quint'][4]['win']}%。<b>今天 25.3% 在 Q5 中下部</b>。</div></section>")

body.append("<section class='card' id='s6'><h2>6 · 信号次日反应：主力占比≥7% vs ≤−7%</h2><div class='chart2' id='chSig'></div>")
BH = D["bt"]["flow_hi"]; BL = D["bt"]["flow_lo"]
body.append("<table><thead><tr><th>信号</th><th>n</th><th>次日缺口</th><th>开→收</th><th>全日</th><th>开→次日开</th><th>开→持5日</th></tr></thead><tbody>")
for nm, B in (("占比≥7%", BH), ("占比≤−7%", BL)):
    body.append(f"<tr><td>{nm}</td><td>{B['n']}</td><td>{B['gap']['avg']}%（胜{B['gap']['win']}% t{B['gap']['t']}）</td><td>{B['intra']['avg']}%（t{B['intra']['t']}）</td><td>{B['full']['avg']}%</td><td>{B['next_open']['avg']}%（t{B['next_open']['t']}）</td><td>{B['hold5']['avg']}%（t{B['hold5']['t']}）</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'><b>信号只在当天有效：</b>≥7% 的 {D['rt']['sig']} 次，当日开→收 +{D['rt']['oc']['avg']}%（胜 {D['rt']['oc']['win']}% t {D['rt']['oc']['t']}）；次日缺口 +{BH['gap']['avg']}%（t {BH['gap']['t']} 边缘）、开→收 {BH['intra']['avg']}%（t {BH['intra']['t']}）、全日 +{BH['full']['avg']}%（t {BH['full']['t']}）、持 5 日 +{BH['hold5']['avg']}%（t {BH['hold5']['t']}）——<b>次日全不显著</b>。反向 ≤−7% 的 {BL['n']} 次次日缺口 {BL['gap']['avg']}%（t {BL['gap']['t']}）、开→收 +{BL['intra']['avg']}%（t {BL['intra']['t']}）、持 5 日 +{BL['hold5']['avg']}%（t {BL['hold5']['t']}）——<b>流出后小修复但不显著</b>。</div></section>")

body.append("<section class='card' id='s7'><h2>7 · 做 T：振幅 + −1.5% 挂单</h2><div class='chart2' id='chT'></div>")
TS = D["t_stats"]; IS = D["intra_stats"]
body.append(f"<table><thead><tr><th>口径（近 120 日）</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>−1.5% 挂单触发天数</td><td>{TS['touch']} / {TS['days']}（{TS['touch_rate']}%）</td></tr>"
            f"<tr><td>触发后平均收益</td><td>{TS['avg']}%（胜 {TS['win']}%）</td></tr>"
            f"<tr><td>全样本开盘→收</td><td>{IS['avg']}%（胜 {IS['win']}%）</td></tr>"
            f"<tr><td>近 60 日高开 / 低开 0.3% 以上</td><td>{D['gap_up']} 天 / {D['gap_dn']} 天</td></tr></tbody></table>")
body.append(f"<div class='take'>−1.5% 挂单触发率 {TS['touch_rate']}%，触发后平均 {TS['avg']}%（胜 {TS['win']}%）——基本零期望。中位振幅 {K['amp_med']}%，波动中等；要做只能等炸板回封的分时（今天 11.62→12.39 有 6.6% 空间），不是挂单活。</div></section>")

body.append("<section class='card' id='s8'><h2>8 · 回测：MA 择时 vs 持有（250 日）</h2><div class='chart2' id='chBt'></div>")
M20 = D["ma20s"]; M60 = D["ma60s"]
body.append(f"<table><thead><tr><th>策略</th><th>净值</th><th>持有</th><th>交易笔数</th><th>判决</th></tr></thead><tbody>"
            f"<tr><td>MA20 择时</td><td>{M20['nav']}x</td><td>{M20['bh']}x</td><td>{M20['trades']}</td><td><span class='tag dead'>dead</span> 无 t、单边样本</td></tr>"
            f"<tr><td>MA60 择时</td><td>{M60['nav']}x</td><td>{M60['bh']}x</td><td>{M60['trades']}</td><td><span class='tag dead'>dead</span> 无 t</td></tr></tbody></table>")
body.append(f"<div class='take'>MA20 {M20['nav']}x 跑赢持有 {M20['bh']}x（{M20['trades']} 笔）——250 日持有是亏的，MA20 择时躲掉大部分下跌，但无 t、单边估计，dead，不进实盘。</div></section>")

body.append("<section class='card' id='s9'><h2>9 · 反向信号：主力占比 ≤ −7%</h2><div class='chart2' id='chRev'></div>")
body.append(f"<div class='take'>{BL['n']} 次，次日缺口 {BL['gap']['avg']}%（t {BL['gap']['t']}），开→收 +{BL['intra']['avg']}%（t {BL['intra']['t']}）、持 5 日 +{BL['hold5']['avg']}%（t {BL['hold5']['t']}）——流出后有一点修复，t 不到 2，不认。</div></section>")

body.append("<section class='card' id='s10'><h2>10 · 历史大阳（≥+9.8%）对照</h2><div class='chart2' id='chBig'></div>")
BG = D["big"]
qq3 = sum(1 for x in BG if (x["qqq_prev"] or 0) >= 3); rt7 = sum(1 for x in BG if (x["ratio"] or 0) >= 7)
body.append("<div class='kpis'>"
            f"<div class='kpi'><span>大阳总次数</span><b>{len(BG)}</b></div>"
            f"<div class='kpi'><span>前夜 QQQ ≥ 3%</span><b>{qq3} 次</b></div>"
            f"<div class='kpi'><span>当日主力占比 ≥ 7%</span><b>{rt7} 次 / {round(rt7/len(BG)*100)}%</b></div>"
            + "".join(f"<div class='kpi'><span>{x['d'][5:]} 大阳</span><b>占比 {x['ratio']}% · QQQ {x['qqq_prev']}%</b></div>" for x in BG[-3:])
            + "</div>")
body.append(f"<div class='take'>{len(BG)} 次大阳里前夜 QQQ≥3% 只有 {qq3} 次（今天就是其中之一，12-17 QQQ +3.76%）；主力占比≥7% 的 {rt7} 次（{round(rt7/len(BG)*100)}%）。大阳和美股无关，<b>驱动是资金自己</b>。</div></section>")

body.append("<section class='card' id='s11'><h2>11 · 领先滞后互相关</h2><div class='chart2' id='chLag2'></div>")
body.append("<div class='take'>中际旭创/新易盛/通信ETF 都是 lag0 0.30~0.32、lag+1 掉到 −0.01~−0.005——<b>当天同步、没有谁能提前一天预判它</b>。创业板指 lag0 0.404；QQQ lag0 0.126 → lag+1 0.046。</div></section>")

body.append("<section class='card' id='s12'><h2>12 · 结论：评分卡 + 漏斗 + 方案</h2>")
body.append("<h3>12.1 五维评分卡（0~100，人工示意）</h3><table><thead><tr><th>维度</th><th>分</th><th>依据</th></tr></thead><tbody>"
            f"<tr><td>信号强度</td><td>80</td><td>3 连板 + 占比 25.3%（净额 1.47 亿，主力净额 −0.44 亿）；历史 ≥7% 当日 +{D['rt']['oc']['avg']}% t {D['rt']['oc']['t']} 胜 {D['rt']['oc']['win']}%</td></tr>"
            f"<tr><td>信号持久性</td><td>25</td><td>次日缺口 {BH['gap']['avg']}% t {BH['gap']['t']}、开→收 {BH['intra']['avg']}% t {BH['intra']['t']}；涨停后次日 20/54 封板、5/54 跌停；持 10 日 {XIT['hold10']['avg']}%</td></tr>"
            f"<tr><td>趋势位置</td><td>30</td><td>站 MA5/10/20，也站上 MA60 {K['ma60']}、MA120 {K['ma120']}；仅 MA250 {K['ma250']} 在上方，距高 {K['dd_hi']}%，250 日 {K['ret250']}%</td></tr>"
            f"<tr><td>筹码/基本面</td><td>15</td><td>PE {E['pe']}（2026 Q3 亏 0.18 亿 ROE −5.82%）、质押 {E['pledge_last'][0]['ratio']}%、120 天龙虎榜 1 次净卖 {abs(E['lhb']['inst_net'])} 亿、两股东 14.27%/13.91% 锁仓</td></tr>"
            f"<tr><td>同类联动</td><td>30</td><td>16 只同类最高 corr 0.555（亨通）、通信ETF 0.28，次日 corr 全 0；250 日同类居中</td></tr></tbody></table>")
body.append("<h3>12.2 六步决策漏斗</h3><table><thead><tr><th>步</th><th>检查</th><th>结果</th></tr></thead><tbody>"
            "<tr><td>1</td><td>有没有信号</td><td>有：12-18 主力占比 25.3%（净额 1.47 亿）、T 字板收 12.39、3 连板</td></tr>"
            f"<tr><td>2</td><td>信号可靠吗</td><td>占比 corr {D['corr_ratio']} t {D['vars'][0]['t']}，可靠（只对当天）</td></tr>"
            f"<tr><td>3</td><td>能不能吃隔夜</td><td>不能：次日缺口 {BH['gap']['avg']}% t {BH['gap']['t']}、开→收 {BH['intra']['avg']}% t {BH['intra']['t']}；不开高时开盘卖 {XIT['lo5_open']['avg']}%</td></tr>"
            f"<tr><td>4</td><td>趋势位置</td><td>3 连板收复 MA120 {K['ma120']}，MA250 {K['ma250']} 仍压；反弹非反转</td></tr>"
            f"<tr><td>5</td><td>排雷</td><td>PE {E['pe']}（Q3 亏 1832 万、H1 预亏）、质押 {E['pledge_last'][0]['ratio']}%、龙虎榜 1 次净卖 0.16 亿、QFII 3 家 2.82%、基金 06-30 只剩 0.96%</td></tr>"
            "<tr><td>6</td><td>结论</td><td>不追板；已持有按「高开>5% 开盘卖，否则开盘走」</td></tr></tbody></table>")
body.append("<h3>12.3 方案表（按可行性排）</h3><table><thead><tr><th>方案</th><th>做法</th><th>风险</th></tr></thead><tbody>"
            f"<tr><td>① 不追板，等回踩（推荐）</td><td>今天收 12.39 板价；次日若高开 &gt;5% 不接。等回踩 MA5 {K['ma5']} / MA20 {K['ma20']} 附近再小仓</td><td>断板后经常直接跌停（历史 5/54 次日跌停）</td></tr>"
            f"<tr><td>② 已经持有的：次日看开盘</td><td>高开 &gt;5% 开盘卖（{XIT['hi5_open']['n']} 次均 +{XIT['hi5_open']['avg']}% 胜 {XIT['hi5_open']['win']}%）；不高开就开盘走（{XIT['lo5_open']['n']} 次均 {XIT['lo5_open']['avg']}%）</td><td>次日 20/54 继续封板，卖早了踏空</td></tr>"
            f"<tr><td>③ 不做</td><td>PE {E['pe']}（亏）、两股东 14%/13.9%、Q3 ROE −5.82%，纯情绪票</td><td>错过情绪溢价</td></tr></tbody></table>")
body.append(f"<div class='take'><b>结论：</b>数据支持的是“<b>主力占比当天有效（+{D['rt']['oc']['avg']}% 胜 {D['rt']['oc']['win']}%），隔夜不显著</b>”，3 连板后、上方 MA250 压、基本面亏。要做只做方案①的断板回踩，或用方案②处理手里已有的。</div></section>")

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
body.append(f"<div class='take'>筹码端：鼎耘科技 14.27%、蕙富骐骥 13.91% 两股东锁仓不动、蒋国祥 4.92%、长飞光纤 2.82%（产业股东）；十大流通里 QFII 三家（高盛 1.17%、摩根士丹利 0.85% 新进、UBS 0.80% 新进），机构持仓表 QFII 3 家 2.82% 增仓；基金 06-30 还有 26 家 0.96%，09-30 名单里没了——<b>公募基本没仓</b>。股东户数 23064（−5.0%）略集中，人均 8387 股。公司端：2026 Q3 净利 −1832 万、ROE −5.82%，H1 预亏 850~1250 万，2025 年也亏约 190 万——<b>连续亏损、PE 无意义</b>；质押 {E['pledge_last'][0]['ratio']}% 很低、无两融、最近大宗还在 2023-05；龙虎榜近 120 天只 1 次（12-17 涨 9.96% 净额 −0.02 亿，机构净卖 0.16 亿）。12-18 盘后发了「股票交易异常波动公告」。</div></section>")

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
body.append(f"<div class='take'>均值会被尾部拉偏：占比≥7% 次日开→收 均值 {X['up_intra']['st']['avg']}% 中位 +{X['up_intra']['st']['med']}%、{X['up_intra']['st']['pos']}% 正——真就是抛硬币；高开日主力占比正 均值 +{X['ho_pos']['st']['avg']}% 胜 {X['ho_pos']['st']['pos']}%，负 {X['ho_neg']['st']['avg']}% 胜 {X['ho_neg']['st']['pos']}%——高开只看得到当天那一下。</div></section>")

body.append("<section class='card' id='s16'><h2>16 · 新闻关联（东财搜索「汇源通信」，2026-06-30 ~ 12-18，126 条）</h2>")
body.append("<div class='chart2' id='chNews'></div>")
body.append("<table><thead><tr><th>当日新闻条数</th><th>天数</th><th>当日涨幅均</th><th>收阳率</th><th>次日涨幅均</th><th>次日缺口均</th><th>次日收阳率</th></tr></thead><tbody>")
for b in NW["buckets"]:
    body.append(f"<tr><td>{b['lbl']}</td><td>{b['n']}</td><td>{b['pct']}%</td><td>{b['win']}%</td><td>{b['nxt']}%</td><td>{b['ngap']}%</td><td>{b['nxt_win']}%</td></tr>")
body.append("</tbody></table>")
_nd10=[x for x in NW['news_days'] if x['n']>=10]
body.append(f"<div class='take'>corr(当日新闻条数, 当日涨幅) = {NW['corr_same']}（但只靠 12-17/12-18 两天连板抬起来的，同期只有 117 个交易日、126 条）；corr(新闻条数, 次日涨幅) = {NW['corr_next']}、次日缺口 {NW['corr_ngap']}——样本太小且被两天极值主导，<b>不能当预测</b>。0 条/天 的 {NW['zero_n']} 天均值 {NW['zero_avg']}%；≥10 条的 {len(_nd10)} 天：09-09 涨 6.66% 次日 −4.01%，12-17 +9.96%、12-18 +10.04%——新闻峰值全在涨停当天/次日，<b>是事后稿</b>。</div>")

body.append("<h3>16.1 新闻峰值日（全部 3 个 ≥5 条日）</h3><table><thead><tr><th>日期</th><th>条数</th><th>当日涨幅</th><th>缺口</th><th>次日涨幅</th><th>次日缺口</th></tr></thead><tbody>")
for x in NW["news_days"]:
    body.append(f"<tr><td>{x['d']}</td><td>{x['n']}</td><td>{x['pct']}%</td><td>{x['gap']}%</td><td>{x['nxt'] if x['nxt'] is not None else '—'}%</td><td>{x['ngap'] if x['ngap'] is not None else '—'}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<h3>16.2 今天（12-18）{len(NW['today_news'])} 条新闻标题</h3><table><thead><tr><th>时间</th><th>标题</th></tr></thead><tbody>")
seen=set()
for t in NW["today_news"]:
    tt=t["title"]
    if tt in seen: continue
    seen.add(tt)
    body.append(f"<tr><td>{t['time']}</td><td style='white-space:normal'>{esc(tt)}</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>今天 23 条全是<b>榜单/复盘稿</b>：「竞价看龙头」「连收 3 个涨停板」「涨停，炸板，再涨停！3 连板」「连板股追踪 3 连板」——<b>没有一条公司利好或行业催化</b>。新闻是涨停的结果，不是原因。</div></section>")

body.append("<section class='card' id='s17'><h2>17 · 公告关联（东财公告，2019 起 1400 条 / 2024 起 717 个交易日）</h2>")
AN = NW["ann"]
body.append("<table><thead><tr><th>口径（2024-01-01 起）</th><th>n</th><th>均涨幅</th><th>胜率</th><th>t</th></tr></thead><tbody>")
for nm, x in (("有公告日", AN["t"]), ("无公告日", AN["non"]), ("有公告次日", AN["nxt"])):
    body.append(f"<tr><td>{nm}</td><td>{x['n']}</td><td>{x['avg']}%</td><td>{x['win']}%</td><td>{x['t']}</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>公告日 {AN['t']['n']} 天均 {AN['t']['avg']}%（t {AN['t']['t']}）、无公告日 {AN['non']['avg']}%（t {AN['non']['t']}）；corr(公告数, 当日涨幅) = {AN['corr_same']}——<b>公告同样没有方向性</b>。最近都是三季度报、担保进展、股东会、续聘会计师，12-18 盘后发的是「股票交易异常波动公告」——例行披露。</div>")
body.append("<h3>17.1 最近公告</h3><table><thead><tr><th>日期</th><th>类型</th><th>标题</th></tr></thead><tbody>")
for a in NW["recent_ann"]:
    body.append(f"<tr><td>{a['date']}</td><td>{esc(a['col'])}</td><td style='white-space:normal'>{esc(a['title'][:70])}</td></tr>")
body.append("</tbody></table></section>")


# ===== 18 连板分层 / 情绪温度 / 题材地位 =====
LY = MIC["layers"]; T18 = MIC["temp18"]; T17 = MIC["temp17"]; T38 = MIC["temp38"]
body.append("<section class='card' id='s18'><h2>18 · 连板高度分层 + 情绪温度 + 题材地位</h2>")
body.append("<h3>18.1 昨日涨停股次日表现，按连板高度分层（2019 起全市场回算，不复权）</h3><table><thead><tr><th>昨日连板</th><th>n</th><th>次日缺口均</th><th>次日涨幅均</th><th>t</th><th>收阳率</th><th>晋级率</th><th>跌停率</th></tr></thead><tbody>")
for L in LY:
    body.append(f"<tr><td>{L['lbl']}</td><td>{L['n']}</td><td>{L['gap']['avg']}%</td><td>{L['pct']['avg']}%</td><td>{L['pct']['t']}</td><td>{L['up']}%</td><td>{L['adv']}%</td><td>{L['dt']}%</td></tr>")
body.append("</tbody></table><div class='chart2' id='chLayer'></div>")
L3 = [x for x in LY if x['lbl'] == '3 板'][0]
body.append(f"<div class='take'>分层后完全不是一回事：首板次日只 +{LY[0]['pct']['avg']}%（晋级 {LY[0]['adv']}%）、3 板 {L3['pct']['avg']}%（晋级 {L3['adv']}%、跌停 {L3['dt']}%）、7 板+ +{LY[4]['pct']['avg']}% 但跌停 {LY[4]['dt']}%。<b>越高的板越强、也越容易次日直接跌停</b>——原来用全部涨停 n=54 糊在一起算的出场表偏保守，3 板自己的 n={L3['n']}。</div>")

body.append("<h3>18.2 3 板后按当日情绪温度分档</h3><table><thead><tr><th>温度</th><th>n</th><th>次日缺口均</th><th>次日涨幅均</th><th>t</th><th>晋级率</th><th>跌停率</th></tr></thead><tbody>")
for b in T38:
    body.append(f"<tr><td>{b['lbl']}</td><td>{b['n']}</td><td>{b['gap']}%</td><td>{b['pct']}%</td><td>{b['t']}</td><td>{b['adv']}%</td><td>{b['dt']}%</td></tr>")
body.append("</tbody></table><div class='chart2' id='chTemp'></div>")
body.append(f"<div class='take'>温度口径：冷 = 涨停&lt;40 家，温 = 40~80 家，热 = ≥80 家，分歧 = 炸板率≥30%。<b>12-18：涨停 {T18['zt']} 家、炸板 33 家（炸板率 {T18['zb_rate']}%）、最高 {T18['mx']} 板</b> → 属于「分歧」档（次日 {[x for x in T38 if x['lbl'].startswith('分歧')][0]['pct']}% 晋级 {[x for x in T38 if x['lbl'].startswith('分歧')][0]['adv']}%、跌停 {[x for x in T38 if x['lbl'].startswith('分歧')][0]['dt']}%）；12-17 炸板率 {T17['zb_rate']}% 更高，昨日涨停今日溢价 {T17['prem']}%。三连板的最高就是 000586 自己（最高板 {T18['mx']}）。冷档 n=6 不认。</div>")

body.append("<h3>18.3 题材 / 板块地位（东财概念 + 同行业涨停对比）</h3>")
body.append("<div class='sub'>东财板块：" + " / ".join(MIC["boards"]) + "</div>")
body.append("<table><thead><tr><th>12-18 涨停里同行业（通信设备）</th><th>连板</th><th>首封</th><th>末封</th><th>炸板次数</th><th>封单(万)</th></tr></thead><tbody>")
def hhmm(t):
    t = int(t); return f"{t//10000:02d}:{(t//100)%100:02d}"
for x in MIC["zt18"]["same"]:
    body.append(f"<tr><td>{x['n']} {x['c']}</td><td>{x['lbc']}</td><td>{hhmm(x['fbt'])}</td><td>{hhmm(x['lbt'])}</td><td>{x['zbc']}</td><td>{x['fund']}</td></tr>")
body.append("</tbody></table>")
SF = MIC["zt18"]["self"]
body.append(f"<div class='take'>全市场涨停 {MIC['zt18']['tot']} 家，通信设备只 3 家（海能达 2 板、000586 3 板、东信和平首板）——<b>000586 是这只题材里最高板、但同题材没梯队</b>。概念上挂的是「光纤概念 / 特高压 / 电网概念 / 西部大开发 / 成渝特区」，不是当天的电力/IT 服务主线；12-18 东财封板数据：首封 09:30:03、末封 14:48:51、<b>炸板 {SF['zbc']} 次</b>、封单只剩 {SF['fund']} 万（占流通 {round(SF['fund']/10000/SF['ltsz']*100,2)}%）、换手 {SF['hs']}%——烂板回封。</div>")
body.append("<h3>18.4 000586 自身涨停日的温度（近 12 次）</h3><table><thead><tr><th>日期</th><th>连板</th><th>当日涨停家数</th><th>炸板率</th><th>最高板</th><th>昨日涨停次日溢价</th></tr></thead><tbody>")
for h in MIC["hist"]:
    body.append(f"<tr><td>{h['d']}</td><td>{h['lbc']}</td><td>{h['zt']}</td><td>{h['zb_rate']}%</td><td>{h['mx']}</td><td>{'—' if h['prem'] is None else str(h['prem'])+'%'}</td></tr>")
body.append("</tbody></table></section>")

# ===== 19 席位画像 =====
SE = MIC["seat"]; BY = MIC["buy"]; SL = MIC["sell"]
body.append("<section class='card' id='s19'><h2>19 · 龙虎榜席位画像（12-17 上榜，2026-12-18 前数据）</h2>")
body.append("<h3>19.1 买五 / 卖五（万元）</h3><table><thead><tr><th>席位</th><th>买</th><th>卖</th><th>净额</th><th>该席位3日胜率%</th></tr></thead><tbody>")
for x in BY:
    body.append(f"<tr><td style='white-space:normal'>{esc(x['n'])}</td><td>{x['buy']}</td><td>{x['sell']}</td><td>{x['net']}</td><td>{'—' if x['p'] is None else round(x['p'],1)}</td></tr>")
for x in SL:
    body.append(f"<tr><td style='white-space:normal'>{esc(x['n'])}</td><td>{x['buy']}</td><td>{x['sell']}</td><td>{x['net']}</td><td>{'—' if x['p'] is None else round(x['p'],1)}</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>买一是开源证券西安西大街（买 2893 万，当日东财给的 3 日胜率 38.7%），买二万和四川分公司、东北海南澄迈（3 日胜率 100% 但样本小）；<b>卖方两家机构专用合计净卖 −1558 万</b>、华龙长沙芙蓉中路 −2097 万、申万宏源厦门 −1717 万。没有一线游资名字，是散户大营业部 + 机构跑。<br>该席位历史：东财上榜明细 {SE['n']} 条（2007 起，集中在 2025~2026），次日均 {SE['nxt']['avg']}%（t {SE['nxt']['t']}）、缺口 {SE['gap']['avg']}%（t {SE['gap']['t']}）——<b>这个席位跟全市场涨停次日没差（首板 +1.72%），不是「章盟主」那种有溢价的席位</b>。该席位 12-18 还出现在 8 只涨停票上（太极股份 +2580 万等），传花。</div>")
body.append("</section>")

# ===== 20 盘口微观 =====
body.append("<section class='card' id='s20'><h2>20 · 盘口微观：12-18 5 分钟分时（新浪，48 根）</h2><div class='chart2' id='chM5'></div>")
sealed = sum(1 for x in M5 if x[2] >= 12.39 - 1e-6)
v30 = sum(x[5] for x in M5[:6]); vtot = sum(x[5] for x in M5)
body.append("<table><thead><tr><th>项</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>封板 5m 根数</td><td>{sealed} / {len(M5)}（{round(sealed/len(M5)*100)}%）</td></tr>"
            f"<tr><td>开盘 30 分钟成交占比</td><td>{round(v30/vtot*100)}%（{round(v30)} 万手 / {round(vtot)} 万手）</td></tr>"
            f"<tr><td>炸板时点</td><td>09:35 开板（最低 11.62）→ 09:50 回封；13:50 再炸到 11.77 → 13:55 回封；14:45 又炸 12.02 → 14:50 回封（共 3 波）</td></tr>"
            f"<tr><td>封单（东财 12-18 收盘）</td><td>{SF['fund']} 万（占流通 {round(SF['fund']/10000/SF['ltsz']*100,2)}%）· 炸板 {SF['zbc']} 次 · 末封 14:48:51</td></tr></tbody></table>")
body.append("<div class='take'>盘口信号：<b>全天 3 次炸板、封单只剩 0.1% 流通、最后 14:48 才封死</b>——典型「烂板」。历史分层说 3 板次日晋级率 48%、跌停 10.6%，但这是「封死的好板」的平均；<b>烂板回封的次日要打折看</b>。这类封单/炸板数据东财涨停池只有当天，必须每天收盘后落库，历史回补不了。</div></section>")

body.append("</div><footer>000586 汇源通信 · 数据：baostock 全历史 + 新浪 K/MoneyFlow + 东财 datacenter F10 + astock.lhb · 按 stock-quant-page 标准 · mk_000586.py + staticify.py</footer>")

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
const S=[['self','000586','#f472b6'],['sz300308','中际旭创','#fbbf24'],['sz300502','新易盛','#60a5fa'],['sh515880','通信ETF','#22c55e'],['sz399006','创业板指','#94a3b8']];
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
const S=[['sz300308','中际旭创','#fbbf24'],['sz300502','新易盛','#60a5fa'],['sh515880','通信ETF','#22c55e'],['sz399006','创业板指','#a78bfa'],['QQQ','QQQ','#94a3b8']];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,
 legend:{data:S.map(x=>x[1]),top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:28},
 xAxis:{type:'category',data:R.sz300308.d,axisLabel:{color:'#7d8aa0',fontSize:9,interval:Math.floor(R.sz300308.d.length/6)},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{min:-0.2,max:1,axisLabel:{color:'#7d8aa0',fontSize:10},...SPL},
 series:S.map(x=>({name:x[1],type:'line',data:R[x[0]].v,symbol:'none',lineStyle:{width:1.4,color:x[2]},itemStyle:{color:x[2]}}))});RO(ch)})();

function lagChart(id){const L=D.lag,ch=C(id);if(!ch)return;
const S=[['QQQ','QQQ','#94a3b8'],['中际旭创','中际旭创','#fbbf24'],['新易盛','新易盛','#60a5fa'],['通信ETF','通信ETF','#22c55e'],['创业板指','创业板指','#a78bfa']];
const lags=[-5,-4,-3,-2,-1,0,1,2,3,4,5];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis',axisPointer:{type:'shadow'}},
 legend:{data:S.map(x=>x[1]),top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:28},
 xAxis:{type:'category',data:lags.map(x=>'lag '+x),axisLabel:{color:'#7d8aa0',fontSize:9},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{min:-0.2,max:0.9,axisLabel:{color:'#7d8aa0',fontSize:10},...SPL},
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
 legend:{data:['000586 涨幅%','前夜 QQQ%','主力占比%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:44,top:34,bottom:40},
 xAxis:{type:'category',data:B.map(x=>x.d.slice(2)),axisLabel:{color:'#7d8aa0',fontSize:8,interval:3},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:[{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},splitLine:{show:false}}],
 series:[{name:'000586 涨幅%',type:'bar',data:B.map(x=>x.pct),itemStyle:{color:p=>p.value>=15?'#f05252':'#f97316'}},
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
(function(){const M=D.mic;if(!M)return;
 const ch=C('chLayer');if(ch){ch.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,legend:{data:['次日涨幅均%','晋级率%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},
  grid:{left:40,right:40,top:30,bottom:28},xAxis:{type:'category',data:M.layers.map(x=>x.lbl),...AX},yAxis:[{type:'value',axisLabel:{color:'#7d8aa0',fontSize:9},...SPL},{type:'value',axisLabel:{color:'#7d8aa0',fontSize:9},...SPL,splitLine:{show:false}}],
  series:[{name:'次日涨幅均%',type:'bar',data:M.layers.map(x=>x.pct.avg),itemStyle:{color:'#f05252'}},{name:'晋级率%',type:'line',yAxisIndex:1,data:M.layers.map(x=>x.adv),itemStyle:{color:'#fbbf24'},lineStyle:{color:'#fbbf24'}}]});RO(ch)}
 const ct=C('chTemp');if(ct){ct.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,legend:{data:['次日涨幅均%','跌停率%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},
  grid:{left:40,right:40,top:30,bottom:28},xAxis:{type:'category',data:M.temp38.map(x=>x.lbl),...AX},yAxis:[{type:'value',axisLabel:{color:'#7d8aa0',fontSize:9},...SPL},{type:'value',axisLabel:{color:'#7d8aa0',fontSize:9},...SPL,splitLine:{show:false}}],
  series:[{name:'次日涨幅均%',type:'bar',data:M.temp38.map(x=>x.pct),itemStyle:{color:'#f05252'}},{name:'跌停率%',type:'line',yAxisIndex:1,data:M.temp38.map(x=>x.dt),itemStyle:{color:'#22c55e'},lineStyle:{color:'#22c55e'}}]});RO(ct)}
 const c5=C('chM5');if(c5){c5.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,grid:{left:44,right:12,top:16,bottom:28},
  xAxis:{type:'category',data:M.m5.map(x=>x[0]),...AX},yAxis:{type:'value',scale:true,min:11.5,max:12.5,axisLabel:{color:'#7d8aa0',fontSize:9},...SPL},
  series:[{name:'5m 收盘',type:'line',data:M.m5.map(x=>x[2]),symbol:'none',lineStyle:{color:'#f05252',width:1.6}},{name:'5m 最低',type:'line',data:M.m5.map(x=>x[4]),symbol:'none',lineStyle:{color:'#22c55e',width:1}}]});RO(c5)}
})();
"""
D2 = dict(D); D2["news"] = NW
D2["mic"] = dict(layers=MIC["layers"], temp38=MIC["temp38"], m5=M5)
doc = ("<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
       "<title>000586 汇源通信 · 单股量化研究</title>"
       f"<style>{CSS}</style></head><body>"
       + "\n".join(body) + f"<script>{ECH}</script><script>{JS.replace('__DATA__', json.dumps(D2, ensure_ascii=False, separators=(',', ':')))}</script></body></html>")
open("/root/tmp/000586/000586-v1.html", "w", encoding="utf-8").write(doc)
print("wrote", len(doc))
