---
name: stock-quant-page
description: 单股/单票量化标准（601100 / 300308 / QQQ 那套）——16 块必填（相关性三图/信号回测/反向/大日对照/滞后/五维评分+6步漏斗/主力占比分档/六层排雷/变量库）、图≥10 节≥13、离线单文件 HTML 交付到 Download。当用户说「单股量化」「个股研究页」「按601100标准写」「量化一下这只票」「每日复盘」「做T清单」「K线页」时用它。
---

# stock-quant-page — 单票量化研究页（2026-12-18 定版，601100 + QQQ 双标准）

一句话：**一票一页，纯静态 HTML 进 Download，所有结论带数字 + 样本 + 出处**；图全部 echarts 先画再 staticify 成 base64 PNG，手机查看器不跑 script。

本页是流程。数据源、工具、坑在 [REFERENCE.md](REFERENCE.md)，页面骨架在 [TEMPLATE.md](TEMPLATE.md)，可跑脚本在 `scripts/`。**页面必须对表第 9 步 19 块，QQQ 2.7MB 页是基线。**

## 步骤

### 1. 建工作目录

```sh
mkdir -p /root/tmp/<代码或主题> && cd /root/tmp/<代码或主题>
```

**完成判据**：`pwd` 在 /root/tmp 下；数据 json 和脚本同目录，交付物在 `/sdcard/Download/`。

### 2. 拉数据（源和工具按 [REFERENCE.md](REFERENCE.md) 的「数据源速查」选）

- 日 K（指数/ETF/美股）：腾讯 `web.ifzq.gtimg.cn/appstock/app/fqkline/get?param=<code>,day,,,1600,qfq`，落 `tencent.json`
- 个股日线（含 preclose、pctchg）：`/root/quant/data/all_daily_bs/<code>.{sh,sz}.csv.gz`（baostock，列见 REFERENCE）
- 主力资金：新浪 `MoneyFlow.ssl_qsfx_zjlrqs` → 每行 `ratioamount`（净额/成交额）是权重，`netamount` 正负号没用
- 基金持仓 / 十大股东：东财 datacenter `RPT_MAINDATA_MAIN_POSITIONDETAILS`、`RPT_F10_EH_FREEHOLDERS`
- 实时行情：`mcp astock`（`quote`/`rank`/`lhb`/`trap`）或 `qt.gtimg.cn`

**完成判据**：每个 json 落到本地且 `python3 -c "import json;print(len(json.load(open('x.json'))))"` 有数，日期能读到最新交易日。

### 3. 算（顺序固定，脚本名对齐）

1. `analyze*.py` — 相关性（同日/次日/lag 互相关）、信号次数、胜率、均值、t 值
2. `backtest.py` — 策略逐笔回测：开→收 / 开→持N日 / 开→次日开，带 t 值、累计、年化
3. 主力资金加权：按 `ratioamount` 分五档（Q1~Q5）看开盘后走势，别用 net 正负号
4. 归一化净值 / 滚动 60 日相关 / 领先滞后（lag −5~+5）
5. `enrich*.py` 把结果并进单一 json（如 `*-impact.json`）

**完成判据**：结果 json 里有 n、均值、胜率、t、样本区间；每张图/每张表都能指到一个 json 字段，没有手输的「我觉得」。

单股还要补六层（公司/筹码/同类/日T/摩擦/情绪）和变量库，见 [STOCK-LAYERS.md](STOCK-LAYERS.md)。顺序：先排雷 → 过滤 → 分时 → 扣成本 → 情绪只做最后一道。

### 4. 写页面生成器 `mk_<主题>.py`（按 [TEMPLATE.md](TEMPLATE.md) 骨架）

- 配色固定：背景 `#0e1116`、卡 `#151b24`、字 `#dbe3ee`、涨 `#f05252`、跌 `#22c55e`
- 结构：header → 阶段结论卡（信号/开盘/方向/动作 + 灯）→ TOC → KPI → 每节 `card`：一句话 take + 表 + 图
- 图：`<div class="chart" id="chX">`，echarts 读 `/root/amcp/sim/echarts.min.js` 内联
- 表格外包 `.card{overflow-x:auto}`，不写死宽度

