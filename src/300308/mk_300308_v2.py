# -*- coding: utf-8 -*-
"""300308 中际旭创 · 单股量化标准页 v2（16 块标准，13 图）"""
import json, time, html

D = json.load(open("/root/tmp/300308/data.json", encoding="utf-8"))
ECH = open("/root/amcp/sim/echarts.min.js", encoding="utf-8").read()
def esc(s): return html.escape(str(s))

K = D["kpi"]; E = D["ext"]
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
.chart3{width:100%;height:300px}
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
body.append("<header><h1>300308 中际旭创 · 单股量化研究</h1>")
body.append(f"<div class='sub'>日线 {K['start']} ~ {K['last']}（{K['n']} 根，腾讯 fqkline qfq；baostock 全历史回测）· 主力资金 {D['fl_range'][0]} ~ {D['fl_range'][1]}（新浪 MoneyFlow，{D['vars'][0]['n']} 日）<br>"
            f"同类：新易盛 300502 / 通信ETF 515880 / 5GETF 515050 / 创业板指 / 天孚通信 300394 / 立讯精密 002475 + 16 只科技 ETF + QQQ · 持有 东财 F10（{D['hdate']}）<br>"
            f"生成 {time.strftime('%Y-%m-%d %H:%M')} · 按 stock-quant-page 16 块标准（对表 QQQ 2MB 页）· mk_300308_v2.py + staticify.py</div></header>")

body.append("<div class='wrap'>")

# ---- verdict ----
body.append("<section class='verdict' id='verdict'><div style='font-size:13px;color:#93c5fd;font-weight:600;margin-bottom:8px'>阶段结论 · 现在什么状态</div><div class='row'>")
body.append(f"<div class='vbox v-red'><div class='k'><span class='dot r'></span>信号</div><div class='v'>12-17 主力占比 8.1% · 隔夜 QQQ +3.76%</div><div class='n'>12-18 验证：高开 +2.18% 开→收 −3.41%</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>今日(12-18)</div><div class='v'>开 467.98 → 收 452.00</div><div class='n'>高开 +2.18% 后被砸 −3.41% · 全天 −1.31% · 历史均值开→收 −0.27%</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>趋势</div><div class='v'>站 MA20 上方</div><div class='n'>收 {K['close']} · MA5 {K['ma5']} · MA20 {K['ma20']} · MA60 {K['ma60']} 还在压</div></div>")
body.append(f"<div class='vbox v-grn'><div class='k'><span class='dot g'></span>动作</div><div class='v'>不追高 · 回踩再做T</div><div class='n'>距 6-22 高 1415.69 跌 {K['dd_hi']}% · 20日 {K['ret20']}% · 60日 {K['ret60']}%</div></div>")
body.append("</div><div class='sub' style='margin-top:8px'>灯：同类 corr 0.86~0.95 真｜主力占比 corr 0.697（高开日 0.729）可当过滤｜QQQ 隔夜传导只给高开不给方向｜MA60 择时 1.40x vs 持有 0.81x（熊市空仓）｜基金三季连减、股东户数 +33%</div></section>")


# ---- 今日实盘验证（12-18）----
T = D.get("today")
if T:
    body.append("<section class='card' id='s0'><h2>0 · 今日验证：12-18 收盘 vs 33 个历史信号</h2>"
                "<table><thead><tr><th>项</th><th>今日实际</th><th>历史均值 / 中位（n=33）</th><th>分位</th></tr></thead><tbody>")
    body.append(f"<tr><td>次日缺口</td><td class='up'>+{T['gap']}%</td><td>+{T['hist_gap_avg']}% / +{T['hist_gap_med']}%</td><td>P{T['gap_rank']}（{T['gap_better']}/{T['gap_n']} 低于今天）</td></tr>")
    body.append(f"<tr><td>开盘→收盘</td><td class='dn'>{T['intra']}%</td><td>{T['hist_intra_avg']}% / {T['hist_intra_med']}%</td><td>P{T['intra_rank']}（只有 {T['intra_worse']}/{T['intra_n']} 比今天更差）</td></tr>")
    body.append(f"<tr><td>全日涨跌</td><td class='dn'>{T['pct']}%</td><td>+{T['hist_full_avg']}% / +{T['hist_full_med']}%</td><td>P{T['full_rank']}</td></tr>")
    body.append(f"<tr><td>开盘 / 最高 / 最低 / 收盘</td><td>{T['open']} / {T['high']} / {T['low']} / {T['close']}</td><td colspan='2'>最高 +{T['high_ret']}% → 收盘 {T['from_high']}%（从最高点回落）</td></tr>")
    body.append(f"<tr><td>成交额 / 换手 / 振幅</td><td>{T['amount_yi']} 亿 / {T['turnover']}% / {T['amp']}%</td><td colspan='2'>前日成交 186.7 亿（12-17）</td></tr>")
    body.append("</tbody></table>"
                "<h3>同类今天怎么样（缺口 / 开盘→收 / 全天）</h3>"
                "<table><thead><tr><th>标的</th><th>缺口</th><th>开盘→收</th><th>全天</th></tr></thead><tbody>")
    body.append(f"<tr><td>中际旭创 300308</td><td class='up'>+{T['gap']}%</td><td class='dn'>{T['intra']}%</td><td class='dn'>{T['pct']}%</td></tr>")
    for k2, v2 in T["peers"].items():
        body.append(f"<tr><td>{esc(v2['name'])}</td><td class='{'up' if v2['gap']>0 else 'dn'}'>{v2['gap']:+.2f}%</td>"
                    f"<td class='{'up' if v2['intra']>0 else 'dn'}'>{v2['intra']:+.2f}%</td>"
                    f"<td class='{'up' if v2['pct']>0 else 'dn'}'>{v2['pct']:+.2f}%</td></tr>")
    body.append("</tbody></table>"
                "<div class='take'><b>一句话：</b>昨天的结论今天原样兑现：高开（+2.18%，P70，高于均值 +1.81%）→ 开盘就是顶（471.00 最高，收 452.00）→ 开盘→收 <b>−3.41%</b>（历史均值 −0.27%，33 次里只有 4 次更差）→ 全天 −1.31%。"
                "同一条链上 新易盛 开→收 −5.04%、天孚 −3.82%、通信ETF −4.55%、创业板指 −2.47%，上证反而 +0.10% —— 传导真、只在科技线、只在开盘价里，三条全中。</div></section>")

