# AI 静态量化 · ai-static-quant

单股量化研究页（纯静态 HTML，零依赖、离线手机能开）＋生成它们的那套流程（skill + 脚本源）。

活人做手工研究用的：每天收盘后跑一遍，看「今天什么状态、拿了什么时候出、明天谁有信号」。**不挂调度、不做 BOT、不下单。**

## 目录

```
pages/   成品页（单个 HTML，echarts 图全内联成 base64，<script> 数为 0）
skill/   stock-quant-page 技能：22 块标准 + 数据源速查 + 体检清单
src/     每只票的生成源（analyze / exit / news / mk_*.py）
tools/   staticify.py（echarts 动态页 → 静态页，chromium CDP 截 canvas）
```

## 成品页

| 文件 | 内容 | 图 / 节 | 大小 |
|---|---|---|---|
| `pages/000586-汇源通信-量化.html` | 汇源通信 3 连板 T 字板（含 §18 连板分层 / 情绪温度 / 题材地位、§19 席位画像、§20 盘口 5m） | 22 图 / 22 节 | 3.35MB |
| `pages/002119-康强电子-量化.html` | 康强电子（涨停 + 占比 66.6%，含 §16 新闻 / §17 公告关联） | 19 图 / 19 节 | 3.03MB |
| `pages/001317-三羊马-量化.html` | 三羊马 两连板（出场表前置 0.5 节） | 18 图 / 16 节 | 2.77MB |
| `pages/000818-航锦科技-量化.html` | 航锦科技（16 节标准版） | 18 图 / 16 节 | 2.72MB |
| `pages/300308-中际旭创-量化.html` | 中际旭创 v2（首次按 16 块重做） | 17 图 / 15 节 | 2.66MB |
| `pages/QQQ-A股传导.html` | QQQ 涨 ≥3% 对 A 股次日的传导：33 信号、20 ETF、13 龙头、回测、主力资金五分位 | 12 图 / 13 节 | 2.71MB |
| `pages/量化台.html` | 策略总台（20 条实验、活 2 死 24，含 QQQ 传导节） | 22 图 / 15 节 | 2.43MB |

## 22 块标准（单股页，少一块不算完）

1 阶段结论卡 · 2 TOC · 3 KPI · 4 主图 K 线 · 5 归一化 · 6 相关性三图（热力 / 滚动 60 日 / 滞后 lag −5~+5） · 7 信号次日反应 · 8 逐只同类表 · 9 信号回测（开→收 / 持 5 日 / 开→次日开，带 t） · 10 反向信号 · 11 历史大日对照 · 12 领先滞后 · 13 结论三件套（五维评分卡 + 6 步漏斗 + 方案表） · 14 主力资金占比五分位 + 散点 · 15 六层排雷 · 16 变量库 · 17 分布直方图 · 18 连板分层 / 情绪温度 / 题材地位 · 19 席位画像 · 20 盘口微观（5m 分时 + 封单 / 炸板） · 0.5 出场表（拿了什么时候出，排最前） · 16 新闻关联 · 17 公告关联

细则见 `skill/SKILL.md`；数据源（腾讯 fqkline / 新浪 K & MoneyFlow / 东财 datacenter & 涨停池 / baostock gz）见 `skill/REFERENCE.md`。

## 怎么复现一页

```sh
# 1) 拉数据 → analyze.py → exit.py → news.py → micro/pool.py → micro/analyze_micro.py
# 2) 写 mk_<代码>.py（照 skill/TEMPLATE.md）
python3 mk_<代码>.py                      # → <代码>-v1.html（带 echarts JS）
python3 tools/staticify.py <代码>-v1.html <代码>-st.html   # 需要 chromium
# 3) 420 宽验收：scrollWidth==innerWidth、img naturalWidth>0、<script>==0、图数==节数
```

## 口径与结论（别当投资建议）

- 全部是历史统计 + n / t 值；n<10 或 t<2 的写「不认」。
- 主力资金用 `ratioamount`（占成交额比）分五档，不用 net 正负号；它是收盘后才有的数，只能做纪律。
- 隔夜（QQQ≥3% → A 股次日）只影响开盘那张脸：缺口胜率高、开→收不赚。
- 连板越高次日越强也越容易直接跌停；烂板（炸板多次、封单占流通 0.1%）要打折看。
- 数据源都是免费接口，随时可能限频 / 改字段；脚本里的 URL 按 2026-12 的可用性写。

## CN 研报块 + PDF 交付（2026-12-25 定）

单股页末尾多了一块「22 · TradingAgents-CN 全面分析（AI 研报）」：观点/信心/风险/门禁结果 + 一句话 + 多空依据 + 交易计划 + 主要风险点。
- 生成：`python3 tools/cn_block.py`（全部页）或 `python3 tools/cn_block.py 000586`；可重复跑（`<!--CNBLOCK-->` 包住，旧块替换，IDS/LBL/toc 只加一次）。
- 数据：ta-cn Mongo `tradingagents.analysis_reports` 最新一篇（`/root/amcp/sim/cn_gate.latest`）；没研报就显示「还没跑」+ 命令。
- 新文章重的研报：`cn_sweep.py --pool /root/amcp/sim/cn_pool.txt`（39 只并集）或 `python3 /root/ta-cn/run_full.py 000586`。
- 编号：统一排 22（603288 的 §21 是「可追验证」）。翻书页（pagerify）的两个页面（000586、603288）同步改 `IDS`/`LBL`/目录；其余 4 页是长页直接插。

### 默认交付：PDF（白底 A4，合订 CN 研报）

**单股默认交付物 = `/sdcard/Download/ai-static-quant_<code>.pdf`**（HTML 只是中间产物）。

```sh
python3 tools/page2pdf.py            # 全部 6 位代码页
python3 tools/page2pdf.py 000586     # 指定
```

pipeline（`tools/page2pdf.py`）：
1. 读 `pages/<code>-*.html`（含 22 块 + CN 块）
2. 注入 print CSS：`@page A4 9mm/8mm`、所有 `.page` 展开成一长条（不再一屏一页）、隐藏 `.pgtop`/翻页条、表格允许换行、图 max-height 400px
3. **图翻白**：原本深色底（角像素亮度 <80）的 base64 PNG → `invert + 色相 +180°` 像素级反转（红绿语义不变）
4. WeasyPrint → `/tmp/quant_<code>.pdf`
5. 调 `/root/ta-cn/venv/bin/python /root/ta-cn/gen_report_v2.py <code> --out /tmp/cnv2_<code>.pdf`（CN 全面研报 v2：结论/KPI/价格趋势/估值/基本面/六维打分/风险 + CN 原始章节附录）
6. `pdfunite` 合订 → `/sdcard/Download/ai-static-quant_<code>.pdf`

坑（12-25 修过）：
- `gen_report_v2.py` 的 `chart_cashflow`：净利≈0 时 `现金流/净利` 会到 −18.4x，轴外注释被 `bbox_inches='tight'` 撑出 1499×4834 的巨图 → 后面几页各只剩一张图、大片留白。已修：ratio 先 `np.clip` 到 ylim，超界的文字不画，`ax2.set_ylim(lo, hi)` 覆盖负值。
- 深色图直接塞白底 PDF 很丑，CSS `filter:invert()` WeasyPrint 不支持 → 只能在 Python 里做像素反转（`ImageOps.invert` → HSV H+128）。
- `skills` 里这份页面的旧口径「交付默认翻书页 HTML」已被 PDF 取代（翻书页仍可手机点着看，但默认交付 PDF）。