**完成判据**：`python3 mk_<主题>.py` 输出 `wrote ...html`；HTML 里 `<script>` 是内联 echarts + 自己的 JS 两段。

### 5. 静态化 + 交付

```sh
python3 scripts/staticify.py /root/tmp/<dir>/<主题>.html /root/tmp/<dir>/<主题>-st.html
cp /root/tmp/<dir>/<主题>-st.html /sdcard/Download/<名字>.html
```

**完成判据**：staticify 打印 `got N imgs` 且 N = 图数；产物里 `s.count("<script")==0`、`s.count('class="chartimg"')==N`；文件大小 > 0。

### 5.5 翻书页（2026-12-19 加，必做）

staticify 出来的 st.html 是上下长滚。交付前再跑一步：`python3 tools/pagerify.py <st.html> <book.html>`（脚本在 github tzk321/ai-static-quant tools/pagerify.py，本 skill scripts/ 也放一份）。

- 每块 section 变一屏（`.page`，只显示 `.on`），顶部 sticky 栏「标题 + 目录按钮」，底部固定「‹ 上一页 / 2 / 25 · 节名 / 下一页 ›」。
- 索引卡（`.sums`）每行、TOC 的 `#sX` 锚全部拦截成翻页跳转；支持左右滑、键盘 ←→、URL hash `#pg_sX` 可回退（history.replaceState，手机返回键能退）。
- header 挂在第 1 页（verdict），KPI 行（`.kpis`）挂第 1 个图表页 s1 顶部，footer 挂最后。
- 验收：`.page` 数 = 节数、只 1 个 `.on`；点 next/prev 后 `#pginfo` 文字要对；点 `.srow` 跳到对应节；420 宽 `scrollWidth==innerWidth`。
- **别把长观察跑死在 App 里**：pagerify 跳过 `</section>` 嵌套坑——`<section>` 必须扁平（section 里不能嵌 section）。

### 6. 验收（可用 `scripts/shot.py` 改路径跑）

- 420 宽下 `scrollWidth == innerWidth`（无横溢）
- 每张 `<img>` 的 `naturalWidth > 0`，表格在 card 内可滚
- 数字回查：页面里每个数能在 json 里找到

**完成判据**：上面三条都有输出；有失败就改 `mk_*.py` 重跑 4~6。

### 7. 落账

- 追加一行到 `/root/quant/PROGRESS.md` 日志：`- 日期 时间 主题 vN（文件、大小、图数、关键数字）`
- 若有量化台版本，同步 `gen_desk.py` + `python3 gen_desk.py`

**完成判据**：`tail -1 /root/quant/PROGRESS.md` 能看到这行。

### 8. 单股专属（公司/筹码/同类/日T/摩擦/情绪）

按 [STOCK-LAYERS.md](STOCK-LAYERS.md) 补六层 + 变量库（name/src/cov/oos/t/verdict）+ 每日复盘 6 栏。**完成判据**：结果 json 有 `vars[]`、每层有数据或写明「没数据」；不装清单里的项不在页里出现。


### 9. 对表（2MB QQQ 标准页，2026-12-18 定；单股页图少一半不算完；含 15 分布图）

不管个股还是传导页，节数 ≥ 13、图 ≥ 10，缺一就补。逐条对（19 块）：