# ---- TOC ----
body.append("<div class='toc'>" + "".join(f"<a href='#{a}'>{t}</a>" for a, t in [
    ("verdict", "阶段结论"), ("s0", "0 今日验证"), ("s1", "1 K线"), ("s2", "2 归一化"), ("s3", "3 相关性三图"),
    ("s4", "4 主力占比"), ("s5", "5 分五档+散点"), ("s6", "6 信号次日"), ("s7", "7 做T"),
    ("s8", "8 回测"), ("s9", "9 反向"), ("s10", "10 大阳对照"), ("s11", "11 领先滞后"),
    ("s12", "12 结论/方案"), ("s13", "13 排雷/筹码"), ("s14", "14 变量库"), ("s15", "15 分布图")]) + "</div>")

# ---- KPI ----
body.append("<div class='kpis'>")
for lab, v, cls in [
    ("收盘", f"{K['close']}（{K['pct']:+.2f}%）", "up" if K['pct'] > 0 else "dn"),
    ("20日", f"{K['ret20']:+.2f}%", "up" if K['ret20'] > 0 else "dn"),
    ("60日", f"{K['ret60']:+.2f}%", "up" if K['ret60'] > 0 else "dn"),
    ("250日", f"{K['ret250']:+.2f}%", "up" if K['ret250'] > 0 else "dn"),
    ("年化波动 20/60", f"{K['vol20']}% / {K['vol60']}%", ""),
    ("60日最大回撤", f"{K['mdd60']}%", "dn"),
    ("日振幅中位", f"{K['amp_med']}%", ""),
    ("成交额", f"{K['amt_last']} 亿", ""),
]:
    body.append(f"<div class='kpi'><span>{lab}</span><b class='{cls}'>{v}</b></div>")
body.append("</div>")

# ---- 1 K线 ----
body.append("<section class='card' id='s1'><h2>1 · 日 K 线 + MA5/10/20/60/120/250 + 量（近 260 根）</h2>"
            "<div class=\"chart\" id=\"chK\"></div>"
            f"<div class='take'><b>一句话：</b>6-22 高点 1415.69 → {K['close']}（{K['dd_hi']}%），腰斩还多。近 20 日从 380 一带弹 {K['ret20']}%，站上 MA5/10/20；MA60 {K['ma60']} 仍在上方压，MA120/250 在 {K['ma120']} 上面更远。12-18 高开 467.98 冲到 471 后被砸回 452。</div></section>")

# ---- 2 归一化 ----
body.append("<section class='card' id='s2'><h2>2 · 近 250 个交易日归一化：300308 vs 光模块兄弟 vs 创业板指</h2>"
            "<div class=\"chart2\" id=\"chNorm\"></div>"
            "<div class='take'><b>一句话：</b>250 日归一化后 300308 跑赢新易盛 15.1%、跑赢创业板指 8.7%，250 日高点也是它这波最先到（6-22），现在从最高点掉 67.7%——高 beta 弹性股，涨得最猛跌得最狠。</div></section>")

# ---- 3 相关性三图 ----
body.append("<section class='card' id='s3'><h2>3 · 相关性：数学三张图</h2><h3>3.1 热力图：300308 日收益 vs 22 只同类（同日 / 次日 corr，按同日 corr 排）</h3>"
            "<div class=\"chart2\" id=\"chHeat\"></div>"
            "<h3>3.2 滚动 60 日相关（相关性随时间怎么变形）</h3>"
            "<div class=\"chart2\" id=\"chRoll\"></div>"
            "<table><thead><tr><th>同类</th><th>250日 corr</th><th>60日 corr</th><th>beta</th><th>250日相对强弱</th></tr></thead><tbody>")
for r in D["peer"]:
    body.append(f"<tr><td>{esc(r['name'])}</td><td class='up'>{r['corr250']:.3f}</td><td>{r['corr60']:.3f}</td>"
                f"<td>{r['beta']:.2f}</td><td class='{'up' if r['rs250']>0 else 'dn'}'>{r['rs250']:+.1f}%</td></tr>")
