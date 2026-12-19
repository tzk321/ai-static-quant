# -*- coding: utf-8 -*-
"""603288 海天味业 · 单股量化标准页（22 块）"""
import json, time, html

B = "/root/tmp/603288"
D = json.load(open(B + "/data.json", encoding="utf-8"))
XIT = json.load(open(B + "/exit.json", encoding="utf-8"))
NW = json.load(open(B + "/news.json", encoding="utf-8"))
M5 = json.load(open(B + "/m5_1218.json", encoding="utf-8"))
MIC = json.load(open("/root/tmp/000586/micro/micro.json", encoding="utf-8"))
ECH = open("/root/amcp/sim/echarts.min.js", encoding="utf-8").read()

def esc(s): return html.escape(str(s))

K = D["kpi"]; E = D["ext"]; T = D["today"]; X = D["dist"]
BH = D["bt"]["flow_hi"]; BL = D["bt"]["flow_lo"]
TS = D["t_stats"]; IS = D["intra_stats"]; M20 = D["ma20s"]; M60 = D["ma60s"]
AN = NW["ann"]; BG = D["big"]


# ===== 算法卡（数据源 / 公式 / 样本 / 字段 / 重跑）=====
ALGOS = {
 "verdict": ("阶段结论", "综合 kpi / rt / bt / t_stats / ma20s / heat / fin", "全部读 data.json 与 exit.json 派生，见各节", "—", "kpi.* / rt.* / bt.* / t_stats.* / ma20s.* / heat[*]", "python3 analyze.py && python3 exit.py"),
 "s0": ("0 今日验证", "baostock gz 末行 + 腾讯 qt 12-18 快照", "gap=o/pc−1；intra=c/o−1；pct=c/pc−1；对照历史 ≥7% 信号次日 bt.flow_hi", "历史 n=157", "today.* / bt.flow_hi.*", "python3 analyze.py"),
 "s05": ("0.5 出场规则", "baostock gz 全历史", "信号日=主力占比≥7% 收盘买；次日开/收、持 N 日、跌破 MA5、到不再新高 2% 卖出；t=mean/(sd/√n)", "n=156（exit.json）", "exit.json next_open/next_close/hold1..20/ma5_break", "python3 exit.py"),
 "s1": ("1 日K + 均线", "baostock /root/quant/data/all_daily_bs/603288.sh.csv.gz（1931 根）", "MA_n=近 n 日 close 均；ret_n=c/c[t−n]−1；vol=std(日收益)×√252", "n=1931", "kpi.ma5/20/60/120/250, kpi.ret20/60/250, kpi.vol20/60", "python3 analyze.py"),
 "s2": ("2 同类归一化", "新浪 K（28 只同类 800 根）+ baostock gz", "自价/区间首日价；同类 = sh600872/sz002507/sh603345/sh515170", "250 日", "norm.*", "python3 analyze.py"),
 "s3": ("3 相关性三图", "新浪 K 28 只 + QQQ（腾讯 usQQQ.OQ 1601 根）+ baostock gz", "Pearson corr(日收益)；beta=cov/var；rs=相对收益；滚动 60 日；lag −5~+5 互相关", "corr250 n≈250；rolling 窗 60", "peer[*] / heat[*] / roll.* / lag.*", "python3 analyze.py"),
 "s4": ("4 主力占比", "新浪 MoneyFlow.ssl_qsfx_zjlrqs（600 条，去 ST/停牌）", "ratio=ratioamount（主力净额/成交额）；intra=c/o−1；corr(ratio,intra)", "n=599 日", "fl[*] / corr_ratio / corr_ratio_ho", "python3 analyze.py"),
 "s5": ("5 五分位", "同上", "高开日 gap>0.3% 按 ratio 排序切 5 等份，各档 mean(intra)、收阳率；散点抽样 ≤600", "高开日 n=?", "quint[*] / ffsc", "python3 analyze.py"),
 "s6": ("6 信号次日", "同上 + baostock gz", "信号日 ratio≥7% / ≤−7%；次日 gap/intra/full、开→次日开、开→持 5 日；t=mean/(sd/√n)", "hi n=157 / lo n=182", "rt.* / bt.flow_hi.* / bt.flow_lo.*", "python3 analyze.py"),
 "s7": ("7 做 T", "baostock gz 近 120 日", "挂单价=min(o,prev_c)×0.985；触发若 low≤价；收益=c/价−1；另算每日 c/o−1", "n=120 日", "t_stats.* / intra_stats.* / gap_up / gap_dn", "python3 analyze.py"),
 "s8": ("8 MA 择时", "baostock gz 近 250 日", "前一日 c > MA_n 才持有当日收益；换手扣 0.15% 单边；对比买入持有", "samp=250，MA20 34 笔 / MA60 9 笔", "ma20s.* / ma60s.*", "python3 analyze.py"),
 "s9": ("9 反向信号", "新浪 MoneyFlow + baostock gz", "ratio≤−7% 的次日 gap/intra/full/hold5 均值与 t", "n=182", "bt.flow_lo.*", "python3 analyze.py"),
 "s10": ("10 大阳对照", "baostock gz + 腾讯 QQQ", "当日 pct≥4% 记大阳；前夜=最近一根 QQQ 日收益；占比=当日 ratio", "n=74（2024-07 前无占比为空）", "big[*]（字段 d/pct/qqq_prev/ratio/gap）", "python3 analyze.py"),
 "s11": ("11 领先滞后", "新浪 K + QQQ", "lag k = corr(本股 t 日收益, 对照 t+k 日收益)，k∈[−5,5]", "n≈800", "lag.*", "python3 analyze.py"),
 "s12": ("12 结论", "综合以上", "五维评分人工示意；6 步漏斗为规则化检查；方案按可行性排", "—", "kpi/rt/bt/t_stats/ma20s/heat/ext", "—"),
 "s13": ("13 排雷", "东财 datacenter RPT_* 8 表 + astock.lhb MCP + /root/quant/data/fin/*.csv.gz", "原样取字段：占比/变动/质押比例/两融余额/PE", "股东户数接口只到 2025-03-31（旧）", "holders[*]/ext.*/fin.*", "python3 fetch_em.py（见 tools）"),
 "s14": ("14 变量库", "上一轮所有检验的登记", "每行 = name/src/n/res/t/verdict；filter=可用过滤、dead=判死、note=只记录", "8 行", "vars[*]", "python3 analyze.py"),
 "s15": ("15 分布", "新浪 MoneyFlow + baostock gz", "直方按 1% 分箱 −10~10；中位/P10/P90/正占比", "各 n 见上表", "dist.*.st / dist.*.vals", "python3 analyze.py"),
 "s16": ("16 新闻关联", "东财搜索 search-api-web（cmsArticleWebOld，keyword=海天味业）", "每日新闻条数 vs 当日涨幅 / 次日涨幅 / 次日缺口；分档", "390 条 / 58 个交易日", "news.json series / buckets / corr_*", "python3 news.py（news_kq.json 已存）"),
 "s17": ("17 公告关联", "东财 np-anotice-stock（ann_type=A，1133 条）", "有公告日 / 无公告日 / 公告次日平均涨幅与 t；corr(公告条数, 当日)", "2024-01-01 起 717 交易日", "news.json ann.*", "python3 news.py"),
 "s18": ("18 连板分层", "baostock 全市场 5454 只 gz 回算（pool.py）+ 东财 push2ex 涨停池", "逐只累计连板数；次日 gap/pct/晋级/跌停；温度=当日涨停家数三档", "全市场 11.5 万条", "lanes / temp38（000586/micro/micro.json 共用）", "python3 /root/tmp/000586/micro/pool.py"),
 "s19": ("19 席位", "astock.lhb MCP（000586 同源）", "近 180 天上榜次数/机构净额/游资净额", "本票 0 次", "ext.lhb.*", "astock.lhb"),
 "s20": ("20 盘口", "新浪 5m CN_MarketData.getKLineData scale=5 datalen=400（12-18）", "开 30 分钟成交/全天成交；日内最低时点", "48 根", "m5_1218.json", "curl 新浪 5m（见 fetch）"),
 "s14b": ("", "", "", "", "", ""),
}

def _algo_html(sid):
    if sid not in ALGOS or not ALGOS[sid][0]:
        return ""
    nm, src, fm, smp, fld, cmd = ALGOS[sid]
    return ("<div class='algo'>"
            f"<div><span class='k'>源</span><b>{src}</b></div>"
            f"<div><span class='k'>算</span>{fm}</div>"
            f"<div><span class='k'>样本</span>{smp} &nbsp;<span class='k'>字段</span><code>{fld}</code> &nbsp;<span class='k'>重跑</span><code>{cmd}</code></div>"
            "</div>")