| # | 块 | 必须有 | QQQ 页对应 |
|---|---|---|---|
| 1 | 阶段结论卡 | 顶置：信号 / 开盘 / 方向 / 动作 4 格 + 灯 | `verdict` |
| 2 | TOC 锚点 | 每节一个锚，≥13 个 | `.toc` |
| 3 | KPI 卡 | 收盘、20/60/250 日、波动、回撤、振幅、成交额 | `.kpis` |
| 4 | 主图 | K线 + MA5/10/20/60/120/250 + 量，带 dataZoom | chMain / chK |
| 5 | 归一化图 | 250 日和同类归一化对比 | chNorm |
| 6 | 相关性三图 | 热力图（多同类）＋滚动 60 日相关＋滞后互相关 lag −5~+5 | chHeat/chRoll/chLag |
| 7 | 信号次日反应 | 逐标的「缺口 vs 收盘」表 | chSig |
| 8 | 逐只同类表 | corr250/corr60/beta/相对强弱 + 信号后缺口 | chEtf/chLead |
| 9 | 信号回测 | 三种做法：开→收 / 开→持5日 / 开→次日开，带 t、胜率、年化 | chBt |
| 10 | 反向信号 | 负信号（≤ 阈值）单独一节，39 样本那种 | §9 |
| 11 | 历史大日对照 | 12 次百点长阳 → 单股换成涨停/大阳日，看前夜信号在不在 | §10 |
| 12 | 领先滞后 | 谁带谁（lag 相关柱） | chLag |
| 13 | 结论三件套 | 五维评分卡（0~100，写明人工示意）＋ 6 步决策漏斗（→ 做/不做）＋ 方案表（三条按可行性排），**放主力资金节之前** | §12 |
| 14 | 主力资金加权 | 占比分五档（Q1~Q5 走势 + 收阳率）＋ 散点图（占比 vs 开盘→收） | §13.4 |
| 15 | 六层排雷 | 公司 / 筹码 / 情绪（见 STOCK-LAYERS） | 单股专属 |
| 17 | 分布图 | 信号次日 缺口/全日涨幅/开→收 三合一柱状直方图（不是只看均值）；反向组、主力≥7% 当日、高开日主力正 vs 负；配 n/均值/中位/P10~P90/正数占比 表 | QQQ §? chSig/直方 |
| 16 | 变量库 | name/src/n/res/t/verdict 每行一变量 | 单股专属 |
| 19 | 新闻 / 公告关联 | 东财搜索新闻条数按日（近~6 个月，360 条上限）画日线叠涨幅+次日涨幅柱线图；分档表（0/1/2-4/5-9/10-19/≥20 条 × 当日涨幅、次日涨幅、次日缺口、收阳率）；当日标题表（看到是不是事后复盘稿）；公告条数 vs 当日/次日涨幅表 | 002119 §16/§17 chNews |
| 20 | 盘口微观 | 12-18 之后 5m 分时线 + 封板 5m 根数 / 开盘 30 分成交占比 / 炸板波次 / 封单占流通（东财涨停池只有当天，**必须每天收盘落库**） | chM5 |
| 19 | 席位画像 | 买五卖五（席位/买/卖/净/东财 3 日胜率）+ 买一席位历史 n/次日 t + 一句「机构净卖 / 有没有一线游资」 | 000586 §19 |
| 18 | 连板分层 + 情绪温度 + 题材地位 | 五档连板表（n/次日缺口/涨幅 t/阳/晋级/跌停）+ 温度四档（冷/温/热/分歧）+ 同行业涨停对比 + 概念板块 + 封单占流通 | chLayer/chTemp |
| 18 | 出场表（拿了什么时候出） | **排在最前**（s0 今日验证之后、K线之前，编号 0.5）：买入信号后各卖法对照：次日开盘卖 / 次日收盘卖 / 持 N 日 / 跌破 MA5 收盘卖 / 持到断板 / 高开>5% 分档；带 n、均值、中位、t、胜率 + 一句「默认卖法」 | 见第 11 步 |

- 每节必须有 `take` 一句话 + 表 + 图三件至少两件；段落内数字必须能回查 json。
- 结论三件套不许省：漏斗每步写「是/否 + 数字」，最后一步落到「不挂调度 / 不实盘 / 先 paper ≥20 笔」。
- 反向信号、大日对照、滞后相关这三节，单股版最容易漏 —— 漏了就是「少了点什么」。
- 图数验收：`s.count('class="chartimg"')` 必须 ≥ 10（含分布图，300308 v2 已到 17 图 / 15 节）；QQQ 页 12 图 / 2.7MB / 12 表是基线。
- **分布图不许省**：均值会被尾部拉偏，每个信号组都要给直方图 + 中位/P10~P90/正数占比。
- **新闻/公告关联必须有**：corr(新闻条数, 当日涨幅) ≈ 0.3 是同日镜像（新闻是结果不是原因）；corr(新闻条数, 次日涨幅/缺口) ≈ 0 → 零预测力。必须给出「新闻量对次日无预测、涨停日新闻是盘后复盘稿」的判决；公告日 vs 无公告日涨幅 + t、corr。