p0 = D["peer"][0]; p2 = D["peer"][2]
body.append("</tbody></table>"
            f"<div class='take'><b>一句话：</b>跟 <b>新易盛 300502</b>（250日 {p0['corr250']:.3f}）和通信ETF 515880（0.866 同一档）走，滚动 60 日现在还在 0.94/0.90；QQQ 同日只有 0.21、次日 0.23 —— 隔夜外盘对它只是「开盘那张脸」。</div>"
            "<p class='sub'>热力图前四：新易盛 0.858 / 通信ETF 0.858 / 5GETF 0.829 / 创业板指 0.748；QQQ 0.211。次日列基本都在 0 附近（−0.02~−0.06），领头滞后不隔夜。</p>"
            "<h3>3.3 滞后互相关：谁领先谁几天？（lag −5~+5，横轴正数 = 同类领先）</h3>"
            "<div class=\"chart2\" id=\"chLag\"></div>"
            "<div class='take'><b>一句话：</b>QQQ lag −1 0.188 / lag 0 0.200 / lag +1 0.037 → 只传当天那一晚，隔一天归零；新易盛/通信ETF 同日 0.85+、次日掉到 0 附近——内部共振不隔夜。</div></section>")

# ---- 4 主力占比 ----
body.append("<section class='card' id='s4'><h2>4 · 主力占比（ratioamount = 主力净额/成交额）· 近 60 日</h2>"
            "<div class=\"chart\" id=\"chFlow\"></div>"
            f"<div class='take'><b>一句话：</b>这票 <b>主力占比和开盘→收的 corr = {D['corr_ratio']}（n={D['vars'][0]['n']}，t={D['vars'][0]['t']}）</b>，高开日 0.729，比 QQQ 的 0.32 强得多。"
            f"占比 ≥ 7% 的信号 {D['rt']['sig']} 次，当日开→收 <b>{D['rt']['oc']['avg']:+.2f}%</b>（胜率 {D['rt']['oc']['win']}%、t {D['rt']['oc']['t']}）；但<b>次日开盘再买</b>只有 {D['rt']['next_open']['avg']:+.2f}%（t {D['rt']['next_open']['t']}，不显著）——信号价值在「当天」，不在隔夜。</div>"
            "<p class='sub'>12-16 占比 9.0%、开→收 +7.9%；12-17 占比 8.1%、开→收 +0.67% —— 连续两日大流入。占比要收盘后才算得全，盘中只能拿半天估，是复盘/过滤用的。</p></section>")

# ---- 5 分五档 ----
body.append("<section class='card' id='s5'><h2>5 · 高开日（gap&gt;0.3%）主力占比分五档 + 散点</h2>"
            "<div class=\"chart2\" id=\"chFfq\"></div>")
body.append("<table><thead><tr><th>档位</th><th>占比</th><th>n</th><th>开盘→收</th><th>收阳率</th></tr></thead><tbody>")
for q in D["quint"]:
    body.append(f"<tr><td>Q{q['q']}</td><td>{q['lo']:+.1f}% ~ {q['hi']:+.1f}%</td><td>{q['n']}</td>"
                f"<td class='{'up' if q['intra']>0 else 'dn'}'>{q['intra']:+.2f}%</td><td>{q['win']:.0f}%</td></tr>")
q1, q5 = D["quint"][0], D["quint"][-1]
body.append("</tbody></table>"
            f"<div class='take'><b>一句话：</b>单调得干净：Q1 {q1['intra']:+.2f}%（{q1['win']:.0f}% 收阳）→ Q5 {q5['intra']:+.2f}%（{q5['win']:.0f}% 收阳）。高开+主力大流出=出货别接；高开+大流入=接着冲。</div>"
            "<h3>散点：高开日 主力占比% vs 开盘→收%（n=241）</h3>"
            "<div class=\"chart2\" id=\"chFfsc\"></div></section>")

# ---- 6 信号次日 ----
body.append("<section class='card' id='s6'><h2>6 · 信号次日：QQQ ≥3% → 300308 与同类（缺口 / 收盘）</h2>"
            "<div class=\"chart2\" id=\"chPeerSig\"></div>"
            "<table><thead><tr><th>标的</th><th>n</th><th>次日缺口均值</th><th>缺口胜率</th><th>开盘→收</th></tr></thead><tbody>")
for r in D["peer_sig"]:
    if r["gap_win"] is None: continue
    body.append(f"<tr><td>{esc(r['name'])}</td><td>{r['n']}</td><td class='up'>{r['gap']:+.2f}%</td>"
                f"<td>{r['gap_win']:.0f}%</td><td class='{'up' if r['ret']>0 else 'dn'}'>{r['ret']:+.2f}%</td></tr>")
body.append("</tbody></table>"
            f"<div class='take'><b>一句话：</b>QQQ 涨 3% 的隔夜，300308 次日缺口均 <b>+{D['peer_sig'][0]['gap']}%（胜率 {D['peer_sig'][0]['gap_win']}%）</b>，光模块兄弟 天孚 +5.25%、新易盛 +4.20% 更猛；但<b>开盘→收 全部是负的</b>（300308 −0.27%、天孚 −1.27%、新易盛 −1.68%）——高开就是全天最高，窗口期只有集合竞价那一下。</div></section>")

