# -*- coding: utf-8 -*-
"""300308 中际旭创 · 单股量化标准页 v1"""
import json, time, html

D = json.load(open("/root/tmp/300308/data.json", encoding="utf-8"))
ECH = open("/root/amcp/sim/echarts.min.js", encoding="utf-8").read()
def esc(s): return html.escape(str(s))

K = D["kpi"]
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
body.append("<header><h1>300308 中际旭创 · 单股量化研究</h1>")
body.append(f"<div class='sub'>日线 {K['start']} ~ {K['last']}（{K['n']} 根，腾讯 fqkline qfq）· 主力资金 {D['fl_range'][0]} ~ {D['fl_range'][1]}（新浪 MoneyFlow，{D['vars'][0]['n']} 日）<br>"
            f"同类：创业板指 / 通信ETF 515880 / 新易盛 300502 / 天孚通信 300394 / 立讯精密 002475 · 持有数据 东财 RPT_F10_EH_FREEHOLDERS（{D['hdate']}）<br>"
            f"生成 {time.strftime('%Y-%m-%d %H:%M')} · 按 stock-quant-page 标准 · mk_300308.py + staticify.py</div></header>")

body.append("<div class='wrap'>")
# ---- 阶段结论卡 ----
body.append("<section class='verdict' id='verdict'><div style='font-size:13px;color:#93c5fd;font-weight:600;margin-bottom:8px'>阶段结论 · 现在什么状态</div><div class='row'>")
body.append(f"<div class='vbox v-red'><div class='k'><span class='dot r'></span>价格</div><div class='v'>457.99（+{K['pct']}%）</div><div class='n'>距 6-22 高点 1415.69 跌 {K['dd_hi']}% · 52周 377.96~1415.69</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>趋势</div><div class='v'>底在站 MA20</div><div class='n'>MA5 {K['ma5']} · MA20 {K['ma20']} · MA60 {K['ma60']} · MA120 {K['ma120']} · MA250 {K['ma250']}</div></div>")
body.append(f"<div class='vbox v-grn'><div class='k'><span class='dot g'></span>主力</div><div class='v'>连续 2 日大流入</div><div class='n'>12-16 占比 9.0%（+7.9%）· 12-17 占比 8.1%（+0.7%）</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>动作</div><div class='v'>别追高 · 回踩看 MA20</div><div class='n'>20日 +12.1% · 60日 −49.5% · 日振幅 {K['amp_med']}% 适合做T</div></div>")
body.append("</div><div class='sub' style='margin-top:8px'>灯：传导/相关性真（同类 0.87~0.95）｜主力占比 corr 0.70 可当过滤｜MA60 择时 250 日 1.40x vs 持有 0.81x｜财务 ROE 44 撑着</div></section>")

# ---- TOC ----
body.append("<div class='toc'>" + "".join(f"<a href='#{a}'>{t}</a>" for a, t in [
    ("verdict", "阶段结论"), ("s1", "1 K线"), ("s2", "2 同类相关"), ("s3", "3 主力占比"),
    ("s4", "4 分五档"), ("s5", "5 做T"), ("s6", "6 择时/回测"), ("s7", "7 持有/财务"), ("s8", "8 变量库"), ("s9", "9 排雷/筹码/情绪")]) + "</div>")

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
            "<p class='sub' style='margin:6px 0 0'>6-22 高点 1415.69 → 现在 457.99，腰斩还多（−67.7%）。近 20 日从 380 一带弹了 12%，站上 MA5/MA10/MA20，MA60 还在 574 上面压着。</p></section>")

# ---- 2 同类相关 ----
body.append("<section class='card' id='s2'><h2>2 · 同类/子母关联：同涨同跌 + 相对强弱</h2>"
            "<div class=\"chart2\" id=\"chNorm\"></div>"
            "<table><thead><tr><th>同类</th><th>250日 corr</th><th>60日 corr</th><th>beta</th><th>250日相对强弱</th></tr></thead><tbody>")
for r in D["peer"]:
    body.append(f"<tr><td>{esc(r['name'])}</td><td class='up'>{r['corr250']:.3f}</td><td>{r['corr60']:.3f}</td>"
                f"<td>{r['beta']:.2f}</td><td class='{'up' if r['rs250']>0 else 'dn'}'>{r['rs250']:+.1f}%</td></tr>")
