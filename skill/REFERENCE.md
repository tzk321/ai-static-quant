# REFERENCE — 数据源 / 工具 / 坑

`stock-quant-page` 的参照卷。选数据源、写抓取脚本、排错时翻它。

## 数据源速查（都在 kali 容器里跑）

| 用途 | 接口 / 路径 | 字段 / 备注 |
|---|---|---|
| 美股 / ETF / 指数日 K | `https://web.ifzq.gtimg.cn/appstock/app/fqkline/get?param=<code>,day,,,1600,qfq` | 返回 `data.<code>.qfqday` 或 `.day`，行 = [date, open, close, high, low, volume] |
| 美股 QQQ 代码 | `usQQQ.OQ` | **必须带 `.OQ`**，`usQQQ` 只给 2 根 |
| A 股指数/ETF 代码 | `sh000001` `sz399006` `sh000688` `sh000300` `sh512480` … | ETF 只给约 640 根（2023 后），指数 1600 根；有冷却，失败 sleep 后重试 3 次 |
| 个股日线（baostock） | `/root/quant/data/all_daily_bs/<code>.{sh,sz}.csv.gz` | 列：date,code,open,high,low,close,preclose,volume,amount,adjustflag,turn,tradestatus,pctchg,isST |
| 主力资金（新浪） | `MoneyFlow.ssl_qsfx_zjlrqs`（已落 `/root/tmp/qqq/sina_fflow.json`） | 每行：opendate, trade, changeratio, turnover, netamount, **ratioamount**, r0_net … |
| 东财资金流 | `push2his.eastmoney.com/api/qt/stock/fflow/daykline/get?...secid=1.512480...` | 会限频 RemoteDisconnected，别批量并行 |
| 龙虎榜 / 杀猪盘 / 报价 | MCP `astock`：`quote` `rank` `lhb` `trap` `limit_up` `sector_flow` `market_snapshot` | 工具直接给 JSON，适合盘中/快照 |
| 基金持仓全量 | 东财 `datacenter-web.eastmoney.com/api/data/v1/get`，reportName=`RPT_MAINDATA_MAIN_POSITIONDETAILS` | 需 UA + Referer `https://data.eastmoney.com/`，pageSize 500 分页 |
| 十大流通股东 | 同上，reportName=`RPT_F10_EH_FREEHOLDERS` | 500 行 |
| 机构持仓汇总 | 同上，reportName=`RPT_MAIN_ORGHOLD` | Q3 基金/QFII/社保等 |
| 实时报价 | `qt.gtimg.cn`（GBK，第 4 位价、第 33 位涨跌幅） | mcp astock 盘中常返 0 时用它 |
| 研报/公告 | `cninfo`（cbdn paper 链路）/ 东财 | 按需 |

## 关键口径（踩过才知道）

1. **主力资金用占比不用正负号**：`ratioamount = 主力净额/成交额`。QQQ 高开日 n=1049，corr(ratio, 开盘→收)=+0.324；用 `netamount` 正负号 corr 只有 0.03。
   - 分五档：Q1（≤−6.7%）开盘后 −0.98%、24% 收阳；Q5（≥+7.4%）+1.30%、81% 收阳；Q3 附近为 0 分界。
   - 回归：intra% = 0.31 + 7.74×ratio（每 1% 占比 ≈ 7.7bp），R² 0.11；gap 本身系数 −0.20。
2. **QQQ ≥3% 次日 A 股**：缺口胜率 82~85%（上证 +0.62%、半导体 +2.69%），但**开盘买→收盘全负**（半导体 −0.99%、t −1.03）。传导只在半导体/科技线。
3. **百点长阳**：定义 上证单日 ≥+2.77% 且实体大阳。历史 12 次，前夜 QQQ ≥3% 只有 1 次（2022-03-16）。
4. **相关性分同日/次日**：同日 = 两地都开市的样本；次日 = QQQ 日期 d 后 A 股下一交易日。纳指 ETF（513100/513300/159941/513500）次日 0.6+ 是**跟踪本体**，不是传导。
5. **领先滞后**：普通交易日 QQQ→A 股次日 corr ≈ −0.02，lag+2 起归零；内部龙头→ETF 次日 0.001。
6. **回测成本**：次日开盘换仓 0.15% 费；开→收成交一笔；不隔夜单笔止损 −1.5%。
7. **小样本**：ETF 的 QQQ 信号 n 多为 10（ETF 2023 后才有）；龙头 n=33（海光 16）。n<10 或 t<2 只能写「不认」。

## 页面生成约定（601100 标准 / QQQ 页标准）

- 目录：`/root/tmp/<主题>/`，主脚本 `mk_*.py`，产物 `<主题>.html` → staticify → `<主题>-st.html`
- CSS：`#0e1116` bg、`#151b24` card、`#dbe3ee` 字、`#7d8aa0` 次字、`.up{color:#f05252}` `.dn{color:#22c55e}`；`.card{overflow-x:auto}`；`.chartimg{width:100%;height:auto;display:block;border-radius:8px}`
- 图：echarts 读 `/root/amcp/sim/echarts.min.js` 内联；`animation:false`
- 每节固定顺序：h2 → 一句话 take（`.take`）→ 表 → 图 → 脚注
- 首屏：阶段结论卡（信号 / 开盘 / 方向 / 动作）+ 4 盏灯
- 交付路径：`/sdcard/Download/<中文名>.html`，镜像 `/root/amcp/qlib-report/<名>.html`

## 工具与脚本