# ---- 7 做T ----
body.append("<section class='card' id='s7'><h2>7 · 做 T 层（近 120 日振幅 + 挂单法）</h2>"
            "<div class=\"chart2\" id=\"chT\"></div>"
            f"<div class='take'><b>一句话：</b>日均振幅（60日中位）<b>{K['amp_med']}%</b>，天生适合做T；但「−1.5% 挂单买入、收盘卖」120 天触发 {D['t_stats']['touch']} 次（{D['t_stats']['touch_rate']}%），平均只赚 <b>{D['t_stats']['avg']}%</b>（胜率 {D['t_stats']['win']}%），扣手续费基本白忙。"
            f"120 日开盘→收平均 {D['intra_stats']['avg']}%（收阳 {D['intra_stats']['win']}%）。</div>"
            "<table><thead><tr><th>项</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>−1.5% 挂单触发率（120日）</td><td>{D['t_stats']['touch_rate']}%</td></tr>"
            f"<tr><td>挂单成交→收盘均收益</td><td>{D['t_stats']['avg']}%</td></tr>"
            f"<tr><td>60日高开（&gt;0.3%）/ 低开（&lt;−0.3%）</td><td>{D['gap_up']} / {D['gap_dn']}</td></tr>"
            "</tbody></table>"
            "<p class='sub'>A 股 T+1 只能底仓做 T；这票波动大，做 T 重点看日内回踩 MA5/VWAP 而不是死挂 −1.5%。</p></section>")

# ---- 8 回测 ----
body.append("<section class='card' id='s8'><h2>8 · 信号策略回测：三种做法（QQQ≥3% / 主力占比≥7% / 反向）</h2>"
            "<div class=\"chart2\" id=\"chBt\"></div>"
            "<table><thead><tr><th>信号</th><th>n</th><th>开→收 均(t)</th><th>开→持5日 均(t)</th><th>开→次日开 均(t)</th></tr></thead><tbody>")
for b in D["bt2"]:
    def cell(x):
        if not x or x.get("avg") is None: return "—"
        return f"<span class='{'up' if x['avg']>0 else 'dn'}'>{x['avg']:+.2f}%</span>（t {x['t']}）"
    body.append(f"<tr><td>{esc(b['name'])}</td><td>{b['n']}</td><td>{cell(b['intra'])}</td><td>{cell(b['hold5'])}</td><td>{cell(b['next_open'])}</td></tr>")
body.append("</tbody></table>"
            "<div class='take'><b>一句话：</b>没有一条能直接拿去实盘：QQQ≥3% 隔夜 → 300308 开→收 −0.27%（t −0.43）、持5日 +1.56%（t 1.16 不认）；主力≥7% 开→收 +0.66%（t 1.76 不认）、次日开 +0.87%（t 2.09 过线但很弱）；反向（QQQ≤−3%）开→收 +0.38%（t 0.86）也不显著。只有「占比≤−7% 后持5日」t 3.01 但那是熊市β，不是 alpha。</div></section>")

# ---- 9 反向 ----
body.append("<section class='card' id='s9'><h2>9 · 反向信号：QQQ ≤ −3% / 主力占比 ≤ −7%</h2>"
            f"<p class='sub'>QQQ≤−3% 去重后 {D['sigs']['qdn']} 个信号；主力占比≤−7% {D['sigs']['rdn']} 个。看次日是不是低开、低开之后能不能接。</p>"
            "<table><thead><tr><th>信号</th><th>n</th><th>次日缺口</th><th>缺口胜率</th><th>次日开→收</th></tr></thead><tbody>")
for nm, s, n in (("QQQ≤−3%", D["bt2"][2], D["sigs"]["qdn"]), ("主力占比≤−7%", D["bt2"][3], D["sigs"]["rdn"])):
    body.append(f"<tr><td>{nm}</td><td>{s['n']}</td><td class='dn'>{s['gap']['avg']:+.2f}%（t {s['gap']['t']}）</td>"
                f"<td>{100-s['gap']['win']:.0f}% 低开</td><td>{s['intra']['avg']:+.2f}%（t {s['intra']['t']}）</td></tr>")
body.append("</tbody></table>"
            "<div class='take'><b>一句话：</b>负信号有东西：QQQ≤−3% 隔夜 → 300308 次日缺口均 <b>−1.91%（t −3.68，85% 低开）</b>，低开后开→收 +0.38% 回补一点；主力占比≤−7% 后缺口 0.04% 没用——低开买回这招只在 QQQ 那条线成立。</div></section>")

# ---- 10 大阳 ----
big = D["big"]
body.append("<section class='card' id='s10'><h2>10 · 大阳日对照：300308 单日 ≥ +9% 的 {} 次，前夜 QQQ 在涨吗？</h2>".format(len(big)) +
            "<div class=\"chart2\" id=\"chBig\"></div>")