### 10. 体检清单（交付前逐条 grep，翻车都在这）

改完 `mk_*.py` 别急着 cp，先过一遍：

1. **旧数字残留**：改完分析要 `grep -c` 上一版的数（如 `1.89%`、`lag+2`）必须是 0；`mk_*.py` 里手写的数字和 json 里的不是同一个来源就会打架。
2. **同名字段跨节一致**：结论卡 / 评分卡 / 漏斗 / 表格 里的同一个数只能有一个值（例：缺口均值 结论卡 +1.81% ⇔ 评分卡 +1.81% ⇔ 漏斗 +1.81%，不能一处 1.89）。
3. **lag 口径写清**：`lag+1` = 领先一天（同类前一日 → 个股次日）。别写「lag+2 归零」，要写「lag+1 已掉到 0.04」这种带数值的。
4. **n 要跟口径配**：QQQ 信号 n=33（去重后），主力≥7% n=147，高开日 n=241，反向 n=39/452 —— 表里的 n 和正文的 n 一样。
5. **占位符 / 空值**：`re.findall(r'<td[^>]*>\s*</td>')` 必须 0 个；没数据的写「—」（如变量库 t 为 None → 显示 `—`，不能留空 td / None / NaN）。
6. **图和 id 一对一**：`re.findall(r'alt="(ch\w+)"', html)` 的集合 == `mk_*.py` 里 C('...') 的集合，无多的无少的；chart div 的 class 只能是 `chart` / `chart2`（写 `chart3` staticify 抓不到，会少一张图）。
7. **重跑顺序固定**：`analyze.py → analyze2.py → add_ext.py（合并 ext/dist）→ mk_*.py → staticify.py → cp`。`analyze.py` 会覆盖 data.json 的 ext/dist，必须再跑 add_ext。
8. **验收脚本**：420 宽 `scrollWidth==innerWidth`、img `naturalWidth>0`、`<script>`==0、`chartimg` 数 == 图数、`h2` 数 == 节数。
9. **数字回查**：随机抽 5 个页面数字，能在 data.json 里 `grep` 到同样的值；对不上就改脚本重跑。
10. **同步**：`/sdcard/Download/<名>.html` 和 `/root/amcp/qlib-report/<名>.html` 两个都 cp，大小一致；PROGRESS 追一行。

> 第 6 条和 `chart3` 是 300308 v2 真踩过的坑：热力图 div 写成 `class="chart3"`，staticify 正则只匹配 `chart2?`，13 图变 12 图。

### 11. 出场：拿了什么时候出（2026-12-18 加，必做）

信号告诉你「什么时候进」，这一节告诉你「什么时候出」。用同一份日线，对每个买入信号（主力占比≥7% / 涨停日 / QQQ 信号…）逐笔算：

1. **次日开盘卖** / **次日收盘卖**：最朴素两种，算 n、均值、中位、t、胜率
2. **持 N 日**：N = 1/2/3/5/10/20 各一行，看均值和中位（均值被尾部拉偏，以中位为准）
3. **跌破 MA5 收盘卖**：买入后每日收盘看是否跌破 MA5，跌破次日/当日收盘出
4. **持到断板**：连板股专用，涨停日买入、持有到不再涨停当日收盘卖
5. **分档**：次日高开 >5% 开盘卖 vs 收盘卖；≤5% 开盘卖 vs 收盘卖
6. **止损**：开盘低于 −5% 止损 / 跌破 MA5 止损

输出进 `exit.json`（或 data.json 的 `exit` 字段），页面单开一节「0.5 拿了什么时候出」**放在最前面**（今日验证之后、K线之前，TOC 第二位）：表 + 一条默认卖法 + 一句「不保证，n 小」。**完成判据**：页面里能看到每个卖法的 n/均值/中位/t/胜率，和一句可执行的默认卖法。