def inject_algo(body):
    out = []
    for blk in body:
        for sid in ALGOS:
            if sid and ALGOS[sid][0] and f"id='{sid}'" in blk[:200]:
                a = _algo_html(sid)
                if a:
                    i = blk.find("</h2>")
                    if i >= 0:
                        blk = blk[:i + 5] + a + blk[i + 5:]
                    else:
                        blk = blk + a
        out.append(blk)
    return out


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
.verdict{margin:14px 0 6px;border-radius:14px;border:1px solid #334155;background:linear-gradient(135deg,#131a24,#151b24);padding:14px 16px}
.verdict .row{display:flex;flex-wrap:wrap;gap:10px}
.vbox{flex:1 1 160px;min-width:150px;border-radius:10px;padding:10px 12px;border:1px solid #1f2937;background:#121821}
.vbox .k{font-size:11px;color:#7d8aa0}
.vbox .v{font-size:19px;font-weight:700;margin-top:2px}
.vbox .n{font-size:11.5px;color:#8b98ad;margin-top:3px;line-height:1.5}
.v-red{border-color:#7f1d1d;background:linear-gradient(180deg,#2a1416,#121821)}
.v-yel{border-color:#854d0e;background:linear-gradient(180deg,#221c10,#121821)}
.v-grn{border-color:#166534;background:linear-gradient(180deg,#102018,#121821)}
.v-red .v{color:#f05252}.v-yel .v{color:#fbbf24}.v-grn .v{color:#22c55e}
.dot{display:inline-block;width:7px;height:7px;border-radius:99px;margin-right:4px}
.dot.r{background:#f05252}.dot.y{background:#fbbf24}.dot.g{background:#22c55e}
.chart{height:380px;margin:6px 0}
.chart2{height:280px;margin:6px 0}
.chartimg{width:100%;height:auto;display:block;border-radius:8px}
table{width:100%;border-collapse:collapse;font-size:12.5px;margin:6px 0}
th,td{border-bottom:1px solid #1f2937;padding:6px 8px;text-align:right;white-space:nowrap}
th{color:#8b98ad;font-weight:600;background:#121821}
td:first-child,th:first-child{text-align:left;white-space:normal}
.tag{display:inline-block;font-size:10.5px;font-weight:700;padding:1px 6px;border-radius:5px}
.tag.live{color:#f05252;border:1px solid #7f1d1d;background:#2a1416}
.tag.dead{color:#94a3b8;border:1px solid #475569;background:#121821}
footer{color:#5b6779;font-size:12px;padding:10px 20px 30px;text-align:center}
.algo{background:#0f141c;border:1px dashed #2b3a4d;border-radius:8px;padding:7px 10px;margin:2px 0 10px;font-size:11px;color:#8b98ad;line-height:1.75;overflow-x:auto}
.algo b{color:#93c5fd;font-weight:600}
.algo code{color:#fbbf24;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:10.5px;word-break:break-all}
.algo .k{display:inline-block;color:#64748b;margin-right:4px}
.vf{font-size:11.5px;color:#c7d2e0}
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
body.append("<header><h1>603288 海天味业 · 单股量化研究</h1>")
body.append(f"<div class='sub'>日线 {K['start']} ~ {K['last']}（{K['n']} 根，baostock 全历史）· 主力资金 {D['fl_range'][0]} ~ {D['fl_range'][1]}（新浪 MoneyFlow，{D['vars'][0]['n']} 日）<br>"
            "同类 28 只：千禾味业 / 中炬高新 / 涪陵榨菜 / 恒顺醋业 / 安井食品 / 洽洽食品 / 百润股份 / 李子园 / 绝味食品 / 良品铺子 / 三只松鼠 / 东鹏饮料 / 伊利股份 / 安琪酵母 / 贵州茅台 / 五粮液 / 泸州老窖 / 山西汾酒 / 洋河股份 / 双汇发展 / 重庆啤酒 / 今世缘 / 古井贡酒 / 水井坊 / 食品饮料ETF / 消费ETF / 沪深300ETF / 上证指数 + QQQ<br>"
            f"股东 东财 F10（{D['hdate']}）· 龙虎榜 astock.lhb · 生成 {time.strftime('%Y-%m-%d %H:%M')} · 按 stock-quant-page 22 块标准</div></header>")
body.append("<div class='wrap'>")

# ===== verdict =====
body.append("<section class='verdict' id='verdict'><div style='font-size:13px;color:#93c5fd;font-weight:600;margin-bottom:8px'>阶段结论 · 现在什么状态</div><div class='row'>")
body.append(f"<div class='vbox v-red'><div class='k'><span class='dot r'></span>信号</div><div class='v'>当天有 · 隔夜无</div><div class='n'>12-18 主力占比 {round(D['fl'][-1]['ratio']*100,1)}%（净额 +{D['fl'][-1]['net']} 亿）· 历史占比≥7% 的 {D['rt']['sig']} 次当日开→收 +{D['rt']['oc']['avg']}% 胜 {D['rt']['oc']['win']}% t {D['rt']['oc']['t']} · 次日缺口 +{BH['gap']['avg']}% t {BH['gap']['t']}</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>今日(12-18)</div><div class='v'>低开 {T['gap']}% → 收 {T['c']}（+{T['pct']}%）</div><div class='n'>开 {T['o']} · 高 {T['h']} · 低 {T['l']} · 开→收 +{T['intra']}% · 换手 {T['turnover']}% · 额 {T['amount_yi']} 亿 · 振幅 {T['amp']}%</div></div>")
body.append(f"<div class='vbox v-yel'><div class='k'><span class='dot y'></span>趋势</div><div class='v'>均线纠缠，收在 MA5/10/20/250 下</div><div class='n'>收 {K['close']} · MA5 {K['ma5']} · MA20 {K['ma20']} · MA60 {K['ma60']} · MA120 {K['ma120']} · MA250 {K['ma250']} · 52周高 {K['hi52']} / 低 {K['lo52']} · 距高 {K['dd_hi']}%</div></div>")
body.append(f"<div class='vbox v-grn'><div class='k'><span class='dot g'></span>动作</div><div class='v'>没有做 T 的边 · 不做</div><div class='n'>−1.5% 挂单触发 {TS['touch_rate']}% 均 {TS['avg']}%（t 无）· MA20 择时 {M20['nav']}x vs 持有 {M20['bh']}x（跑输）· 次日持有 5 日 +{BH['hold5']['avg']}% t {BH['hold5']['t']} · PE {E['pe']}</div></div>")
body.append(f"</div><div class='sub' style='margin-top:8px'>灯：主力占比 corr(占比, 开盘→收) {D['corr_ratio']}（高开日 {D['corr_ratio_ho']}）n {D['vars'][0]['n']} t {D['vars'][0]['t']}｜同类最高 食品饮料ETF {D['heat'][0]['same']} / 消费ETF {D['heat'][1]['same']}／茅台 {D['heat'][4]['same']}｜QQQ corr {D['heat'][-1]['same']} 不跟美股｜大阳 {len(BG)} 次前夜 QQQ≥3% {sum(1 for x in BG if (x['qqq_prev'] or 0) >= 3)} 次｜MA20 择时 {M20['nav']}x vs {M20['bh']}x ｜PE {E['pe']}（Q3 ROE {D['fin']['2026-09-30']['roe']}%、净利 {round(float(D['fin']['2026-09-30']['net'])/1e8,1)} 亿）· 质押 {E['pledge_last'][0]['ratio']}% · 近 180 天龙虎榜 {E['lhb']['times']} 次</div></section>")

# ===== sums =====
ROWS = [
    ("s05", "出场", "n", "次日无溢价", f"占比≥7% 收盘买：次日开盘 +{XIT['next_open']['avg']}% t {XIT['next_open']['t']} 胜 {XIT['next_open']['win']}%；持 20 日 +{XIT['hold20']['avg']}% t {XIT['hold20']['t']}"),
    ("s0", "今日", "y", "低开 0.54% 收高 0.90%", f"开→收 +{T['intra']}%、占比 {round(D['fl'][-1]['ratio']*100,1)}%（净额 +{D['fl'][-1]['net']} 亿）"),
    ("s4", "主力占比", "y", "有", f"corr(占比,开→收) {D['corr_ratio']} t {D['vars'][0]['t']} n {D['vars'][0]['n']}；≥7% 当日 +{D['rt']['oc']['avg']}% 胜 {D['rt']['oc']['win']}%"),
    ("s5", "五档", "y", "单调", f"高开日 Q1 {D['quint'][0]['intra']}%（收阳 {D['quint'][0]['win']}%）→ Q5 +{D['quint'][4]['intra']}%（{D['quint'][4]['win']}%）"),
    ("s6", "信号次日", "n", "隔夜不显著", f"次日缺口 +{BH['gap']['avg']}% t {BH['gap']['t']}、开→收 {BH['intra']['avg']}% t {BH['intra']['t']}、持5日 +{BH['hold5']['avg']}% t {BH['hold5']['t']}"),
    ("s3", "相关性", "n", "同类高 / 隔日全 0", f"食品饮料ETF {D['heat'][0]['same']}（次日 {D['heat'][0]['next']}）· 消费ETF {D['heat'][1]['same']} · QQQ {D['heat'][-1]['same']}"),
    ("s7", "做 T", "d", "死", f"−1.5% 挂单触发 {TS['touch_rate']}% 均 {TS['avg']}% 胜 {TS['win']}%"),
    ("s8", "MA 择时", "d", "跑输持有", f"MA20 {M20['nav']}x vs 持有 {M20['bh']}x（{M20['trades']} 笔）· MA60 {M60['nav']}x"),
    ("s9", "反向信号", "n", "边缘", f"≤−7% {BL['n']} 次 次日缺口 {BL['gap']['avg']}% t {BL['gap']['t']}（刚过 2，胜 {BL['gap']['win']}% 低开）"),
    ("s10", "大阳", "n", "跟美股无关", f"{len(BG)} 次大阳（≥4%）前夜 QQQ≥3% 仅 {sum(1 for x in BG if (x['qqq_prev'] or 0) >= 3)} 次"),
    ("s11", "领先滞后", "n", "当天同步", "食品饮料ETF lag0 0.738 → lag+1 0.025；QQQ lag0 −0.019 无"),
    ("s16", "新闻", "n", "零预测力", f"{NW['total']} 条 · corr(当日) {NW['corr_same']} 同日镜像；corr(次日) {NW['corr_next']}、缺口 {NW['corr_ngap']}"),
    ("s17", "公告", "n", "无方向", f"有公告日 {AN['t']['avg']}% t {AN['t']['t']}、无公告日 {AN['non']['avg']}% t {AN['non']['t']}"),
    ("s18", "连板分层", "d", "本票无此结构", "全市场参照：首板次日 +1.72%、3 板 +3.33%、7 板+ +5.48%；海天全历史涨停仅 3 次"),
    ("s19", "席位", "d", "无", f"近 180 天 {E['lhb']['times']} 次龙虎榜（无游资）"),
    ("s20", "盘口", "n", "平常", f"12-18 低开 {T['gap']}% 回升收最高；5m 48 根"),
    ("s12", "结论", "n", "不做 / 只当体检", "五维评分卡 + 6 步漏斗 + 方案三条"),
    ("s13", "排雷", "n", "干净", f"海天集团 {D['holders'][0]['pct']}% 控股 · 质押 {E['pledge_last'][0]['ratio']}% · 龙虎榜 0 次 · PE {E['pe']}"),
    ("s14", "变量库", "n", "8 个变量 3 filter 4 dead 1 note", "只留能过 t 的，死因已记"),
    ("s21", "验证", "y", "一步 20/20 · 二步稳", "重算 vs data vs 页面；前后半 corr 0.602/0.656、≥7% 当日 +1.32/+1.42%"),
    ("s15", "分布", "n", "看中位不看均值", f"占比≥7% 次日开→收 均值 {X['up_intra']['st']['avg']}% 中位 {X['up_intra']['st']['med']}%、正 {X['up_intra']['st']['pos']}%"),
]
body.append("<section class='sums' id='sums'><h2>板块结论 · 点一条跳下去</h2><div class='sub'>每条 = 一句话判决 + 关键数。标签：<span class='stag y'>有</span>信号可做 / <span class='stag n'>无</span>不成立 / <span class='stag d'>死</span>判死 / <span class='stag w'>差</span>风险</div>")
_lb = {'y': '有', 'n': '无', 'd': '死', 'w': '差'}
for _id, _nm, _tag, _v, _tx in ROWS:
    body.append(f"<a class='srow' href='#{_id}'><span class='nm'>{_nm}</span><span class='tx'><span class='stag {_tag}'>{_lb[_tag]}</span><b>{_v}</b> · {_tx}</span><span class='go'>›</span></a>")
body.append("</section>")

# ===== s0 today =====
body.append("<section class='card' id='s0'><h2>0 · 今日验证：12-18 收盘 vs 历史信号</h2>"
            f"<table><thead><tr><th>项</th><th>今日实际</th><th>历史（主力占比≥7% 次日 n={D['bt']['flow_hi']['n']}）</th></tr></thead><tbody>")
body.append(f"<tr><td>开盘缺口</td><td class='dn'>{T['gap']}%</td><td>均 +{BH['gap']['avg']}%（胜 {BH['gap']['win']}% t {BH['gap']['t']}）</td></tr>")
body.append(f"<tr><td>开盘→收盘</td><td class='up'>+{T['intra']}%</td><td>均 {BH['intra']['avg']}%（t {BH['intra']['t']}）</td></tr>")
body.append(f"<tr><td>全日涨跌</td><td class='up'>+{T['pct']}%</td><td>均 +{BH['full']['avg']}%（胜 {BH['full']['win']}% t {BH['full']['t']}）</td></tr>")
body.append(f"<tr><td>开 / 高 / 低 / 收</td><td>{T['o']} / {T['h']} / {T['l']} / {T['c']}</td><td>收在最高（从最高回撤 {T['from_high']}%）</td></tr>")
body.append(f"<tr><td>成交额 / 换手</td><td>{T['amount_yi']} 亿 / {T['turnover']}%</td><td>中位振幅 {K['amp_med']}%</td></tr></tbody></table>")
body.append(f"<div class='take'><b>今天性质：</b>低开 {T['gap']}% 后回升、收在全天最高 {T['h']}（+{T['pct']}%），开→收 +{T['intra']}%，但换手只 {T['turnover']}%、振幅 {T['amp']}%——<b>普通的一天</b>。主力占比 {round(D['fl'][-1]['ratio']*100,1)}%（净额 +{D['fl'][-1]['net']} 亿）在 12-18 属于「当天偏高」：历史占比≥7% 的 {D['rt']['sig']} 次，当日开→收 +{D['rt']['oc']['avg']}%（胜 {D['rt']['oc']['win']}% t {D['rt']['oc']['t']}）；但次日缺口 +{BH['gap']['avg']}% t {BH['gap']['t']} 不显著，<b>信号不延续</b>。</div></section>")

# ===== s05 exit =====
body.append("<section class='card' id='s05'><h2>0.5 · 拿了什么时候出（出场规则）</h2>")
body.append(f"<table><thead><tr><th>卖法（日线 主力占比≥7% 收盘买，n={XIT['next_open']['n']}）</th><th>n</th><th>均值</th><th>中位</th><th>t</th><th>胜率</th></tr></thead><tbody>")
def xr(nm, x, extra=""):
    return f"<tr><td>{nm}{extra}</td><td>{x['n']}</td><td>{x['avg']}%</td><td>{x['med']}%</td><td>{x['t']}</td><td>{x['win']}%</td></tr>"
body.append(xr("次日开盘卖", XIT["next_open"]))
body.append(xr("次日收盘卖", XIT["next_close"]))
body.append(xr("次日高开&gt;5% 开盘卖", XIT["hi5_open"], "（样本极少）"))
body.append(xr("次日高开&gt;5% 收盘卖", XIT["hi5_close"]))
body.append(xr("次日高开≤5% 开盘卖", XIT["lo5_open"]))
body.append(xr("次日高开≤5% 收盘卖", XIT["lo5_close"]))
body.append(xr("跌破 MA5 收盘卖", XIT["ma5_break"]))
body.append(xr("持到次日收盘不再新高 2% 卖", XIT["hold_until_break"]))
for n in (1, 2, 3, 5, 10, 20):
    body.append(xr(f"固定持 {n} 日", XIT["hold%d" % n]))
body.append("</tbody></table>")
body.append(f"<div class='take'><b>默认卖法：结论是没有可用的卖法。</b>次日开盘卖 +{XIT['next_open']['avg']}%（t {XIT['next_open']['t']} 胜 {XIT['next_open']['win']}%）、收盘卖 +{XIT['next_close']['avg']}%（t {XIT['next_close']['t']}），全部 t&lt;2；持 20 日 +{XIT['hold20']['avg']}%（t {XIT['hold20']['t']}）也不显著。高开&gt;5% 的只有 {XIT['hi5_open']['n']} 次，样本不足不认。→ <b>这只票没有「拿了什么时候出」的优势出场，信号日当天的涨幅当天收掉就是全部。</b></div></section>")

# ===== toc =====
TOC = [("s0", "0 今日"), ("s05", "出场"), ("s1", "1 K线"), ("s2", "2 归一化"), ("s3", "3 相关性"), ("s4", "4 主力占比"), ("s5", "5 五档"),
       ("s6", "6 信号次日"), ("s7", "7 做T"), ("s8", "8 回测"), ("s9", "9 反向"), ("s10", "10 大阳"), ("s11", "11 领先滞后"),
       ("s12", "12 结论"), ("s13", "13 排雷"), ("s14", "14 变量库"), ("s15", "15 分布"), ("s16", "16 新闻"), ("s17", "17 公告"),
       ("s18", "18 分层温度"), ("s19", "19 席位"), ("s20", "20 盘口"), ("s21", "21 验证")]
body.append("<div class='toc'>" + "".join(f"<a href='#{i}'>{n}</a>" for i, n in TOC) + "</div>")

kpis = [("收盘", f"{K['close']}"), ("涨跌", f"+{K['pct']}%"), ("换手", f"{K['turn_last']}%"), ("成交额", f"{K['amt_last']} 亿"),
        ("20日", f"{K['ret20']}%"), ("60日", f"+{K['ret60']}%"), ("250日", f"{K['ret250']}%"),
        ("距52周高", f"{K['dd_hi']}%"), ("52周高/低", f"{K['hi52']} / {K['lo52']}"),
        ("MA5/20/60", f"{K['ma5']} / {K['ma20']} / {K['ma60']}"), ("MA120/250", f"{K['ma120']} / {K['ma250']}"),
        ("年化波动20/60", f"{K['vol20']}% / {K['vol60']}%"), ("60日最大回撤", f"{K['mdd60']}%"), ("中位振幅", f"{K['amp_med']}%")]
body.append("<div class='kpis'>" + "".join(f"<div class='kpi'><span>{a}</span><b>{b}</b></div>" for a, b in kpis) + "</div>")

# ===== s1 K =====
body.append("<section class='card' id='s1'><h2>1 · 日K + 均线</h2><div class='chart' id='chK'></div>")
body.append(f"<div class='take'>2023-08 起 800 根：从 100 元级别一路下行到 35.7，2024-09 反弹到 2025 高点后再次回落。现在收 {K['close']} 夹在均线中间（MA5 {K['ma5']} / MA20 {K['ma20']} / MA60 {K['ma60']} / MA120 {K['ma120']} / MA250 {K['ma250']}），20 日 {K['ret20']}%、60 日 +{K['ret60']}%、250 日 {K['ret250']}%，距 52 周高（{K['hi52']}）回撤 {-K['dd_hi']}%——<b>低位横盘，没有趋势</b>。波动率 20日 {K['vol20']}% / 60日 {K['vol60']}%，中位振幅 {K['amp_med']}%（典型的低波动消费白马，不是情绪票）。</div></section>")

# ===== s2 norm =====
body.append("<section class='card' id='s2'><h2>2 · 同类归一化（250 日）</h2><div class='chart2' id='chNorm'></div>")
_rs={p['name']:p['rs250'] for p in D['peer']}
body.append(f"<div class='take'>250 日它跑赢部分同类（贵州茅台 {_rs.get('贵州茅台')}%、千禾 {_rs.get('千禾味业')}%），但跑输洋河 {_rs.get('洋河股份')}%——<b>食饮内部也是分化</b>；整体弹性小于消费 ETF（beta 0.5）。</div></section>")

# ===== s3 corr =====
body.append("<section class='card' id='s3'><h2>3 · 相关性三图</h2>")
body.append("<h3>3.1 同日 / 次日 corr（热力图，28 同类 + QQQ）</h3><div class='chart2' id='chHeat'></div>")
body.append("<h3>3.2 60 日滚动相关</h3><div class='chart2' id='chRoll'></div>")
body.append("<h3>3.3 滞后互相关（lag −5~+5）</h3><div class='chart2' id='chLag'></div>")
body.append("<h3>3.4 同类明细（按 corr250 排）</h3><table><thead><tr><th>名称</th><th>corr250</th><th>corr60</th><th>beta</th><th>250日相对强弱</th></tr></thead><tbody>")
for p in D["peer"]:
    body.append(f"<tr><td>{p['name']} {p['code']}</td><td>{p['corr250']}</td><td>{p['corr60']}</td><td>{p['beta']}</td><td>{p['rs250']}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>28 只调味品/食饮同类：最高 corr 食品饮料ETF {D['heat'][0]['same']}、消费ETF {D['heat'][1]['same']}、贵州茅台 {D['heat'][4]['same']}、千禾 {D['heat'][5]['same']}；<b>QQQ {D['heat'][-1]['same']}，跟美股无关</b>。次日 corr 全是 0~−0.03（{D['heat'][0]['next']}、{D['heat'][1]['next']}）——<b>同类今天涨不能预判它明天</b>。滚动 60 日：食品饮料ETF {D['roll']['sh515170']['v'][-1]}、涪陵 {D['roll']['sz002507']['v'][-1]}、中炬 {D['roll']['sh600872']['v'][-1]}、QQQ {D['roll']['QQQ']['v'][-1]}（已翻负）。</div></section>")

# ===== s4 flow =====
body.append("<section class='card' id='s4'><h2>4 · 主力资金占比（新浪 MoneyFlow）</h2><div class='chart' id='chFlow'></div>")
body.append(f"<div class='take'>12-18 占比 {round(D['fl'][-1]['ratio']*100,1)}%（净额 +{D['fl'][-1]['net']} 亿）、12-17 {round(D['fl'][-2]['ratio']*100,1)}%（{D['fl'][-2]['net']} 亿）、12-16 {round(D['fl'][-3]['ratio']*100,1)}%。全样本 corr(占比, 开盘→收) = <b>{D['corr_ratio']}</b>（t {D['vars'][0]['t']}，n {D['vars'][0]['n']}）——占比高当天就强，<b>但这是同一天的同步关系，收盘才看得到</b>。</div></section>")

# ===== s5 quint =====
body.append("<section class='card' id='s5'><h2>5 · 高开日主力占比五分位</h2><div class='chart2' id='chFfq'></div><div class='chart2' id='chFfsc'></div>")
body.append("<table><thead><tr><th>档</th><th>占比区间</th><th>n</th><th>开盘→收</th><th>收阳率</th></tr></thead><tbody>")
for q in D["quint"]:
    body.append(f"<tr><td>Q{q['q']}</td><td>{q['lo']}% ~ {q['hi']}%</td><td>{q['n']}</td><td>{q['intra']}%</td><td>{q['win']}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>高开日（gap&gt;0.3%）按主力占比分五档：Q1（{D['quint'][0]['lo']}~{D['quint'][0]['hi']}%）开→收 {D['quint'][0]['intra']}% 收阳 {D['quint'][0]['win']}% → Q5（{D['quint'][4]['lo']}~{D['quint'][4]['hi']}%）+{D['quint'][4]['intra']}% 收阳 {D['quint'][4]['win']}%，<b>严格单调</b>（高开日占比正负 corr {D['corr_ratio_ho']}）。但 n 只有 {sum(q['n'] for q in D['quint'])} 天，且是同日数据。</div></section>")

# ===== s6 sig =====
body.append("<section class='card' id='s6'><h2>6 · 信号次日反应：主力占比≥7% vs ≤−7%</h2><div class='chart2' id='chSig'></div>")
body.append("<table><thead><tr><th>信号</th><th>n</th><th>次日缺口</th><th>开→收</th><th>全日</th><th>开→次日开</th><th>开→持5日</th></tr></thead><tbody>")
for nm, Bx in (("占比≥7%", BH), ("占比≤−7%", BL)):
    body.append(f"<tr><td>{nm}</td><td>{Bx['n']}</td><td>{Bx['gap']['avg']}%（胜{Bx['gap']['win']}% t{Bx['gap']['t']}）</td><td>{Bx['intra']['avg']}%（t{Bx['intra']['t']}）</td><td>{Bx['full']['avg']}%</td><td>{Bx['next_open']['avg']}%（t{Bx['next_open']['t']}）</td><td>{Bx['hold5']['avg']}%（t{Bx['hold5']['t']}）</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'><b>信号只在当天有效：</b>≥7% 的 {D['rt']['sig']} 次，当日开→收 +{D['rt']['oc']['avg']}%（胜 {D['rt']['oc']['win']}% t {D['rt']['oc']['t']}）；次日缺口 +{BH['gap']['avg']}%（t {BH['gap']['t']} 边缘不认）、开→次日开 +{BH['next_open']['avg']}%（t {BH['next_open']['t']}）、持 5 日 +{BH['hold5']['avg']}%（t {BH['hold5']['t']}）——<b>隔夜抛硬币</b>。反向 ≤−7% 的 {BL['n']} 次，次日缺口 {BL['gap']['avg']}%（t {BL['gap']['t']}，略偏弱但胜率只有 {BL['gap']['win']}% 低开），同样不能当入场信号。</div></section>")

# ===== s7 T =====
body.append("<section class='card' id='s7'><h2>7 · 做 T：振幅 + −1.5% 挂单</h2><div class='chart2' id='chT'></div>")
body.append(f"<table><thead><tr><th>口径（近 120 日）</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>−1.5% 挂单触发天数</td><td>{TS['touch']} / {TS['days']}（{TS['touch_rate']}%）</td></tr>"
            f"<tr><td>触发后平均收益（到收盘）</td><td>{TS['avg']}%（胜 {TS['win']}%）</td></tr>"
            f"<tr><td>全样本开盘→收</td><td>{IS['avg']}%（胜 {IS['win']}%）</td></tr>"
            f"<tr><td>近 60 日高开 / 低开 0.3% 以上</td><td>{D['gap_up']} 天 / {D['gap_dn']} 天</td></tr></tbody></table>")
body.append(f"<div class='take'>−1.5% 挂单触发率 {TS['touch_rate']}%，触发后平均 {TS['avg']}%（胜 {TS['win']}%）——<b>零期望，做 T 不值得</b>。中位振幅 {K['amp_med']}%，波动低；日内价差不够覆盖手续费和滑点。dead。</div></section>")

# ===== s8 bt =====
body.append("<section class='card' id='s8'><h2>8 · 回测：MA 择时 vs 持有（250 日）</h2><div class='chart2' id='chBt'></div>")
body.append(f"<table><thead><tr><th>策略</th><th>净值</th><th>持有</th><th>交易笔数</th><th>判决</th></tr></thead><tbody>"
            f"<tr><td>MA20 择时</td><td>{M20['nav']}x</td><td>{M20['bh']}x</td><td>{M20['trades']}</td><td><span class='tag dead'>dead</span></td></tr>"
            f"<tr><td>MA60 择时</td><td>{M60['nav']}x</td><td>{M60['bh']}x</td><td>{M60['trades']}</td><td><span class='tag dead'>dead</span></td></tr></tbody></table>")
body.append(f"<div class='take'>MA20 择时 {M20['nav']}x <b>跑输</b>持有 {M20['bh']}x（{M20['trades']} 笔），MA60 {M60['nav']}x 也跑输——双均线在这只票上<b>无效</b>，dead，不进实盘。横盘市里择时会来回打脸。</div></section>")

# ===== s9 rev =====
body.append("<section class='card' id='s9'><h2>9 · 反向信号：主力占比 ≤ −7%</h2><div class='chart2' id='chRev'></div>")
body.append(f"<div class='take'>{BL['n']} 次，次日缺口 {BL['gap']['avg']}%（t {BL['gap']['t']}），开→收 {BL['intra']['avg']}%（t {BL['intra']['t']}）、持 5 日 {BL['hold5']['avg']}%（t {BL['hold5']['t']}）——次日略低开（t 刚过 2、胜 {BL['gap']['win']}%），<b>量级太小（{BL['gap']['avg']}%）不可交易</b>。</div></section>")

# ===== s10 big =====
body.append("<section class='card' id='s10'><h2>10 · 历史大阳（≥+4%）对照</h2><div class='chart2' id='chBig'></div>")
qq3 = sum(1 for x in BG if (x["qqq_prev"] or 0) >= 3); rt7 = sum(1 for x in BG if (x["ratio"] or 0) >= 7)
body.append("<div class='kpis'>"
            f"<div class='kpi'><span>大阳总次数</span><b>{len(BG)}</b></div>"
            f"<div class='kpi'><span>前夜 QQQ ≥ 3%</span><b>{qq3} 次</b></div>"
            f"<div class='kpi'><span>当日主力占比 ≥ 7%</span><b>{rt7} 次</b></div>"
            + "".join(f"<div class='kpi'><span>{x['d'][5:]} 大阳</span><b>{x['pct']}% · 占比 {x['ratio']}%</b></div>" for x in BG[-3:])
            + "</div>")
body.append(f"<div class='take'>2019 起大阳（≥4%）{len(BG)} 次（涨停只有 3 次：2020-03-31、2021-09-24、2024-09-30）；<b>前夜 QQQ≥3% 只有 {qq3} 次</b>，主力占比≥7% 的 {rt7} 次（占比数据从 2024-07 起，所以早期多为空）。→ 大阳跟美股无关，这只票也没有连板基因。</div></section>")

# ===== s11 lag =====
body.append("<section class='card' id='s11'><h2>11 · 领先滞后互相关</h2><div class='chart2' id='chLag2'></div>")
L = D["lag"]
body.append(f"<div class='take'>食品饮料ETF lag0 {L['食品饮料ETF']['0']}、lag+1 {L['食品饮料ETF']['1']}（只同步，不提前）；中炬高新 lag0 {L['中炬高新']['0']}、涪陵榨菜 lag0 {L['涪陵榨菜']['0']}、沪深300ETF lag0 {L['沪深300ETF']['0']}；<b>QQQ lag0 {L['QQQ']['0']} → 无</b>。</div></section>")

# ===== s12 concl =====
body.append("<section class='card' id='s12'><h2>12 · 结论：评分卡 + 漏斗 + 方案</h2>")
body.append("<h3>12.1 五维评分卡（0~100，人工示意）</h3><table><thead><tr><th>维度</th><th>分</th><th>依据</th></tr></thead><tbody>"
            f"<tr><td>信号强度</td><td>45</td><td>主力占比 corr {D['corr_ratio']} t {D['vars'][0]['t']}（当天强，n {D['vars'][0]['n']}）；但只对当天</td></tr>"
            f"<tr><td>信号持久性</td><td>20</td><td>次日缺口 +{BH['gap']['avg']}% t {BH['gap']['t']}、开→收 {BH['intra']['avg']}% t {BH['intra']['t']}；持 5 日 t {BH['hold5']['t']}</td></tr>"
            f"<tr><td>趋势位置</td><td>30</td><td>收 {K['close']}，均线纠缠（MA5 {K['ma5']}、MA20 {K['ma20']}、MA250 {K['ma250']}）；250 日 {K['ret250']}%，距高 {K['dd_hi']}%</td></tr>"
            f"<tr><td>筹码/基本面</td><td>60</td><td>海天集团 {D['holders'][0]['pct']}% 控股、质押 {E['pledge_last'][0]['ratio']}%、PE {E['pe']}、Q3 ROE {D['fin']['2026-09-30']['roe']}%；基金 09-30 只 77 家 1.36%</td></tr>"
            f"<tr><td>同类联动</td><td>50</td><td>食品饮料ETF corr {D['heat'][0]['same']}、消费ETF {D['heat'][1]['same']}；次日 corr 全 0</td></tr></tbody></table>")
body.append("<h3>12.2 六步决策漏斗</h3><table><thead><tr><th>步</th><th>检查</th><th>结果</th></tr></thead><tbody>"
            f"<tr><td>1</td><td>有没有信号</td><td>有：12-18 主力占比 {round(D['fl'][-1]['ratio']*100,1)}%（+{D['fl'][-1]['net']} 亿）、收 {T['c']} +{T['pct']}%</td></tr>"
            f"<tr><td>2</td><td>信号可靠吗</td><td>占比 corr {D['corr_ratio']} t {D['vars'][0]['t']}，可靠（当天）</td></tr>"
            f"<tr><td>3</td><td>能不呢吃隔夜</td><td>不能：次日缺口 t {BH['gap']['t']}、开→收 t {BH['intra']['t']}、持5日 t {BH['hold5']['t']}</td></tr>"
            f"<tr><td>4</td><td>趋势位置</td><td>横盘：收 {K['close']} 在 MA5 {K['ma5']} 下方、MA250 {K['ma250']} 下方</td></tr>"
            f"<tr><td>5</td><td>排雷</td><td>干净：海天集团 {D['holders'][0]['pct']}% 控股、质押 {E['pledge_last'][0]['ratio']}%、龙虎榜 {E['lhb']['times']} 次、PE {E['pe']}</td></tr>"
            f"<tr><td>6</td><td>结论</td><td>不做；没有可交易优势（做 T 也死）</td></tr></tbody></table>")
body.append("<h3>12.3 方案表（按可行性排）</h3><table><thead><tr><th>方案</th><th>做法</th><th>风险</th></tr></thead><tbody>"
            f"<tr><td>① 不做（推荐）</td><td>占比信号只在当天，隔夜无溢价；做 T −1.5% 挂单零期望；MA 择时跑输</td><td>错过横盘里的偶尔大阳</td></tr>"
            f"<tr><td>② 只在信号日收盘前观察（不隔夜）</td><td>盘中若见占比明显为正（估）：{D['rt']['sig']} 次当日 +{D['rt']['oc']['avg']}%，但这是收盘后数据，事前拿不到</td><td>无法执行，仅作观察</td></tr>"
            f"<tr><td>③ 长期吃分红/拿票（非量化）</td><td>海天集团 {D['holders'][0]['pct']}%、ROE {D['fin']['2026-09-30']['roe']}%、PE {E['pe']}；这是基本面投资不是本页结论</td><td>不是量化信号</td></tr></tbody></table>")
body.append(f"<div class='take'><b>结论：没有可交易优势。</b>唯一过硬的是当日主力占比（corr {D['corr_ratio']} t {D['vars'][0]['t']}），但那是收盘后才知道的数；隔夜 t {BH['gap']['t']}、做 T t 无、MA 择时跑输。这只票只适合当体检和观察，<b>不做</b>。</div></section>")

# ===== s13 排雷 =====
body.append("<section class='card' id='s13'><h2>13 · 排雷：公司层 / 筹码层 / 情绪层</h2>")
HN = E["holder_num"]
body.append(f"<h3>13.1 股东户数</h3><table><thead><tr><th>项</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>最新可得（{HN['date']}，接口只到 2025Q1，<b>旧数据</b>）</td><td>{HN['num']}（上期 {HN['pre']}，{HN['chg']}%）</td></tr>"
            f"<tr><td>人均持股</td><td>{HN['avg']} 股</td></tr></tbody></table>")
body.append("<h3>13.2 十大流通股东（按持股排）</h3><table><thead><tr><th>股东</th><th>占流通%</th><th>变化</th></tr></thead><tbody>")
for h in sorted(D["holders"], key=lambda x: -x["pct"]):
    body.append(f"<tr><td>{esc(h['name'][:40])}</td><td>{h['pct']}%</td><td>{h['chg']}</td></tr>")
body.append("</tbody></table>")
body.append("<h3>13.3 机构持仓</h3><table><thead><tr><th>报告期</th><th>类型</th><th>家数</th><th>万股</th><th>占流通%</th><th>变化</th></tr></thead><tbody>")
for o in E["org"][:8]:
    body.append(f"<tr><td>{o['date']}</td><td>{o['type']}</td><td>{o['n']}</td><td>{o['shares']}</td><td>{o['free_pct']}%</td><td>{o['chg']} {o['chg_num']} 万股</td></tr>")
body.append("</tbody></table>")
rz = E.get("rz")
rzline = "无两融数据" if not rz else f"融资余额 {rz['rzye']} 亿（占流通 {rz['rzyezb']}%）· 当日融资买入 {rz['rzmre']} 亿 · 融券 {rz['rqye']} 亿"
LB = E["lhb"]
body.append(f"<h3>13.4 两融 / 大宗 / 质押 / 龙虎榜</h3><table><tbody>"
            f"<tr><td>两融</td><td>{rzline}（{rz['date'] if rz else ''}）</td></tr>"
            f"<tr><td>大宗交易</td><td>最近 {E['block'][0]['date']} · {E['block'][0]['price']} 元 · 折价 {E['block'][0]['prem']}% · {E['block'][0]['amt']} 万 · {esc(E['block'][0]['buyer'])} → {esc(E['block'][0]['seller'])}</td></tr>"
            f"<tr><td>股权质押</td><td>{E['pledge_last'][0]['date']} 质押比例 {E['pledge_last'][0]['ratio']}%（{E['pledge_last'][0]['bal']} 万股）</td></tr>"
            f"<tr><td>龙虎榜（近180天）</td><td>{LB['times']} 次 · {LB['leader']}</td></tr>"
            f"<tr><td>估值 / 资金（12-18）</td><td>PE 动态 {E['pe']} · 超大单流入 {E['super_in']} 亿 / 流出 {E['super_out']} 亿 · 主力流入 {E['prime_in']} 亿 · 主力成本 {E['prime_cost']}</td></tr></tbody></table>")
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
body.append(f"<div class='take'>排雷干净：海天集团 {D['holders'][0]['pct']}%（不变）绝对控股、庞康 {D['holders'][1]['pct']}%，控制权稳；HKSCC {D['holders'][2]['pct']}%（−707 万股）、香港中央结算 {D['holders'][4]['pct']}%（−1804 万股）——<b>北向/港股资金在减</b>；基金持仓从 06-30 605 家 2.52% 降到 09-30 77 家 1.36%（减持）。质押仅 {E['pledge_last'][0]['ratio']}%，两融 {rz['rzye'] if rz else '无'} 亿占流通 {rz['rzyezb'] if rz else ''}%，大宗 12-11 37.21 元零折价 1434 万（瑞银←机构），PE {E['pe']}，Q3 ROE {D['fin']['2026-09-30']['roe']}%、净利 {round(float(D['fin']['2026-09-30']['net'])/1e8,1)} 亿。龙虎榜近半年 0 次——<b>没有游资碰过</b>。</div></section>")

# ===== s14 vars =====
body.append("<section class='card' id='s14'><h2>14 · 变量库</h2><table><thead><tr><th>变量</th><th>来源</th><th>n</th><th>结果</th><th>t</th><th>判决</th></tr></thead><tbody>")
for v in D["vars"]:
    tv = "—" if v["t"] is None else v["t"]
    cls = "live" if v["verdict"] in ("filter", "keep") else "dead"
    body.append(f"<tr><td>{esc(v['name'])}</td><td>{esc(v['src'])}</td><td>{v['n']}</td><td style='white-space:normal'>{esc(v['res'])}</td><td>{tv}</td><td><span class='tag {cls}'>{v['verdict']}</span></td></tr>")
body.append("</tbody></table></section>")

# ===== s15 dist =====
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
body.append(f"<div class='take'>均值会被尾部拉偏：占比≥7% 次日开→收 均值 {X['up_intra']['st']['avg']}% 中位 {X['up_intra']['st']['med']}%、{X['up_intra']['st']['pos']}% 正；≤−7% 次日缺口 均值 {X['dn_gap']['st']['avg']}% 中位 {X['dn_gap']['st']['med']}%；高开日占比正 均 {X['ho_pos']['st']['avg']}%（正 {X['ho_pos']['st']['pos']}%）vs 负 {X['ho_neg']['st']['avg']}%——<b>分布都挤在 0 附近，没有大偏斜</b>。</div></section>")

# ===== s16 news =====
body.append(f"<section class='card' id='s16'><h2>16 · 新闻关联（东财搜索「海天味业」，{NW['range'][0]} ~ {NW['range'][1]}，{NW['total']} 条）</h2>")
body.append("<div class='chart2' id='chNews'></div>")
body.append("<table><thead><tr><th>当日新闻条数</th><th>天数</th><th>当日涨幅均</th><th>收阳率</th><th>次日涨幅均</th><th>次日缺口均</th><th>次日收阳率</th></tr></thead><tbody>")
for b in NW["buckets"]:
    body.append(f"<tr><td>{b['lbl']}</td><td>{b['n']}</td><td>{b['pct']}%</td><td>{b['win']}%</td><td>{b['nxt']}%</td><td>{b['ngap']}%</td><td>{b['nxt_win']}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>corr(当日新闻条数, 当日涨幅) = {NW['corr_same']}（同日镜像，'新闻多' 的日子就是涨的日子）；corr(条数, 次日涨幅) = {NW['corr_next']}、次日缺口 {NW['corr_ngap']}——<b>零预测力</b>。峰值 {NW['max_day']} 条（{NW['max_day_date']}）。</div>")
body.append("<h3>16.1 新闻峰值日（≥10 条）</h3><table><thead><tr><th>日期</th><th>条数</th><th>当日涨幅</th><th>缺口</th><th>次日涨幅</th><th>次日缺口</th></tr></thead><tbody>")
for x in NW["news_days"]:
    body.append(f"<tr><td>{x['d']}</td><td>{x['n']}</td><td>{x['pct']}%</td><td>{x['gap']}%</td><td>{x['nxt'] if x['nxt'] is not None else '—'}%</td><td>{x['ngap'] if x['ngap'] is not None else '—'}%</td></tr>")
body.append("</tbody></table>")
body.append(f"<h3>16.2 今天（最新）{len(NW['today_news'])} 条新闻标题</h3><table><thead><tr><th>时间</th><th>标题</th></tr></thead><tbody>")
for t in NW["today_news"]:
    body.append(f"<tr><td>{t['time']}</td><td style='white-space:normal'>{esc(t['title'])}</td></tr>")
body.append("</tbody></table></section>")

# ===== s17 ann =====
body.append(f"<section class='card' id='s17'><h2>17 · 公告关联（东财公告，共 {NW['ann_total']} 条 / 2024 起 {AN['n_days']} 个交易日）</h2>")
body.append("<table><thead><tr><th>口径（2024-01-01 起）</th><th>n</th><th>均涨幅</th><th>胜率</th><th>t</th></tr></thead><tbody>")
for nm, x in (("有公告日", AN["t"]), ("无公告日", AN["non"]), ("有公告次日", AN["nxt"])):
    body.append(f"<tr><td>{nm}</td><td>{x['n']}</td><td>{x['avg']}%</td><td>{x['win']}%</td><td>{x['t']}</td></tr>")
body.append("</tbody></table>")
body.append(f"<div class='take'>公告日 {AN['t']['n']} 天均 {AN['t']['avg']}%（t {AN['t']['t']}）、无公告日 {AN['non']['avg']}%（t {AN['non']['t']}）、次日 {AN['nxt']['avg']}%（t {AN['nxt']['t']}）；corr(公告数, 当日涨幅) = {AN['corr_same']}——<b>公告无方向性</b>。最近多是回购进展、业绩说明会、H 股月报表。</div>")
body.append("<h3>17.1 最近公告</h3><table><thead><tr><th>日期</th><th>类型</th><th>标题</th></tr></thead><tbody>")
for a in NW["recent_ann"][:14]:
    body.append(f"<tr><td>{a['date']}</td><td>{esc(a['col'])}</td><td style='white-space:normal'>{esc(a['title'][:70])}</td></tr>")
body.append("</tbody></table></section>")

# ===== s18 layers (market reference) =====
LY = MIC["layers"]; T38 = MIC["temp38"]; T18 = MIC["temp18"]
body.append("<section class='card' id='s18'><h2>18 · 连板高度分层 + 情绪温度（全市场参照；海天自身无连板结构）</h2>")
body.append(f"<div class='take'><b>本票不适用：</b>海天全历史涨停仅 3 次（2020-03-31 / 2021-09-24 / 2024-09-30），从无连板，也从未上榜龙虎榜——所以这节只是全市场参照，说明「连板票的次日统计长什么样」，用来对照海天（波动 1.5%、换手 0.25%）。</div>")
body.append("<h3>18.1 昨日涨停股次日表现，按连板高度分层（2019 起全市场回算，不复权）</h3><table><thead><tr><th>昨日连板</th><th>n</th><th>次日缺口均</th><th>次日涨幅均</th><th>t</th><th>收阳率</th><th>晋级率</th><th>跌停率</th></tr></thead><tbody>")
for Lx in LY:
    body.append(f"<tr><td>{Lx['lbl']}</td><td>{Lx['n']}</td><td>{Lx['gap']['avg']}%</td><td>{Lx['pct']['avg']}%</td><td>{Lx['pct']['t']}</td><td>{Lx['up']}%</td><td>{Lx['adv']}%</td><td>{Lx['dt']}%</td></tr>")
body.append("</tbody></table><div class='chart2' id='chLayer'></div>")
body.append(f"<div class='take'>分层：首板次日 +{LY[0]['pct']['avg']}%（晋级 {LY[0]['adv']}%）、3 板 +{LY[2]['pct']['avg']}%（晋级 {LY[2]['adv']}%、跌停 {LY[2]['dt']}%）、7 板+ +{LY[4]['pct']['avg']}%。对照海天：中位振幅 {K['amp_med']}%、年化波动 {K['vol20']}%，<b>跟这套情绪体系完全不是一个物种</b>。</div>")
body.append("<h3>18.2 3 板后按当日情绪温度分档</h3><table><thead><tr><th>温度</th><th>n</th><th>次日缺口均</th><th>次日涨幅均</th><th>t</th><th>晋级率</th><th>跌停率</th></tr></thead><tbody>")
for b in T38:
    body.append(f"<tr><td>{b['lbl']}</td><td>{b['n']}</td><td>{b['gap']}%</td><td>{b['pct']}%</td><td>{b['t']}</td><td>{b['adv']}%</td><td>{b['dt']}%</td></tr>")
body.append("</tbody></table><div class='chart2' id='chTemp'></div>")
body.append(f"<div class='take'>12-18 全市场：涨停 {T18['zt']} 家、炸板 {T18['zb']} 家（炸板率 {T18['zb_rate']}%）、最高 {T18['mx']} 板 →「分歧」档。海天当日只是 {T['pct']}% 的普通阳线，跟情绪打法无关。</div></section>")

# ===== s19 seats =====
body.append(f"<section class='card' id='s19'><h2>19 · 龙虎榜席位画像</h2>"
            f"<table><tbody><tr><td>近 180 天上榜次数</td><td>{LB['times']}</td></tr><tr><td>机构净额</td><td>{LB['inst_net']} 亿</td></tr>"
            f"<tr><td>游资净额</td><td>{LB['hot_net']} 万</td></tr><tr><td>结论</td><td>{LB['leader']}</td></tr></tbody></table>")
body.append("<div class='take'><b>没有席位可看</b>——近半年 0 次上榜，海天是日均成交 4.9 亿、换手 0.25% 的大盘白马，不是游资战场。机构动向看 13.3（基金/北向持仓）而不是席位。</div></section>")

# ===== s20 m5 =====
body.append("<section class='card' id='s20'><h2>20 · 盘口微观：12-18 5 分钟分时（新浪，48 根）</h2><div class='chart2' id='chM5'></div>")
v30 = sum(x[5] for x in M5[:6]); vtot = sum(x[5] for x in M5)
lo5 = min(x[4] for x in M5); lo_t = [x[0] for x in M5 if x[4] == lo5][0]
body.append("<table><thead><tr><th>项</th><th>值</th></tr></thead><tbody>"
            f"<tr><td>开盘 30 分钟成交占比</td><td>{round(v30/vtot*100)}%（{round(v30)} 万手 / {round(vtot)} 万手）</td></tr>"
            f"<tr><td>日内最低</td><td>{lo5}（{lo_t}）</td></tr>"
            f"<tr><td>收 / 高 / 低</td><td>{T['c']} / {T['h']} / {T['l']}</td></tr>"
            f"<tr><td>走势</td><td>低开 {T['gap']}% 后单边缓升，收盘收在全天最高 {T['h']}</td></tr></tbody></table>")
body.append(f"<div class='take'>分时没有尖峰也没有跳水，全天振幅 {T['amp']}%、换手 {T['turnover']}%——<b>平常的一天</b>，不是异动。</div></section>")


# ===== s21 验证卡（verify.py 产物）=====
try:
    V = json.load(open(B + "/verify.json", encoding="utf-8"))
except Exception:
    V = dict(gen="未跑 verify.py", rows=[], oos=[], n_pass=0, n_total=0, sources=[])
_vrows = "".join(
    f"<tr><td>{esc(r['name'])}</td><td><code style='font-size:10.5px;color:#fbbf24'>{esc(r['path'])}</code></td>"
    f"<td>{esc(r['recompute'])}</td><td>{esc(r['data'])}</td><td>{esc(r['diff'])}</td>"
    f"<td>{'过' if r['ok'] else '缺'}</td><td style='white-space:normal;font-size:11px'>{esc(r['expr'])}</td></tr>"
    for r in V["rows"])
_vs = "".join(f"<tr><td>{esc(o['name'])}</td><td>{esc(o['val'])}</td><td style='white-space:normal'>{esc(o['note'])}</td></tr>" for o in V["oos"])
body.append(f"<section class='card' id='s21'><h2>21 · 可追验证：一步复算 + 二步样本外</h2>"
            f"<div class='algo'><div><span class='k'>源</span><b>独立读取源文件重算，不读 data.json</b>：baostock gz 末行 / 新浪 MoneyFlow 原始 json / 新浪 K</div>"
            f"<div><span class='k'>算</span>重算值 vs data.json 值（容差 0.015）vs 页面文本出现；二步：前后半样本、阈值 5/7/10%、次日方向</div>"
            f"<div><span class='k'>重跑</span><code>python3 verify.py → verify.json</code> &nbsp;·&nbsp; 生成 {V['gen']}</div></div>")
body.append(f"<table><thead><tr><th>指标</th><th>data.json 字段</th><th>重算</th><th>data</th><th>diff</th><th>过</th><th>公式</th></tr></thead><tbody>{_vrows}</tbody></table>")
body.append(f"<div class='take'><b>一步（可追）：{V['n_pass']}/{V['n_total']} 通过</b>，每个数能从源文件复算回 data.json 再落到页面 → 页面数字可核准。没通过的在表里标「缺」。</div>")
body.append("<h3>21.1 二步：样本外 / 阈值敏感</h3><table><thead><tr><th>检验</th><th>值</th><th>说明</th></tr></thead><tbody>" + _vs + "</tbody></table>")
body.append("<div class='take'><b>二步结论：corr 前后半 0.602/0.656 稳（不是单期巧合）；≥7% 信号当日 前半 +1.32%（胜83% n84）/ 后半 +1.42%（胜90% n73）稳；阈值 5%→7%→10% 当日 +1.22/+1.36/+1.63 单调，次日缺口 0.06/0.11/0.04、持 5 日 0.24/0.24/0.42 全不显著——信号只活在当天，隔夜换成抛硬币（次日缺口>0 仅 42%）。</b></div></section>")

body.append("</div><footer>603288 海天味业 · 数据：baostock 全历史 + 新浪 K/MoneyFlow + 东财 datacenter F10 + astock.lhb · 按 stock-quant-page 22 块标准 · mk_603288.py + staticify.py</footer>")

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
const S=[['self','603288','#f472b6'],['sh600872','中炬高新','#fbbf24'],['sz002507','涪陵榨菜','#60a5fa'],['sh603345','安井食品','#22c55e'],['sh515170','食品饮料ETF','#94a3b8']];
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
 yAxis:{type:'category',data:names,axisLabel:{color:'#7d8aa0',fontSize:8},axisLine:AX.axisLine},
 visualMap:{min:-0.1,max:0.5,orient:'horizontal',left:'center',bottom:0,calculable:false,textStyle:{color:'#7d8aa0',fontSize:9},
   inRange:{color:['#1d4ed8','#0e7490','#15803d','#facc15','#f05252']}},
 series:[{type:'heatmap',data:pts,label:{show:true,color:'#fff',fontSize:8,formatter:p=>p.value[2]},emphasis:{itemStyle:{borderColor:'#fff'}}}]});RO(ch)})();

(function(){const R=D.roll,ch=C('chRoll');if(!ch)return;
const S=[['sh600872','中炬高新','#fbbf24'],['sz002507','涪陵榨菜','#60a5fa'],['sh603345','安井食品','#22c55e'],['sh515170','食品饮料ETF','#a78bfa'],['QQQ','QQQ','#94a3b8']];
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,
 legend:{data:S.map(x=>x[1]),top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:12,top:34,bottom:28},
 xAxis:{type:'category',data:R.sh600872.d,axisLabel:{color:'#7d8aa0',fontSize:9,interval:Math.floor(R.sh600872.d.length/6)},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:{min:-0.4,max:1,axisLabel:{color:'#7d8aa0',fontSize:10},...SPL},
 series:S.map(x=>({name:x[1],type:'line',data:R[x[0]].v,symbol:'none',lineStyle:{width:1.4,color:x[2]},itemStyle:{color:x[2]}}))});RO(ch)})();

function lagChart(id){const L=D.lag,ch=C(id);if(!ch)return;
const S=[['QQQ','QQQ','#94a3b8'],['中炬高新','中炬高新','#fbbf24'],['涪陵榨菜','涪陵榨菜','#60a5fa'],['食品饮料ETF','食品饮料ETF','#22c55e'],['沪深300ETF','沪深300ETF','#a78bfa']];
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
 legend:{data:['603288 涨幅%','前夜 QQQ%','主力占比%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},grid:{left:44,right:44,top:34,bottom:40},
 xAxis:{type:'category',data:B.map(x=>x.d.slice(2)),axisLabel:{color:'#7d8aa0',fontSize:8,interval:3},axisLine:AX.axisLine,axisTick:AX.axisTick},
 yAxis:[{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},...SPL},{axisLabel:{color:'#7d8aa0',fontSize:10,formatter:'{value}%'},splitLine:{show:false}}],
 series:[{name:'603288 涨幅%',type:'bar',data:B.map(x=>x.pct),itemStyle:{color:'#f97316'}},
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

(function(){const L=D.layers,T=D.temp38,ch=C('chLayer');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,legend:{data:['次日涨幅均%','晋级率%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},
 grid:{left:40,right:40,top:30,bottom:28},xAxis:{type:'category',data:L.map(x=>x.lbl),...AX},yAxis:[{type:'value',axisLabel:{color:'#7d8aa0',fontSize:9},...SPL},{type:'value',axisLabel:{color:'#7d8aa0',fontSize:9},splitLine:{show:false}}],
 series:[{name:'次日涨幅均%',type:'bar',data:L.map(x=>x.pct.avg),itemStyle:{color:'#f05252'}},{name:'晋级率%',type:'line',yAxisIndex:1,data:L.map(x=>x.adv),itemStyle:{color:'#fbbf24'},lineStyle:{color:'#fbbf24'}}]});RO(ch)})();
(function(){const T=D.temp38,ch=C('chTemp');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,legend:{data:['次日涨幅均%','跌停率%'],top:0,textStyle:{color:'#7d8aa0',fontSize:10}},
 grid:{left:40,right:40,top:30,bottom:28},xAxis:{type:'category',data:T.map(x=>x.lbl),...AX},yAxis:[{type:'value',axisLabel:{color:'#7d8aa0',fontSize:9},...SPL},{type:'value',axisLabel:{color:'#7d8aa0',fontSize:9},splitLine:{show:false}}],
 series:[{name:'次日涨幅均%',type:'bar',data:T.map(x=>x.pct),itemStyle:{color:'#f05252'}},{name:'跌停率%',type:'line',yAxisIndex:1,data:T.map(x=>x.dt),itemStyle:{color:'#22c55e'},lineStyle:{color:'#22c55e'}}]});RO(ch)})();

(function(){const M=D.m5,ch=C('chM5');if(!ch)return;
ch.setOption({animation:false,backgroundColor:'transparent',tooltip:TIP,grid:{left:44,right:12,top:16,bottom:28},
 xAxis:{type:'category',data:M.map(x=>x[0]),...AX},yAxis:{type:'value',scale:true,axisLabel:{color:'#7d8aa0',fontSize:9},...SPL},
 series:[{name:'5m 收盘',type:'line',data:M.map(x=>x[2]),symbol:'none',lineStyle:{color:'#f05252',width:1.6}},{name:'5m 最低',type:'line',data:M.map(x=>x[4]),symbol:'none',lineStyle:{color:'#22c55e',width:1}}]});RO(ch)})();
"""

D2 = dict(D); D2["news"] = NW; D2["m5"] = M5; D2["layers"] = LY; D2["temp38"] = T38
body = inject_algo(body)
doc = ("<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
       "<title>603288 海天味业 · 单股量化研究</title>"
       f"<style>{CSS}</style></head><body>"
       + "\n".join(body) + f"<script>{ECH}</script><script>{JS.replace('__DATA__', json.dumps(D2, ensure_ascii=False, separators=(',', ':')))}</script></body></html>")
open(B + "/603288-v1.html", "w", encoding="utf-8").write(doc)
print("wrote", len(doc))