qpos = sum(1 for x in big if x["qqq_prev"] is not None and x["qqq_prev"] >= 3)
rho = sum(1 for x in big if (x["ratio"] or 0) >= 7)
body.append("<table><thead><tr><th>日期</th><th>涨幅</th><th>前夜 QQQ</th><th>当日缺口</th><th>主力占比</th></tr></thead><tbody>")
for x in big[-12:][::-1]:
    body.append(f"<tr><td>{x['d']}</td><td class='up'>+{x['pct']:.2f}%</td><td class='{'up' if (x['qqq_prev'] or 0)>0 else 'dn'}'>{x['qqq_prev'] if x['qqq_prev'] is not None else '—'}%</td>"
                f"<td>{x['gap']:+.2f}%</td><td>{x['ratio'] if x['ratio'] is not None else '—'}%</td></tr>")
body.append("</tbody></table>"
            f"<div class='take'><b>一句话：</b>53 次大阳里，前夜 QQQ 涨≥3% 的只有 <b>{qpos} 次</b>；主力占比 ≥7% 的有 <b>{rho} 次（{rho/len(big)*100:.0f}%）</b>——大阳是主力/板块自己拉的，不是 QQQ 隔夜送的。</div></section>")

# ---- 11 领先滞后 ----
body.append("<section class='card' id='s11'><h2>11 · 领先滞后：谁带谁（lag −5~+5 互相关）</h2>"
            "<div class=\"chart2\" id=\"chLag2\"></div>"
            "<div class='take'><b>一句话：</b>新易盛/通信ETF 与 300308 几乎同日（lag 0 最高，0.85 档）；QQQ lag −1 到 0 才 0.20，lag +1 掉到 0.04；创业板指同日 0.75 但次日归零。谁都不领先谁，只共振。—— 想用「同类先动」来预测 300308 下一天，这数据不支持。</div></section>")

# ---- 12 结论三件套 ----
body.append("<section class='card' id='s12'><h2>12 · 结论 · 五维评分卡 + 6 步决策漏斗 + 实盘方案</h2>"
            "<h3>12.1 五维评分（示意：0=无，100=满；人工示意，不是模型输出）</h3><table><thead><tr><th>维度</th><th>分</th><th>依据</th></tr></thead><tbody>")
for x in D["score"]:
    body.append(f"<tr><td>{esc(x['k'])}</td><td><b>{x['v']}</b></td><td style='text-align:left;white-space:normal'>{esc(x['n'])}</td></tr>")
body.append("</tbody></table><h3>12.2 决策漏斗（今天这个信号，一步步筛）</h3><table><thead><tr><th>#</th><th>问题</th><th>答</th><th>依据</th></tr></thead><tbody>")
for f in D["funnel"]:
    body.append(f"<tr><td>{f['step']}</td><td style='text-align:left'>{esc(f['q'])}</td><td><b class='{'up' if f['yes'] else 'dn'}'>{'是' if f['yes'] else '否'}</b></td><td style='text-align:left;white-space:normal'>{esc(f['n'])}</td></tr>")
body.append("</tbody></table><h3>12.3 方案（三条，按可行性排）</h3><table><thead><tr><th>方案</th><th>做法</th><th>依据</th><th>风险</th></tr></thead><tbody>")
for p in D["plans"]:
    body.append(f"<tr><td>{esc(p['k'])}</td><td style='text-align:left;white-space:normal'>{esc(p['how'])}</td><td style='text-align:left;white-space:normal'>{esc(p['basis'])}</td><td style='text-align:left;white-space:normal'>{esc(p['risk'])}</td></tr>")
body.append("</tbody></table><div class='take'><b>裁决：</b>不是方向信号，别用 QQQ 隔夜持 300308 隔夜单。要做只在开盘半小时按：主力占比≥7%（Q5）当天开→收 +4.31% 那套是「当天同向」——盘中看不了全量，只能复盘验证。真要做：先 paper ≥20 笔；单笔止损、不加仓、不隔夜。</div></section>")

# ---- 13 排雷 ----
hn = E["holder_num"]; org = E["org"]; rz = E["rz"]
body.append("<section class='card' id='s13'><h2>13 · 公司层 / 筹码层 / 情绪层（排雷）</h2>"
            "<h3>股东户数（东财 RPT_HOLDERNUMLATEST）</h3><table><thead><tr><th>期</th><th>户数</th><th>环比</th><th>人均持股</th></tr></thead><tbody>"
            f"<tr><td>{hn['date']} vs {hn['pre_date']}</td><td>{hn['num']} → {hn['pre']}</td><td class='up'>+{hn['chg']}%</td><td>{hn['avg']:.0f} 股</td></tr>"
            "</tbody></table>"
            "<h3>基金持仓（东财 RPT_MAIN_ORGHOLD，ORG_TYPE=基金）</h3>"
            "<table><thead><tr><th>报告期</th><th>基金家数</th><th>持股(万股)</th><th>占流通%</th><th>变动</th></tr></thead><tbody>")
for o in org:
    body.append(f"<tr><td>{o['date']}</td><td>{o['n']}</td><td>{o['shares']:.0f}</td><td>{o['free_pct']}%</td><td class='dn'>{esc(o['chg'])} {o['chg_num']} 万股（{o.get('chg_ratio')}%）</td></tr>")