### 12. 新闻 / 公告关联（2026-12-19 加，必做）

数据（都在东财，免费免 key，sleep 0.3s）：

1. **新闻**：`search-api-web.eastmoney.com/search/jsonp?cb=cb&param=<JSON>`，`type:["cmsArticleWebOld"]`、`keyword=<股票名>`、`sort:"time"`、`pageSize:30`、`pageIndex:1..30`。**只覆盖最近约 6 个月 / 360 条**（第 13 页起重复），别拿它做长历史。落 `news_kq.json`：`date/time/title/content[:160]`。
2. **公告**：`np-anotice-stock.eastmoney.com/api/security/ann?sr=-1&page_size=100&page_index=1..&ann_type=A&client_source=web&stock_list=002119` → `data.list[]`（`notice_date/title/columns[0].column_name`），可翻到 2009（1400 条）。
3. 算（news.py）：按日计数 → 跟日线对齐；**分档** 0/1/2~4/5~9/10~19/≥20 条，每档 n、当日涨幅、收阳率、次日涨幅、次日缺口、次日收阳率；corr(条数, 当日) / corr(条数, 次日) / corr(条数, 次日缺口)；峰值日（≥10 条）逐日表（含次日）；当日新闻标题表；公告日 vs 无公告日 vs 次日涨幅 + t。
4. 页面：`§16 新闻关联`（`chNews`：新闻条数柱 + 当日涨幅线 + 次日涨幅线；分档表；峰值日表；当日标题表）+ `§17 公告关联`（三天数 t 表 + 最近公告表）。**图 id 只能 `ch*`，class 用 chart2**。
5. 判决写法：新闻条数跟当日涨幅正相关 = 同日镜像；跟次日≈0 → 「涨停是资金先动、新闻后到」。公告日无方向（t<2）就写「公告只是披露节奏」。

**完成判据**：页面里能看到 分档表 + chNews 图 + 当日标题列表 + 公告 t 表。参考实现 `/root/tmp/002119/news.py`。

### 13. 连板分层 / 情绪温度 / 题材地位 / 席位画像 / 盘口微观（2026-12-19 加，连板/情绪票必做；QQQ 类不用）

pi 审 000586 时点出的三块，全落地了，参考实现 `/root/tmp/000586/micro/`（pool.py → analyze_micro.py → mk_micro2.py）。

