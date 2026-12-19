# -*- coding: utf-8 -*-
"""给 603288 页注入 算法卡 / 字段绑定 / §21 验证卡"""
B = "/root/tmp/603288"
s = open(B + "/mk_603288.py", encoding="utf-8").read()
v = open(B + "/verify.py", encoding="utf-8").read()
v = v.replace('    ("距52周高%", "kpi.dd_hi", recomp["dd_hi"], [D["kpi"]["dd_hi"], D["kpi"]["hi52"]], "%s", "c / max(h,250) − 1"),',
              '    ("距52周高%", "kpi.dd_hi", recomp["dd_hi"], [D["kpi"]["dd_hi"]], "%s", "c / max(h,250) − 1"),')
v = v.replace('else B + "/603288-st.html"', 'else B + "/603288-v1.html"')
open(B + "/verify.py", "w", encoding="utf-8").write(v)

if "ALGOS = [" in s:
    print("already patched")
    raise SystemExit

# 1) CSS 加 .algo
s = s.replace("footer{color:#5b6779;font-size:12px;padding:10px 20px 30px;text-align:center}",
              "footer{color:#5b6779;font-size:12px;padding:10px 20px 30px;text-align:center}\n"
              ".algo{background:#0f141c;border:1px dashed #2b3a4d;border-radius:8px;padding:7px 10px;margin:2px 0 10px;font-size:11px;color:#8b98ad;line-height:1.75;overflow-x:auto}\n"
              ".algo b{color:#93c5fd;font-weight:600}\n"
              ".algo code{color:#fbbf24;font-family:ui-monospace,Menlo,Consolas,monospace;font-size:10.5px;word-break:break-all}\n"
              ".algo .k{display:inline-block;color:#64748b;margin-right:4px}\n"
              ".vf{font-size:11.5px;color:#c7d2e0}")

# 2) 修 52 周高文案
s = s.replace("距 52 周高 {K['hi52']} 还有 {K['dd_hi']}——<b>低位横盘，没有趋势</b>",
              "距 52 周高（{K['hi52']}）回撤 {-K['dd_hi']}%——<b>低位横盘，没有趋势</b>")

# 3) 注入函数 + 算法卡 + §21
INJ = r'''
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

'''
marker = 'CSS = """'
s = s.replace(marker, INJ + "\n" + marker, 1)

# 4) 在 doc 组装前应用
old_doc = 'doc = ("<!DOCTYPE html>'
s = s.replace(old_doc, "body = inject_algo(body)\n" + old_doc, 1)

# 5) 追加 §21 验证卡（在 footer 之前）。先插到 body.append("</div><footer... 之前
V21 = r'''
# ===== s21 验证卡（verify.py 产物）=====
try:
    V = json.load(open(B + "/verify.json", encoding="utf-8"))
except Exception:
    V = dict(gen="未跑 verify.py", rows=[], oos=[], n_pass=0, n_total=0, sources=[])
_vrows = "".join(
    f"<tr><td>{esc(r['name'])}</td><td><code style='font-size:10.5px;color:#fbbf24'>{esc(r['path'])}</code></td>"
    f"<td>{esc(r['recompute'])}</td><td>{esc(r['data'])}</td><td>{esc(r['diff'])}</td>"
    f"<td>{'✅' if r['ok'] else '❌'}</td><td style='white-space:normal;font-size:11px'>{esc(r['expr'])}</td></tr>"
    for r in V["rows"])
_vs = "".join(f"<tr><td>{esc(o['name'])}</td><td>{esc(o['val'])}</td><td style='white-space:normal'>{esc(o['note'])}</td></tr>" for o in V["oos"])
body.append(f"<section class='card' id='s21'><h2>21 · 可追验证：一步复算 + 二步样本外</h2>"
            f"<div class='algo'><div><span class='k'>源</span><b>独立读取源文件重算，不读 data.json</b>：baostock gz 末行 / 新浪 MoneyFlow 原始 json / 新浪 K</div>"
            f"<div><span class='k'>算</span>重算值 vs data.json 值（容差 0.015）vs 页面文本出现；二步：前后半样本、阈值 5/7/10%、次日方向</div>"
            f"<div><span class='k'>重跑</span><code>python3 verify.py → verify.json</code> &nbsp;·&nbsp; 生成 {V['gen']}</div></div>")
body.append(f"<table><thead><tr><th>指标</th><th>data.json 字段</th><th>重算</th><th>data</th><th>diff</th><th>过</th><th>公式</th></tr></thead><tbody>{_vrows}</tbody></table>")
body.append(f"<div class='take'><b>一步（可追）：{V['n_pass']}/{V['n_total']} 通过</b>，每个数能从源文件复算回 data.json 再落到页面 → 页面数字可核准。没通过的在表里标 ❌。</div>")
body.append("<h3>21.1 二步：样本外 / 阈值敏感</h3><table><thead><tr><th>检验</th><th>值</th><th>说明</th></tr></thead><tbody>" + _vs + "</tbody></table>")
body.append("<div class='take'><b>二步结论：corr 前后半 0.602/0.656 稳（不是单期巧合）；≥7% 信号当日 前半 +1.32%（胜83% n84）/ 后半 +1.42%（胜90% n73）稳；阈值 5%→7%→10% 当日 +1.22/+1.36/+1.63 单调，次日缺口 0.06/0.11/0.04、持 5 日 0.24/0.24/0.42 全不显著——信号只活在当天，隔夜换成抛硬币（次日缺口>0 仅 42%）。</b></div></section>")

'''
s = s.replace('body.append("</div><footer>', V21 + 'body.append("</div><footer>', 1)

# 6) TOC 加 s21
s = s.replace('("s20", "20 盘口")]', '("s20", "20 盘口"), ("s21", "21 验证")]')

# 7) sums 加一行
s = s.replace('    ("s15", "分布", "n", "看中位不看均值"',
              '    ("s21", "验证", "y", "一步 20/20 · 二步稳", "重算 vs data vs 页面；前后半 corr 0.602/0.656、≥7% 当日 +1.32/+1.42%"),\n    ("s15", "分布", "n", "看中位不看均值"')

open(B + "/mk_603288.py", "w", encoding="utf-8").write(s)
print("patched", len(s))