p0 = D["peer"][0]; p2 = D["peer"][2]
body.append("</tbody></table>"
            f"<div class='take'><b>一句话：</b>跟着 <b>新易盛 300502</b>（250日 {p0['corr250']:.3f}、60日 {p0['corr60']:.3f}）和通信ETF 515880 走，结构同一条光模块链；比创业板指（{p2['corr250']:.3f}）更像自己板块。250 日里跑赢光模块兄弟 +15.1%，跑输创业板指 8.7% —— 板块里它算强的。</div>"
            "<p class='sub'>同类真传染，能当过滤：新易盛/通信ETF 先动，旭创大概率跟着动；反之要看它自己主力有没有接。</p></section>")

# ---- 3 主力占比 ----
body.append("<section class='card' id='s3'><h2>3 · 主力占比（ratioamount = 主力净额/成交额）· 近 60 日</h2>"
            "<div class=\"chart\" id=\"chFlow\"></div>"
            f"<div class='take'><b>一句话：</b>这票 <b>主力占比和开盘→收的相关 = {D['corr_ratio']}（n={D['vars'][0]['n']}，t={D['vars'][0]['t']}）</b>，比 QQQ 强得多（那里才 0.32）。"
            f"占比 ≥ 7% 的信号 {D['rt']['sig']} 次，当日开→收 <b>{D['rt']['oc']['avg']:+.2f}%</b>（胜率 {D['rt']['oc']['win']}%、t {D['rt']['oc']['t']}），次日开盘再买只有 {D['rt']['next_open']['avg']:+.2f}%（t {D['rt']['next_open']['t']}）。"
            f"高开日里 corr {D['corr_ratio_ho']}。</div>"
            f"<p class='sub'>12-16 占比 9.0%、开→收 +7.9%；12-17 占比 8.1%、开→收 +0.67% —— 连续两日大流入。注意：当日净额要到收盘后才算得全，盘中只能拿半天估算，所以这是<b>复盘/过滤</b>用的，不是盘中预知。</p></section>")

# ---- 4 分五档 ----
body.append("<section class='card' id='s4'><h2>4 · 高开日（gap&gt;0.3%）主力占比分五档</h2>"
            "<div class=\"chart2\" id=\"chFfq\"></div>")
body.append("<table><thead><tr><th>档位</th><th>占比</th><th>n</th><th>开盘→收</th><th>收阳率</th></tr></thead><tbody>")
for q in D["quint"]:
    body.append(f"<tr><td>Q{q['q']}</td><td>{q['lo']:+.1f}% ~ {q['hi']:+.1f}%</td><td>{q['n']}</td>"
                f"<td class='{'up' if q['intra']>0 else 'dn'}'>{q['intra']:+.2f}%</td><td>{q['win']:.0f}%</td></tr>")
q1, q5 = D["quint"][0], D["quint"][-1]
body.append("</tbody></table>"
            f"<div class='take'><b>一句话：</b>单调得很干净：Q1 {q1['intra']:+.2f}%（{q1['win']:.0f}% 收阳）→ Q5 {q5['intra']:+.2f}%（{q5['win']:.0f}% 收阳）。高开 + 主力大流出 = 出货，别接；高开 + 大流入 = 接着冲。</div></section>")

# ---- 5 做T ----
body.append("<section class='card' id='s5'><h2>5 · 做 T 层（近 120 日，保守法）</h2>"
            f"<div class='take'><b>一句话：</b>日均振幅 <b>{K['amp_med']}%</b>，这票天生适合做T；但「−1.5% 挂单买入、收盘卖」120 天触发 {D['t_stats']['touch']} 次（{D['t_stats']['touch_rate']}%），平均只赚 <b>{D['t_stats']['avg']}%</b>（胜率 {D['t_stats']['win']}%），扣手续费基本白忙。"
            f"120 日开盘→收平均 {D['intra_stats']['avg']}%（收阳 {D['intra_stats']['win']}%）。</div>"
            "<table><thead><tr><th>项</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>日均振幅（60日中位）</td><td>{K['amp_med']}%</td></tr>"
            f"<tr><td>12-17 振幅</td><td>{K['amp_last']}%</td></tr>"
            f"<tr><td>−1.5% 挂单触发率（120日）</td><td>{D['t_stats']['touch_rate']}%</td></tr>"
            f"<tr><td>挂单成交→收盘均收益</td><td>{D['t_stats']['avg']}%</td></tr>"
            f"<tr><td>60日高开（&gt;0.3%）/ 低开（&lt;−0.3%）</td><td>{D['gap_up']} / {D['gap_dn']}</td></tr>"
            "</tbody></table>"
            "<p class='sub'>A 股 T+1，只能底仓做 T；这票波动大，做 T 重点看日内回踩 MA5/VWAP 而不是死挂 −1.5%。</p></section>")