1. **全市场连板分层**：`pool.py` 扫 `/root/quant/data/all_daily_bs/*.csv.gz`（5454 只、1931 日、~25s），按不复权 pct ≥ 9.7（30/68 开头 19.5）判涨停、`high/pc-1 ≥ th-0.25 且 pct < th-1` 判炸板、`pct ≤ -th` 判跌停；逐只累计连板 `lbc`，输出每日 `[zt, zb, dt, max_lbc]` + 每股涨停事件（`d,c,lbc,nxt_pct,nxt_gap,nxt_lu,nxt_dt`）。**坑：baostock csv 列序 date,code,open,high,low,close,preclose,volume,amount,adjustflag,turn,tradestatus,pctChg,isST → o=p[2] h=p[3] l=p[4] c=p[5] pc=p[6]，pct=p[11] ts=p[10] isST=p[12]，别拿 p[3] 当 open（我第一版全错还 gap 均 16%）。** 过滤 `|nxt_gap|<25 且 |nxt_pct|<35` 去新股/除权。
2. **分层表 + 图**：首板 / 2 板 / 3 板 / 4~6 板 / 7 板+ 五档，每档 n、次日缺口均、次日涨幅均+t、收阳率、晋级率、跌停率；结论口径「越高的板越强、也越容易次日跌停」。000586 实测：首板 +1.72%/晋级 17.7%；3 板 +3.33%/晋级 48.4%/跌停 10.6%；7 板+ +5.48% 跌停 11.9%。
3. **情绪温度**：每日 zt 家数、炸板率 = zb/(zt+zb)、最高板、昨日涨停今日溢价（昨日涨停股今日 pct 均值）→ 分档：冷 <40 家、温 40~80、热 ≥80、分歧 炸板率≥30%；对 3 板样本按温度分档算次日涨幅+t/晋级/跌停。000586 12-18：zt 50、炸板率 39.8%、最高 3 板 → 分歧档（+3.14%/晋级 48.4%/跌停 11.5%）；冷档 n=6 标不认。**当日 000586 自己就是最高板**。
4. **题材地位**：东财 `emweb.securities.eastmoney.com/PC_HSF10/CoreConception/PageAjax?code=SZ000586` → `ssbk[].BOARD_NAME`（概念/板块名清单）+ `hxtc` 主营；东财涨停池 `push2ex.eastmoney.com/getTopicZTPool?ut=7eea3edcaed734bea9cbfc24409ed989&dpt=wz.ztzt&Pageindex=0&pagesize=300&sort=fbt:asc&date=YYYYMMDD`（**只有当日，传历史日期也返回最新日；Pageindex 参数已失效、pagesize 给 300 全量**）取 `hybk` 同行业涨停清单：代码/名/lbc/首封 fbt/末封 lbt/炸板 zbc/封单 fund(元) → 同题材几家里自己排第几、封单占流通%，判「龙头但没梯队」。`getTopicZBPool`/`getTopicDTPool` 实测 rc=102 空，炸板用本地 pool.py 的 zb 即可。
5. **席位画像**：东财 datacenter `RPT_BILLBOARD_DAILYDETAILSBUY` / `...SELL`（filter `(TRADE_DATE%3D%272026-12-17%27)(SECURITY_CODE%3D%22000586%22)`，columns=ALL）→ 买五卖五：席位名/BUY/SELL/NET/RISE_PROBABILITY_3DAY；再查某席位历史 `filter=(OPERATEDEPT_CODE="10046745")`（**用 OPERATEDEPT_CODE，用名称会有编码/参数问题**）翻页 500/页 → 该席位历史上榜次日：把每条 (code,date) 回 gz 读次日 pct 和 gap，算 n/均/t（000586 买一 开源西安西大街 n=3976 次日 +1.59% t14、缺口 +1.75%，跟全市场首板无差 → 不是溢价席位）。判「机构专用净卖 + 无一线游资 = 机构跑散户接」。
6. **盘口微观（只有当天，得落库）**：新浪 5m `quotes.sina.cn/cn/api/json_v2.php/CN_MarketDataService.getKLineData?symbol=sz000586&scale=5&ma=no&datalen=400` → 当日 48 根，画 5m 收盘/最低线；算封板 5m 根数、开盘 30 分钟成交占比、炸板波次（收盘<涨停价 的连续根）、对照东财涨停池的 炸板次数 zbc/末封 lbt/封单 fund。000586 12-18：炸板 3 波、封单 2408 万（0.1% 流通）、末封 14:48、换手 25% → 「烂板回封，次日打折看」。**这段历史回补不了：让用户从今天起每天收盘后 curl 一次涨停池落 json。**
7. 页面：`§18 连板高度分层 + 情绪温度 + 题材地位`（chLayer 柱线图「次日涨幅均 / 晋级率」、chTemp 柱线图「次日涨幅均 / 跌停率」+ 3 张表）`§19 龙虎榜席位画像`（买五卖五表 + 席位历史统计）`§20 盘口微观`（chM5 5m 分时线 + 封板统计表）。图加 3 张、节 +3，TOC 跟到 s20。
8. **判决写法**：分层表说明原来用全部涨停 n=54 糊在一起偏保守；温度档说清 12-18 落在哪档；题材地位写「最高板但同题材没梯队」；烂板写「封单 0.1% 流通、3 炸，晋级率打折不认」。

**完成判据**：页面有 chLayer / chTemp / chM5 三图 + 分层表、温度分档表、同行业涨停表、买五卖五表、盘口表；全市场 pool.json 生成、席位历史 t 值落地。


### 14. 首屏板块结论索引（2026-12-19 加，必做）

