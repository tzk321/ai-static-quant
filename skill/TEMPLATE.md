# TEMPLATE — mk_ *.py / HTML 骨架

复制到 `/root/tmp/<主题>/mk_<主题>.py`，改数据路径与数字。

## 1. mk 脚本头部

```python
# -*- coding: utf-8 -*-
import json, time, html

D = json.load(open("/root/quant/<主题>.json", encoding="utf-8"))
ECH = open("/root/amcp/sim/echarts.min.js", encoding="utf-8").read()
def esc(s): return html.escape(str(s))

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
.kpis{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:10px;margin-bottom:16px}
.kpi{background:#151b24;border:1px solid #1f2937;border-radius:10px;padding:10px 14px}
.kpi b{display:block;font-size:19px}
.kpi span{color:#7d8aa0;font-size:12px}
.up{color:#f05252}.dn{color:#22c55e}
.card{background:#151b24;border:1px solid #1f2937;border-radius:12px;padding:14px;margin-bottom:18px;overflow-x:auto}
.card h2{margin:0 0 8px;font-size:16px}
.card h3{margin:14px 0 6px;font-size:13px;color:#93c5fd}
.take{background:#121a24;border-left:3px solid #93c5fd;border-radius:8px;padding:10px 12px;margin:8px 0 10px;font-size:13px;color:#c7d2e0}
.take b{color:#fff}
.verdict{margin:14px 0 6px;border-radius:14px;border:1px solid #7f1d1d;background:linear-gradient(135deg,#1a1418,#151b24);padding:14px 16px}
.verdict .row{display:flex;flex-wrap:wrap;gap:10px}
.vbox{flex:1 1 200px;min-width:160px;border-radius:10px;padding:10px 12px;border:1px solid #1f2937;background:#121821}
.vbox .k{font-size:11px;color:#7d8aa0}
.vbox .v{font-size:20px;font-weight:700;margin-top:2px}
.vbox .n{font-size:11.5px;color:#8b98ad;margin-top:3px;line-height:1.5}
.v-red{border-color:#7f1d1d;background:linear-gradient(180deg,#2a1416,#121821)}
.v-yel{border-color:#a16207;background:linear-gradient(180deg,#2a2110,#121821)}
.v-grn{border-color:#166534;background:linear-gradient(180deg,#0f2418,#121821)}
.dot{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:6px;vertical-align:1px}
.dot.r{background:#f05252}.dot.y{background:#fbbf24}.dot.g{background:#22c55e}
.chart{width:100%;height:460px}
.chart2{width:100%;height:340px}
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
```

## 2. JS：图统一写法

```python
JS = r"""
const D = __DATA__;
const C=(id)=>{const el=document.getElementById(id);if(!el||!window.echarts)return null;return echarts.init(el,null,{renderer:'canvas'})};
const RO=(c)=>window.addEventListener('resize',()=>c.resize());

(function(){const c=C('chMain');if(!c)return;
c.setOption({animation:false,backgroundColor:'transparent',
 tooltip:{trigger:'axis',backgroundColor:'#1e293b',borderColor:'#334155',textStyle:{color:'#e2e8f0',fontSize:11}},
 grid:{left:52,right:12,top:30,bottom:40},
 xAxis:{type:'category',data:D.dates,axisLabel:{color:'#7d8aa0',fontSize:10},axisLine:{lineStyle:{color:'#334155'}},axisTick:{show:false}},
 yAxis:{scale:true,axisLabel:{color:'#7d8aa0',fontSize:10},splitLine:{lineStyle:{color:'#1f2937'}}},
 series:[{name:'收盘',type:'line',data:D.close,symbol:'none',lineStyle:{width:1.6,color:'#f472b6'}}]});
RO(c)})();
"""
```

写文件结尾：

```python
body.append("<footer>仅供自用研究，不构成投资建议 · 生成 2026-12-18 · 数据：<源></footer></div>")
doc = ("<!DOCTYPE html><html lang='zh-CN'><head><meta charset='utf-8'>"
       "<meta name='viewport' content='width=device-width,initial-scale=1'>"
       f"<title><标题></title><style>{CSS}</style></head><body>"
       + "\n".join(body)
       + f"<script>{ECH}</script><script>{JS.replace('__DATA__', json.dumps(D, ensure_ascii=False, separators=(',',':')))}</script></body></html>")
open("/root/tmp/<dir>/<主题>.html","w",encoding="utf-8").write(doc)
print("wrote", len(doc))
```

## 3. 页面结构（按顺序）

1. `<header>` h1 + 副标题（数据区间 / 根数 / 数据源 / 生成时间）
2. `<div class='wrap'>` 开始
3. `<section class='verdict'>` 阶段结论 4 格（信号 / 开盘 / 方向 / 动作）+ 一排灯
4. `<div class='toc'>` 锚点导航
5. `<div class='kpis'>` 4~6 张 KPI
6. 每节 `<section class='card' id='sN'><h2>N · 标题</h2>`：take → 表 → `<div class="chart" id="chX"></div>` → `.sub` 脚注
7. 最后 `</section>` + footer

## 4. 发布命令

```sh
cd /root/tmp/<dir>
python3 mk_<主题>.py
python3 scripts/staticify.py /root/tmp/<dir>/<主题>.html /root/tmp/<dir>/<主题>-st.html
cp /root/tmp/<dir>/<主题>-st.html /sdcard/Download/<中文名>.html
python3 -c "s=open('/sdcard/Download/<中文名>.html',encoding='utf-8').read();print(len(s), s.count('<script'), s.count('class=\"chartimg\"'))"
```