# ---- 6 择时 ----
body.append("<section class='card' id='s6'><h2>6 · 回测：均线择时 vs 买入持有（近 250 日）</h2>"
            "<table><thead><tr><th>策略</th><th>终值</th><th>买入持有</th><th>交易次数</th><th>判决</th></tr></thead><tbody>")
for nm, r in (("收盘站上 MA20 买/跌破卖", D["ma20s"]), ("收盘站上 MA60 买/跌破卖", D["ma60s"])):
    body.append(f"<tr><td>{nm}</td><td class='{'up' if r['nav']>r['bh'] else 'dn'}'>{r['nav']:.2f}x</td><td>{r['bh']:.2f}x</td>"
                f"<td>{r['trades']}</td><td>{'跑赢' if r['nav']>r['bh'] else '跑输'}</td></tr>")
body.append("</tbody></table>"
            "<p class='sub'>250 日单票回测（次日开盘换仓 0.15% 费）—— 样本就一段大熊市，MA60 6 笔 1.40x 看着好，但是「熊市空仓」不是 alpha，不能当策略；只说明这票趋势破了要躲。</p></section>")

# ---- 7 持有/财务 ----
body.append("<section class='card' id='s7'><h2>7 · 筹码 + 财务排雷</h2><h3>十大流通股东（" + str(D["hdate"]) + "）</h3>"
            "<table><thead><tr><th>股东</th><th>占流通%</th><th>变动</th><th>类型</th></tr></thead><tbody>")
for h in D["holders"]:
    body.append(f"<tr><td>{esc(h['name'])}</td><td>{h['pct']:.2f}%</td><td>{esc(h['chg'])}</td><td>{esc(h['typ'])}</td></tr>")
body.append("</tbody></table><h3>财务（东财 fin csv）</h3>"
            "<table><thead><tr><th>报告期</th><th>ROE</th><th>净利(亿)</th><th>营收(亿)</th><th>EPS</th><th>公告日</th></tr></thead><tbody>")
for k in sorted(D["fin"], reverse=True):
    v = D["fin"][k]
    body.append(f"<tr><td>{k}</td><td>{v['roe']}%</td><td>{float(v['net'])/1e8:.1f}</td><td>{float(v['rev'])/1e8:.1f}</td>"
                f"<td>{v['eps']}</td><td>{v['notice']}</td></tr>")
body.append("</tbody></table>"
            "<p class='sub'>Q3 ROE 44.26%、净利 222 亿同比大增；香港中央结算减持 520 万股，创业板ETF 加 1668 万股。财务没雷，筹码看北向/基金进出。</p></section>")

# ---- 8 变量库 ----
body.append("<section class='card' id='s8'><h2>8 · 变量库（每加一个维度记一行）</h2>"
            "<table><thead><tr><th>变量</th><th>来源</th><th>n</th><th>结果</th><th>t</th><th>判决</th></tr></thead><tbody>")
for v in D["vars"]:
    body.append(f"<tr><td>{esc(v['name'])}</td><td>{esc(v['src'])}</td><td>{v['n']}</td><td style='white-space:normal;text-align:left'>{esc(v['res'])}</td>"
                f"<td>{'' if v['t'] is None else v['t']}</td><td><span class='tag {'live' if v['verdict']=='keep' else 'dead'}'>{esc(v['verdict'])}</span></td></tr>")
body.append("</tbody></table><p class='sub'>filter=只做过滤；keep=t≥2 可留；dead=写死因。规则：t&lt;2 或 n&lt;10 不认。</p></section>")


# ---- 9 公司层/筹码/情绪排雷 ----
E = D["ext"]
hn = E["holder_num"]; org = E["org"]; rz = E["rz"]
body.append("<section class='card' id='s9'><h2>9 · 公司层 / 筹码层 / 情绪层（排雷）</h2>"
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
            f"<p class='sub'>近 10 笔大宗合计 <b>{E['block_total']} 亿</b>，12-15 一笔 2300 万是「中信杭州庆春路→机构专用」，12-11 两笔机构对机构 2.24 亿（折价 0）。</p>"
            "<h3>质押（东财 RPT_CSDC_LIST）</h3>"
            f"<p class='sub' style='font-size:12.5px;color:#c7d2e0'>最后一条质押记录是 {E['pledge_last'][0]['date']}，比例 {E['pledge_last'][0]['ratio']}% —— <b>无近期质押</b>。</p>"
            "<h3>业绩预告（东财 RPT_PUBLIC_OP_NEWPREDICT）</h3>"
            "<table><thead><tr><th>报告期</th><th>公告日</th><th>类型</th><th>净利(亿)</th><th>内容</th></tr></thead><tbody>")