`verdict` 4 格之后、正文第 0 节之前，放一个 `.sums` 卡（id=`sums`）：**每块一行，按节号排序，点一条跳到该 section**。每行 = 节名 + 判决标签 + 一句话判决 + 关键数 + `›`。

- 标签四种：`有`（有信号可做/显著）、`无`（不成立/无关）、`死`（判死）、`差`（风险/烂板）；写成 `<span class='stag y|n|d|w'>`，CSS 内联在页面 `<style>`。
- 必列块：出场、今日、主力占比、五档、信号次日、相关性、做T、MA择时、反向、大阳、领先滞后、新闻、公告、连板分层、席位、盘口、结论、排雷、变量库、分布 —— 一共 20 行左右，**每行必须带一个数字**，不许写「见下文」。
- 数字从 data.json / exit.json / micro2.json 动态读（和正文同源），正文改数索引自动跟着变（因为都在 mk_*.py 里用 f-string 拼）。
- 判决一句话要能站：e.g. 「公告 无 无方向 · 有公告日 −0.86% t −1.52 只是披露节奏」「新闻 无 零预测力 · 126 条全是复盘稿」。
- 验收：`grep -c "class='srow'"` ≈ 20；每行 href 对应的 id 在页面里存在。

## 规则

1. 结论必须带样本数和 t 值；n<10 或 t<2 要说「不认」。
2. 不手改 HTML，只改生成脚本；每版留 `.bak` 或版本号（v3/v4/v5）。
3. 每页首屏必须有**阶段结论卡**：现在什么状态、高开概率、有没有方向、做不做。
4. 工作全在 kali 容器跑（`env_exec` arch），别在 App 里跑大批量任务（会 OOM 被杀）。
5. 网页不能有外部依赖，离线手机能开。
6. 单股页不挂组合信号；组合策略（size+trend / combo）与单股研究分开。
7. 单股页不是缩水版：对表第 9 步 22 块（含 §18 连板分层/温度/题材、§19 席位、§20 盘口），图 ≥ 10，节 ≥ 13（QQQ 2MB 页是基线）。
9. 首屏必须有 `.sums` 板块结论索引（每块一行 + 标签 + 一句判决 + 数字 + 跳转锚），结论写前面，别让人滚十几屏找。
8. **每页必须有「拿了什么时候出」**：有买入信号没卖出规则等于没写完；出场表必须带 n/均值/中位/t/胜率，并给一条默认卖法（例：次日高开>5% 开盘卖，否则跌破 MA5 收盘卖）。


10. 交付默认是**翻书页**（pagerify，一屏一块、上下页可退），不是上下长滚。
10.5 **默认交付物已改为 PDF（2026-12-25 定）**：`python3 tools/page2pdf.py [code...]` → `/sdcard/Download/ai-static-quant_<code>.pdf`。
   - 白底 A4：量化 22 块（print CSS 展开全部 `.page`、图压 400px、深底图像素反转成白底）+ `gen_report_v2.py` 的 CN 全面研报 v2（35~40 页）`pdfunite` 合订。
   - 单股页多一块 `22 · TradingAgents-CN 全面分析（AI 研报）`（`tools/cn_block.py`，数据 ta-cn Mongo `analysis_reports` 最新；注意 603288 的 §21 已是「可追验证」，所以统一排 22）。
   - CN 研报 v2 留白坑：`chart_cashflow` 的 ratio 越界标注会撑出巨图（1499×4834）→ 已 clip + 不画越界文字。

## 按需读

- [REFERENCE.md](REFERENCE.md) — 数据源代码、字段含义、隐藏坑（东财限频、腾讯 .OQ、ETF 640 根、env_read_file 读图失败等）
- [STOCK-LAYERS.md](STOCK-LAYERS.md) — 单股专属六层、变量库字段、每日复盘 6 栏、不装的机构级清单
- [TEMPLATE.md](TEMPLATE.md) — mk_*.py 页面骨架与 CSS/JS 片段
- `scripts/staticify.py` — echarts → base64 PNG + 删 script（标准交付环节）
- `scripts/shot.py` — 420 宽 headless 截图 + scrollW/imgs/tables 检查