| 工具 | 作用 | 注意 |
|---|---|---|
| `scripts/staticify.py in.html out.html` | 起 chromium CDP（端口 9340），取每个 `.chart/.chart2` 的 echarts `getDataURL(pixelRatio:2)`，删全部 `<script>`，div 换 `<img>` | 依赖 `/root/amcp/sim/echarts.min.js` 已内联；等 5 秒；打印 `got N imgs` |
| `scripts/shot.py` | 420 宽 headless 截图到 shot_*.png + 输出 scrollW/imgs/tables/height | 改 SRC/OUT 两行；端口 9346 别和 staticify 同跑 |
| `mcp astock` | 实时行情工具集 | 盘中/快照用 |
| `env_exec` target=arch | 所有重活在 kali 容器 | **别在 App 里跑**大命令（OOM 被杀） |
| `env_read_file` | 读 json / 文字输出 | 读 jpg/png 常报 `bad base-64`，别依赖截图肉眼核对，用 DOM 文本核对 |

## 坑清单

1. 东财 push2his 限频 → RemoteDisconnected；腾讯 fqkline 换着用。
2. 腾讯 `usQQQ` 要写 `usQQQ.OQ`。
3. 腾讯 ETF 只 640 根，指数 1600 根；`sh513300`、`sh515030`、`sh512660`、`sh512880`、`sz159819`、`sh516010`、`sh515790` 有 1400+ 根（带上市早）。
4. python 的 `%` 格式化里正文含 `%` 必须写 `%%`，否则 `ValueError: unsupported format character`；中文逗号也会撞（0xff0c）。干脆用 f-string。
5. env_exec / env_write_file 同一轮并行不保证顺序：写文件后下一轮再读，或串行。
6. echarts div 属性用双引号时 Python 字符串里要 `\"`，否则 SyntaxError。
7. staticify 必须用 `re.sub(r"<script>.*?</script>", "", h, flags=re.S)` 全删，别 rsplit。
8. App 进程会被系统杀（同时跑 headless chromium + 大目录扫描）→ 分开跑，用容器。

## 东财 datacenter 接口（300308 实测 2026-12-18 可用）

```
base = https://datacenter-web.eastmoney.com/api/data/v1/get?reportName=<NAME>&columns=ALL&filter=(SECURITY_CODE%3D%22<code>%22)&pageNumber=1&pageSize=<n>&sortColumns=<col>&sortTypes=-1
```

| reportName | 内容 | 关键字段 |
|---|---|---|
| RPT_F10_EH_FREEHOLDERS | 十大流通股东 | HOLDER_NAME, FREE_HOLDNUM_RATIO, HOLD_NUM_CHANGE, HOLDER_RANK, END_DATE |
| RPT_HOLDERNUMLATEST | 股东户数（最新一期） | HOLDER_NUM, PRE_HOLDER_NUM, HOLDER_NUM_RATIO, END_DATE, AVG_HOLD_NUM |
| RPT_MAIN_ORGHOLD | 机构持仓（按 ORG_TYPE_NAME 筛「基金」） | HOULD_NUM, TOTAL_SHARES, FREESHARES_RATIO, HOLDCHA, HOLDCHA_NUM, HOLDCHA_RATIO |
| RPTA_WEB_RZRQ_GGMX | 融资融券个股明细（filter=(SCODE="...")） | DATE, RZYE, RQYE, RZYEZB, RZMRE, RZCHE |
| RPT_DATA_BLOCKTRADE | 大宗交易 | TRADE_DATE, DEAL_PRICE, PREMIUM_RATIO, DEAL_AMT, BUYER_NAME, SELLER_NAME |
| RPT_CSDC_LIST | 股权质押 | TRADE_DATE, PLEDGE_RATIO |
| RPT_PUBLIC_OP_NEWPREDICT | 业绩预告 | REPORT_DATE, NOTICE_DATE, PREDICT_TYPE, PREDICT_AMT_LOWER/UPPER, PREDICT_CONTENT |
| RPT_DMSK_TS_STOCKNEW | 当日 超大单/主力 流入 + PE | SUPERDEAL_INFLOW/OUTFLOW, PRIME_INFLOW, PE_DYNAMIC（`filter=(SECURITY_CODE="...")`） |

- 每次请求之间 sleep 0.3~0.4s，并行会限频/断连。
- RPT_EXEC_SHAREHOLD（减持）这一类 reportName 不存在，别用；减持就看公告/十大股东变动。
- 龙虎榜用 MCP `astock.lhb(code, days)` 最省事（300308 近 60 天返回 `times:0`）。
- 实测返回日期：股东户数只到 2026-06-30（截止最新披露），三季报股东户数未必已更新。


## 新闻 / 公告源（2026-12-19 实测）

| 源 | URL | 覆盖 | 坑 |
|---|---|---|---|
| 东财搜索新闻 | `https://search-api-web.eastmoney.com/search/jsonp?cb=cb&param=<urlencode(JSON)>` | 约近 6 个月 / 360 条 | JSON: `{"uid":"","keyword":"康强电子","type":["cmsArticleWebOld"],"client":"web","clientType":"web","clientVersion":"curr","param":{"cmsArticleWebOld":{"searchScope":"default","sort":"time","pageIndex":1,"pageSize":30,"preTag":"","postTag":""}}}`；返回 `cb({...})` 剥壳；翻到 12 页后重复，仅 360 条 → 不能做长期新闻回测 |
| 东财公告列表 | `https://np-anotice-stock.eastmoney.com/api/security/ann?sr=-1&page_size=100&page_index=N&ann_type=A&client_source=web&stock_list=<code>` | 2009~（1400 条） | `data.list[]`：`notice_date/title/columns[0].column_name` |
| 新浪 5m | `CN_MarketData.getKLineData?symbol=&scale=5&datalen=1023` | 22 天 1023 根 | 不能拉长历史 |
| baostock 5m | `query_history_k_data_plus(frequency='5')` | 全历史（需分段，单次上限 ~6000~12288 根） | 做T回测用这个 |