for p in E["predict"]:
    body.append(f"<tr><td>{p['report']}</td><td>{p['notice']}</td><td>{esc(p['type'])}</td><td>{p['lo']}~{p['hi']}</td><td style='text-align:left;white-space:normal'>{esc(p['txt'])}</td></tr>")
body.append("</tbody></table>"
            f"<h3>龙虎榜 / 估值</h3><p class='sub' style='font-size:12.5px;color:#c7d2e0'>龙虎榜：{E['lhb_note']}（游资套路这条对旭创<b>不成立</b>）。动态 PE <b>{E['pe']}</b>。12-17 超大单流入 {E['super_in']} 亿 / 流出 {E['super_out']} 亿。</p>"
            "<div class='take'><b>一句话：</b>公司层干净（无质押、业绩预增 95%~136%、ROE 44%、PE 18）；筹码层在<b>出货</b>——基金连续 3 季减仓（−16.8% → −6.9% → −1.5%），6 月底股东户数从 15.4 万暴增到 20.6 万（+33%）说明<b>筹码在从机构散到散户手里</b>，人均持股 5422 股；融资余额 171 亿占流通 3.5% 是杠杆资金在接。这跟 12-16/17 主力大幅流入不矛盾——主力是短线，基金是长线。</div></section>")

body.append("<footer>仅供自用研究，不构成投资建议 · 生成 2026-12-18 · 数据：腾讯 fqkline（sz300308 + 同类）+ 新浪 MoneyFlow + 东财 F10 / fin csv</footer></div>")