### 15. 可追验证：算法卡 + 字段绑定 + verify.py（2026-12-19 加，必做）

「算出来的数无法追」是这轮被点名的缺陷。三件事一起做（样板：/root/tmp/603288）：

1. **算法卡 `.algo`**（每节 h2 之后，一条虚线小卡）：
   - `源` 数据源 + 接口/文件（含路径）
   - `算` 公式（一句话、带符号的算式，如 `ratio=ratioamount；intra=c/o−1；corr(ratio,intra)`）
   - `样本` n/窗口 + `字段` data.json 路径（`<code>kpi.ret20</code>`）
   - `重跑` 命令（`python3 analyze.py` / `exit.py` / `verify.py`）
   - 实现：mk_*.py 里定义 `ALGOS = {sid: (名, 源, 算, 样本, 字段, 命令)}`，写 `inject_algo(body)` 在 `</h2>` 后插卡（无 h2 的挂在块尾）；`body = inject_algo(body)` 放在组装 doc 之前。
2. **字段绑定**：正文每个关键数字必须在 SUMS/表格/文案里能对应到 data.json 字段（算法卡里写明路径）；verify.py 的 PAIRS 表把「页面标签 → data.json 路径 → 公式」一一列出。
3. **verify.py（一步 + 二步）**：**独立读源文件重算**（不读 data.json）：
   - 源：baostock gz（`/root/quant/data/all_daily_bs/<code>.{sh,sz}.csv.gz` 列序 date,code,open,high,low,close,preclose,volume,amount,turn,tradestatus,pctChg,isST → 只用 tradestatus=='1'）、新浪 MoneyFlow 原始 json（`mf.json` 去 trade>0 与 ratioamount 空值）、新浪 K（k.json 交叉源）。
   - 20 条 PAIRS：close/pct/ret20/ret60/ret250/ma20/ma60/ma250/dd_hi/vol60/mdd60、fl_n、corr_ratio、sig_n、sig_oc_avg、sig_oc_t、sig_oc_win、sig_gap_avg、sig_intra_avg、sig_hold5_avg；每条算 diff=abs(重算−data) 容差 0.015、`ok` 还要求该数字在页面文本出现（允许绝对值形式）。
   - 二步 oos：corr 前后半（0.602/0.656 稳）、≥7% 信号前后半（+1.32/+1.42 稳）、阈值 0.05/0.07/0.10 敏感性（当日 +1.22/+1.36/+1.63、次日缺口 0.06/0.11/0.04、持5日 0.24/0.24/0.42 均不显著）、次日缺口>0 占比 42%（抛硬币）。
   - 输出 `verify.json`（rows/oos/n_pass/n_total/gen/sources）→ 页面 **§21「可追验证」** 卡：算法卡 + 通过表（指标/data字段/重算/data/diff/过/公式）+ take（`一步 20/20 通过`）+ §21.1 二步表。
   - 坑：① HTML 里别写 ✅/❌（字体缺字形会显示成「缺」方块）→ 写「过 / 缺」；② pagerify.py 顶栏标题曾写死 000586 → 早改成了读 `<title>`（`ptitle`）；③ 同轮写文件后 shell 读不到（竞态），先写入下一轮再跑；④ verify.html 的默认 SRC 用 `-st.html`（未 pagerify）或传参。
4. **TOC + sums**：加 `("s21","21 验证")`；sums 加一行 `("s21","验证","y","一步 20/20 · 二步稳", ...)`。
5. **验收**：`grep -c "class='algo'"` ≈ 24（22 节 + s21 + verdict 可选）、`verify.py | tail -1` = `pass 20/20`、pagerify pages+1。

**完成判据**：每节有算法卡（源/算/样本/字段/重跑），verify.py 输出 n_pass/n_total 并全过，页面有 §21 表与「一步/二步」结论。

## 规则（补）

11. **每个数必须可追**：页面上出现的统计数，要么在算法卡写清源+公式+字段，要么在 verify.py 的 PAIRS 里有对应行；verify 没跑或没过的页面不算交付。