body.append("</tbody></table>"
            "<h3>融资融券（东财 RPTA_WEB_RZRQ_GGMX）</h3>"
            f"<p class='sub' style='font-size:12.5px;color:#c7d2e0'>{rz['date']} · 融资余额 <b>{rz['rzye']} 亿</b> · 占流通市值 <b>{rz['zzb']}%</b> · 融券余额 {rz['rqye']} 亿 · 当日融资买入 {rz['mre']} 亿 / 偿还 {rz['che']} 亿</p>"
            "<h3>大宗交易（东财 RPT_DATA_BLOCKTRADE，近 10 笔）</h3>"
            "<table><thead><tr><th>日期</th><th>价</th><th>溢价</th><th>金额(万)</th><th>买方</th><th>卖方</th></tr></thead><tbody>")
for b in E["block"]:
    body.append(f"<tr><td>{b['date']}</td><td>{b['price']}</td><td>{b['prem']}%</td><td>{b['amt']:.0f}</td><td style='text-align:left'>{esc(b['buyer'])}</td><td style='text-align:left'>{esc(b['seller'])}</td></tr>")
body.append("</tbody></table>"
            f"<p class='sub'>近 10 笔大宗合计 <b>{E['block_total']} 亿</b>，12-15 一笔 2300 万「中信杭州庆春路→机构专用」，12-11 两笔机构对机构 2.24 亿（折价 0）。</p>"
            "<h3>质押（东财 RPT_CSDC_LIST）</h3>"
            f"<p class='sub' style='font-size:12.5px;color:#c7d2e0'>最后一条质押记录 {E['pledge_last'][0]['date']}，比例 {E['pledge_last'][0]['ratio']}% —— <b>无近期质押</b>。</p>"
            "<h3>业绩预告（东财 RPT_PUBLIC_OP_NEWPREDICT）</h3>"
            "<table><thead><tr><th>报告期</th><th>公告日</th><th>类型</th><th>净利(亿)</th><th>内容</th></tr></thead><tbody>")
for p in E["predict"]:
    body.append(f"<tr><td>{p['report']}</td><td>{p['notice']}</td><td>{esc(p['type'])}</td><td>{p['lo']}~{p['hi']}</td><td style='text-align:left;white-space:normal'>{esc(p['txt'])}</td></tr>")
body.append("</tbody></table>"
            f"<h3>龙虎榜 / 估值</h3><p class='sub' style='font-size:12.5px;color:#c7d2e0'>龙虎榜：{E['lhb_note']}（游资套路不成立）。动态 PE <b>{E['pe']}</b>。12-17 超大单流入 {E['super_in']} 亿 / 流出 {E['super_out']} 亿。</p>"
            "<h3>十大流通股东（" + str(D["hdate"]) + "）</h3>"
            "<table><thead><tr><th>股东</th><th>占流通%</th><th>变动</th><th>类型</th></tr></thead><tbody>")
for h in D["holders"]:
    body.append(f"<tr><td>{esc(h['name'])}</td><td>{h['pct']:.2f}%</td><td>{esc(h['chg'])}</td><td>{esc(h['typ'])}</td></tr>")
body.append("</tbody></table><h3>财务（东财 fin csv）</h3>"
            "<table><thead><tr><th>报告期</th><th>ROE</th><th>净利(亿)</th><th>营收(亿)</th><th>EPS</th><th>公告日</th></tr></thead><tbody>")
for k in sorted(D["fin"], reverse=True):
    v = D["fin"][k]
    body.append(f"<tr><td>{k}</td><td>{v['roe']}%</td><td>{float(v['net'])/1e8:.1f}</td><td>{float(v['rev'])/1e8:.1f}</td><td>{v['eps']}</td><td>{v['notice']}</td></tr>")
body.append("</tbody></table>"
            "<div class='take'><b>一句话：</b>公司层干净（无质押、预增 95%~136%、ROE 44%、PE 18）；筹码层在<b>出货</b>——基金三季连减（−16.8%→−6.9%→−1.5%），6 月底股东户数 15.4 万→20.6 万（+33%）筹码散到散户，融资余额 171 亿占流通 3.49%。</div></section>")

# ---- 14 变量库 ----
body.append("<section class='card' id='s14'><h2>14 · 变量库（每加一个维度记一行）</h2>"
            "<table><thead><tr><th>变量</th><th>来源</th><th>n</th><th>结果</th><th>t</th><th>判决</th></tr></thead><tbody>")
for v in D["vars"]:
    body.append(f"<tr><td>{esc(v['name'])}</td><td>{esc(v['src'])}</td><td>{v['n']}</td><td style='white-space:normal;text-align:left'>{esc(v['res'])}</td>"
                f"<td>{'—' if v['t'] is None else v['t']}</td><td><span class='tag {'live' if v['verdict']=='keep' else 'dead'}'>{esc(v['verdict'])}</span></td></tr>")
body.append("</tbody></table><p class='sub'>filter=只做过滤；keep=t≥2 可留；dead=写死因。规则：t&lt;2 或 n&lt;10 不认。</p></section>")


# ---- 15 分布图 ----
DS = D["dist"]
def st_row(name, key):
    x = DS[key]["st"]
    return (f"<tr><td>{name}</td><td>{x['n']}</td><td class='{'up' if x['avg']>0 else 'dn'}'>{x['avg']:+.2f}%</td><td>{x['med']:+.2f}%</td>"
            f"<td>{x['p10']:+.2f}% ~ {x['p90']:+.2f}%</td><td>{x['pos']}%</td></tr>")