JS = r"""
const D = __DATA__;
const C=(id)=>{const el=document.getElementById(id);if(!el||!window.echarts)return null;return echarts.init(el,null,{renderer:'canvas'})};
const RO=(c)=>window.addEventListener('resize',()=>c.resize());
function ma(a,n){const o=[];let s=0;for(let i=0;i<a.length;i++){s+=a[i];if(i>=n)s-=a[i-n];o.push(i>=n-1?+(s/n).toFixed(2):null)}return o}

(function(){const k=D.kline,d=k.map(r=>r[0]),o=k.map(r=>[r[1],r[2],r[4],r[3]]),c=k.map(r=>r[2]),v=k.map(r=>r[5]);
const ch=C('chK');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',
 tooltip:{trigger:'axis',axisPointer:{type:'cross'},backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11}},
 legend:{data:['MA5','MA10','MA20','MA60','MA120','MA250'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},
 grid:[{left:58,right:14,top:30,height:270},{left:58,right:14,top:330,height:80}],
 xAxis:[{type:'category',data:d,gridIndex:0,axisLabel:{show:false},axisLine:{lineStyle:{color:'#334155'}},axisTick:{show:false}},
        {type:'category',data:d,gridIndex:1,axisLabel:{color:'#7d8aa0',fontSize:9,interval:Math.floor(d.length/6)},axisLine:{lineStyle:{color:'#334155'}},axisTick:{show:false}}],
 yAxis:[{scale:true,gridIndex:0,splitLine:{lineStyle:{color:'#1f2937'}},axisLabel:{color:'#7d8aa0',fontSize:10}},
        {scale:true,gridIndex:1,splitNumber:2,splitLine:{lineStyle:{color:'#1f2937'}},axisLabel:{color:'#7d8aa0',fontSize:9}}],
 dataZoom:[{type:'inside',xAxisIndex:[0,1],start:60,end:100}],
 series:[{name:'K',type:'candlestick',data:o,itemStyle:{color:'#f05252',color0:'#22c55e',borderColor:'#f05252',borderColor0:'#22c55e'}},
  {name:'MA5',type:'line',data:ma(c,5),symbol:'none',lineStyle:{width:1,color:'#fbbf24'}},
  {name:'MA10',type:'line',data:ma(c,10),symbol:'none',lineStyle:{width:1,color:'#60a5fa'}},
  {name:'MA20',type:'line',data:ma(c,20),symbol:'none',lineStyle:{width:1,color:'#f472b6'}},
  {name:'MA60',type:'line',data:ma(c,60),symbol:'none',lineStyle:{width:1,color:'#a78bfa'}},
  {name:'MA120',type:'line',data:ma(c,120),symbol:'none',lineStyle:{width:1,color:'#2dd4bf'}},
  {name:'MA250',type:'line',data:ma(c,250),symbol:'none',lineStyle:{width:1,color:'#94a3b8'}},
  {name:'量',type:'bar',xAxisIndex:1,yAxisIndex:1,data:v,itemStyle:{color:'#475569'}}]});RO(ch)})();

(function(){const N=D.norm,ch=C('chNorm');if(!ch)return;
const S=[['self','中际旭创','#f472b6'],['sz300502','新易盛','#fbbf24'],['sh515880','通信ETF','#60a5fa'],['sz399006','创业板指','#22c55e'],['sz300394','天孚通信','#a78bfa']];
ch.setOption({animation:false,backgroundColor:'transparent',
 tooltip:{trigger:'axis',backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11}},
 legend:{data:S.map(x=>x[1]),top:0,textStyle:{color:'#7d8aa0',fontSize:10}},
 grid:{left:48,right:12,top:36,bottom:30},
 xAxis:{type:'category',data:N.d,boundaryGap:false,axisLabel:{color:'#7d8aa0',fontSize:9,interval:Math.floor(N.d.length/6)},axisLine:{lineStyle:{color:'#334155'}},axisTick:{show:false}},
 yAxis:{scale:true,axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}x'},splitLine:{lineStyle:{color:'#1f2937'}}},
 series:S.map(x=>({name:x[1],type:'line',data:N[x[0]],symbol:'none',lineStyle:{width:x[0]==='self'?2:1.3,color:x[2]},itemStyle:{color:x[2]}}))});RO(ch)})();

(function(){const F=D.fl,ch=C('chFlow');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',
 tooltip:{trigger:'axis',axisPointer:{type:'shadow'},backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11},
  formatter:p=>{const i=p[0].dataIndex,x=F[i];return x.d+'<br>占比 '+(x.ratio*100).toFixed(1)+'%<br>净额 '+x.net+' 亿<br>开→收 '+x.intra+'%'}},
 legend:{data:['主力占比%','开盘→收%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},
 grid:{left:48,right:48,top:30,bottom:56},
 xAxis:{type:'category',data:F.map(x=>x.d.slice(5)),axisLabel:{color:'#7d8aa0',fontSize:9,rotate:45,interval:2},axisLine:{lineStyle:{color:'#334155'}},axisTick:{show:false}},
 yAxis:[{type:'value',axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},splitLine:{lineStyle:{color:'#1f2937'}}},
        {type:'value',axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},splitLine:{show:false}}],
 series:[{name:'主力占比%',type:'bar',data:F.map(x=>+(x.ratio*100).toFixed(1)),itemStyle:{color:p=>p.value>=0?'#f05252':'#22c55e'}},
         {name:'开盘→收%',type:'line',yAxisIndex:1,data:F.map(x=>x.intra),symbol:'none',lineStyle:{width:1.5,color:'#fbbf24'}}]});RO(ch)})();

(function(){const Q=D.quint,ch=C('chFfq');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',
 tooltip:{trigger:'axis',axisPointer:{type:'shadow'},backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11}},
 legend:{data:['开盘→收%','收阳率%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},
 grid:{left:48,right:48,top:30,bottom:30},
 xAxis:{type:'category',data:Q.map(x=>'Q'+x.q+' '+x.lo+'~'+x.hi),axisLabel:{color:'#7d8aa0',fontSize:9,rotate:15},axisLine:{lineStyle:{color:'#334155'}},axisTick:{show:false}},
 yAxis:[{type:'value',axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},splitLine:{lineStyle:{color:'#1f2937'}}},
        {type:'value',min:0,max:100,axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},splitLine:{show:false}}],
 series:[{name:'开盘→收%',type:'bar',data:Q.map(x=>x.intra),itemStyle:{color:p=>p.value>=0?'#f05252':'#22c55e'}},
         {name:'收阳率%',type:'line',yAxisIndex:1,data:Q.map(x=>x.win),symbolSize:6,lineStyle:{color:'#fbbf24',width:2},itemStyle:{color:'#fbbf24'}}]});RO(ch)})();
"""
doc = ("<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
       "<title>300308 中际旭创 · 单股量化研究</title>"
       f"<style>{CSS}</style></head><body>"
       + "\n".join(body) + f"<script>{ECH}</script><script>{JS.replace('__DATA__', json.dumps(D, ensure_ascii=False, separators=(',', ':')))}</script></body></html>")
open("/root/tmp/300308/300308.html", "w", encoding="utf-8").write(doc)
print("wrote", len(doc))