body.append("<section class='card' id='s15'><h2>15 · 分布图：信号次日涨跌幅 / 缺口 / 开盘→收 的分布（不是只看均值）</h2>"
            "<h3>15.1 QQQ ≥3% 隔夜 → 300308 次日：缺口 vs 全天涨幅 vs 开盘→收（n=33）</h3>"
            "<div class=\"chart2\" id=\"chH1\"></div>"
            "<h3>15.2 QQQ ≤−3% 隔夜 → 300308 次日 缺口（n=39，反向）</h3>"
            "<div class=\"chart2\" id=\"chH2\"></div>"
            "<h3>15.3 主力占比 ≥7% 当日 开→收 分布（n=147）</h3>"
            "<div class=\"chart2\" id=\"chH3\"></div>"
            "<h3>15.4 高开日：主力占比正 vs 负 的 开→收 分布（n=160 vs 81）</h3>"
            "<div class=\"chart2\" id=\"chH4\"></div>"
            "<table><thead><tr><th>组</th><th>n</th><th>均值</th><th>中位</th><th>P10~P90</th><th>正数占比</th></tr></thead><tbody>")
for nm, key in [("QQQ≥3% 次日 缺口", "up_gap"), ("QQQ≥3% 次日 全日涨幅", "up_fn"), ("QQQ≥3% 次日 开→收", "up_intra"),
                ("QQQ≤−3% 次日 缺口", "dn_gap"), ("QQQ≤−3% 次日 全日涨幅", "dn_fn"),
                ("主力≥7% 当日 开→收", "rup_intra"), ("主力≥7% 次日 全日涨幅", "rup_next"),
                ("高开日 主力正 开→收", "ho_pos"), ("高开日 主力负 开→收", "ho_neg"), ("全样本 800 日涨跌", "all_ret")]:
    body.append(st_row(nm, key))
body.append("</tbody></table>"
            "<div class='take'><b>一句话：</b>分布比均值诚实：QQQ≥3% 次日 缺口均值 +1.81% 但中位只有 +0.95%（P10 −0.06、P90 +6.19，右尾拉高）；开→收均值 −0.27%、中位 −0.27%、45% 收阳 —— 上下各一半，不是「高开必走低」。主力≥7% 当日开→收均值 +4.28% 中位 +3.84%（P10 +0.40、92% 收阳）是真肉；但次日全日 +0.43%、中位 −0.12%、49% 正 —— 隔夜就散了。高开日 主力正 +2.10% vs 主力负 −2.95%，分布几乎不重叠。</div></section>")

body.append("<footer>仅供自用研究，不构成投资建议 · 生成 2026-12-18 · 数据：腾讯 fqkline（300308 + 22 同类）+ baostock 全历史 + 新浪 MoneyFlow + 东财 F10 / fin csv + QQQ usQQQ.OQ</footer></div>")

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
 dataZoom:[{type:'inside',xAxisIndex:[0,1],start:60,end:100}],
 series:[{name:'K',type:'candlestick',data:o,itemStyle:{color:'#f05252',color0:'#22c55e',borderColor:'#f05252',borderColor0:'#22c55e'}},
  {name:'MA5',type:'line',data:ma(c,5),symbol:'none',lineStyle:{width:1,color:'#fbbf24'}},{name:'MA10',type:'line',data:ma(c,10),symbol:'none',lineStyle:{width:1,color:'#60a5fa'}},
  {name:'MA20',type:'line',data:ma(c,20),symbol:'none',lineStyle:{width:1,color:'#f472b6'}},{name:'MA60',type:'line',data:ma(c,60),symbol:'none',lineStyle:{width:1,color:'#a78bfa'}},
  {name:'MA120',type:'line',data:ma(c,120),symbol:'none',lineStyle:{width:1,color:'#2dd4bf'}},{name:'MA250',type:'line',data:ma(c,250),symbol:'none',lineStyle:{width:1,color:'#94a3b8'}},
  {name:'量',type:'bar',xAxisIndex:1,yAxisIndex:1,data:v,itemStyle:{color:'#475569'}}]});RO(ch)})();

(function(){const N=D.norm,ch=C('chNorm');if(!ch)return;
const S=[['self','300308','#f472b6'],['sz300502','新易盛','#fbbf24'],['sh515880','通信ETF','#60a5fa'],['sz399006','创业板指','#22c55e'],['sz300394','天孚通信','#a78bfa']];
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
 visualMap:{min:-0.1,max:0.9,orient:'horizontal',left:'center',bottom:0,calculable:false,textStyle:{color:'#7d8aa0',fontSize:9},
   inRange:{color:['#1d4ed8','#0e7490','#15803d','#facc15','#f05252']}},
 series:[{type:'heatmap',data:pts,label:{show:true,color:'#fff',fontSize:8,formatter:p=>p.value[2]},emphasis:{itemStyle:{borderColor:'#fff'}}}]});RO(ch)})();

(function(){const R=D.roll,ch=C('chRoll');if(!ch)return;
const S=[['sz300502','新易盛','#fbbf24'],['sh515880','通信ETF','#60a5fa'],['sz399006','创业板指','#22c55e'],['sz300394','天孚通信','#a78bfa'],['QQQ','QQQ','#94a3b8']];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,
 legend:{data:S.map(x=>x[1]),top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:28},
 xAxis:{type:'category',data:R.d,axisLabel:{color:'#7d8aa0',fontSize:9,interval:Math.floor(R.d.length/6)},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{min:0,max:1,axisLabel:{color:'#7d8aa0',fontSize:10},...SPL},
 series:S.map(x=>({name:x[1],type:'line',data:R[x[0]],symbol:'none',lineStyle:{width:1.4,color:x[2]},itemStyle:{color:x[2]}}))});RO(ch)})();

function lagChart(id){const L=D.lag,ch=C(id);if(!ch)return;
const S=[['QQQ','QQQ','#94a3b8'],['新易盛','新易盛','#fbbf24'],['通信ETF','通信ETF','#60a5fa'],['创业板指','创业板指','#22c55e']];
const lags=[-5,-4,-3,-2,-1,0,1,2,3,4,5];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis',axisPointer:{type:'shadow'}},
 legend:{data:S.map(x=>x[1]),top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:28},
 xAxis:{type:'category',data:lags.map(x=>'lag '+x),axisLabel:{color:'#7d8aa0',fontSize:9},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{min:-0.2,max:1,axisLabel:{color:'#7d8aa0',fontSize:10},...SPL},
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

(function(){const P=D.peer_sig.filter(x=>x.ret!==null&&x.gap_win!==null),ch=C('chPeerSig');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis',axisPointer:{type:'shadow'}},
 legend:{data:['次日缺口%','开盘→收%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:50},
 xAxis:{type:'category',data:P.map(x=>x.name.replace(/ .*/,'')),axisLabel:{color:'#7d8aa0',fontSize:9,rotate:35},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},
 series:[{name:'次日缺口%',type:'bar',data:P.map(x=>x.gap),itemStyle:{color:'#f05252'}},
         {name:'开盘→收%',type:'bar',data:P.map(x=>x.ret),itemStyle:{color:'#22c55e'}}]});RO(ch)})();

(function(){const k=D.kline.slice(-60),d=k.map(r=>r[0].slice(5)),amp=k.map((r,i)=>+( (r[3]-r[4])/(i?k[i-1][2]:r[2])*100 ).toFixed(2));
const ch=C('chT');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis'},grid:{left:44,right:12,top:26,bottom:44},
 xAxis:{type:'category',data:d,axisLabel:{color:'#7d8aa0',fontSize:9,rotate:45,interval:3},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},
 series:[{type:'bar',name:'日振幅%',data:amp,itemStyle:{color:'#fbbf24'}}]});RO(ch)})();

(function(){const B=D.bt2,ch=C('chBt');if(!ch)return;
const names=B.map(x=>x.name.replace(/ →.*/,'').replace('（反向）','反'));
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{...TIP,trigger:'axis',axisPointer:{type:'shadow'}},
 legend:{data:['开→收%','开→持5日%','开→次日开%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:50},
 xAxis:{type:'category',data:names,axisLabel:{color:'#7d8aa0',fontSize:9,rotate:18},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},
 series:[{name:'开→收%',type:'bar',data:B.map(x=>x.intra.avg),itemStyle:{color:'#f05252'}},
         {name:'开→持5日%',type:'bar',data:B.map(x=>x.hold5.avg),itemStyle:{color:'#fbbf24'}},
         {name:'开→次日开%',type:'bar',data:B.map(x=>x.next_open.avg),itemStyle:{color:'#22c55e'}}]});RO(ch)})();

(function(){const B=D.big,ch=C('chBig');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:{trigger:'axis',backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11}},
 legend:{data:['300308 涨幅%','前夜 QQQ%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:44,top:34,bottom:40},
 xAxis:{type:'category',data:B.map(x=>x.d.slice(2)),axisLabel:{color:'#7d8aa0',fontSize:8,interval:3},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:[{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},splitLine:{show:false}}],
 series:[{name:'300308 涨幅%',type:'bar',data:B.map(x=>x.pct),itemStyle:{color:p=>p.value>=15?'#f05252':'#f97316'}},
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
 histChart('chH1',[{name:'缺口%',vals:X.up_gap.vals,color:'#60a5fa'},{name:'全日涨幅%',vals:X.up_fn.vals,color:'#f05252'},{name:'开→收%',vals:X.up_intra.vals,color:'#22c55e'}]);
 histChart('chH2',[{name:'QQQ≤−3% 次日缺口%',vals:X.dn_gap.vals,color:'#22c55e'}]);
 histChart('chH3',[{name:'主力≥7% 当日开→收%',vals:X.rup_intra.vals,color:'#f05252'}]);
 histChart('chH4',[{name:'高开·主力占比正%',vals:X.ho_pos.vals,color:'#f05252'},{name:'高开·主力占比负%',vals:X.ho_neg.vals,color:'#22c55e'}]);
})();
"""
doc = ("<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
       "<title>300308 中际旭创 · 单股量化研究</title>"
       f"<style>{CSS}</style></head><body>"
       + "\n".join(body) + f"<script>{ECH}</script><script>{JS.replace('__DATA__', json.dumps(D, ensure_ascii=False, separators=(',', ':')))}</script></body></html>")
open("/root/tmp/300308/300308-v2.html", "w", encoding="utf-8").write(doc)
print("wrote", len(doc))
