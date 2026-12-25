#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单股量化页（22 块那套）接 TradingAgents-CN 研报：
在每页塞一块「22 · TradingAgents-CN 全面分析（AI 研报）」（603288 的 §21 被可追验证占了，所以统一排 22）——
观点/信心/风险/门禁结果 + 一句话 + 多空依据 + 交易计划 + 主要风险点。

数据源：ta-cn Mongo `tradingagents.analysis_reports` 最新一篇（cn_gate.latest）。
用法：python3 cn_block.py [code ...]（不给 code = 全部 pages/<6位代码>-*.html）
可重复跑（<!--CNBLOCK--> 包住，旧块会替换；IDS/LBL/toc 只加一次）。
"""
import glob, html as H, json, os, re, sys

sys.path.insert(0, '/root/amcp/sim')
import cn_gate  # noqa: E402

PAGES = '/root/ai-static-quant/pages'
SB, EB = '<!--CNBLOCK-START-->', '<!--CNBLOCK-END-->'
SID = 'scn'
LABEL = '22 · TradingAgents-CN 全面分析（AI 研报）'


def _md(s):
    s = H.escape(s or '')
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'^#{2,4}\s*(.+)$', r"<div class='sub' style='margin-top:8px;color:#93c5fd'><b>\1</b></div>", s, flags=re.M)
    return s.replace('\n', '<br>')


def _short(s, n=220):
    s = (s or '').replace('\n', ' ').strip()
    return s if len(s) <= n else s[:n] + '…'


def build(code):
    v = cn_gate.verdict(code)
    if v.get('view') is None:
        return ("<div class='page' id='pg_%s' data-sid='%s'><section class='card' id='%s'>"
                "<h2>%s</h2><div class='take'>这只还没跑 CN 研判。<code>python3 /root/ta-cn/run_full.py %s</code> "
                "或等 cn_sweep 补（cn_gate → 无CN研报，x-ai 门禁会拒买）。</div></section></div>"
                % (SID, SID, SID, LABEL, code))
    d = cn_gate.latest(code) or {}
    reps = d.get('reports') or {}
    # created_at 是 UTC naive → +8 显示
    ct = str(d.get('created_at') or '')[:16]
    try:
        from datetime import datetime, timedelta
        dt = datetime.strptime(str(d.get('created_at'))[:19], '%Y-%m-%d %H:%M:%S') + timedelta(hours=8)
        ct = dt.strftime('%Y-%m-%d %H:%M')
    except Exception:
        pass
    gate = ('<b class="dn">放行</b>' if v.get('allow') else
            '<b class="up">拒：%s</b>' % H.escape(v.get('note') or ''))
    risk_d = {}
    ra = reps.get('risk_assessment') or ''
    try:
        if isinstance(ra, str) and ra.strip().startswith('{'):
            risk_d = json.loads(ra)
    except Exception:
        pass
    krs = risk_d.get('key_risks') or []
    kr_html = ''.join('<li>%s</li>' % H.escape(_short(x, 150)) for x in krs[:5])

    h = ["<div class='page' id='pg_scn' data-sid='scn'><section class='card' id='scn'>",
         '<h2>%s</h2>' % LABEL,
         "<div class='sub'>%s · 生成 %s（UTC+8）· 6 分析师 + 多空辩论 + 3 风险官 · 数据源 ta-cn · 门禁：%s</div>"
         % (H.escape(str(d.get('analysis_id') or '')), H.escape(ct), gate),
         "<table><thead><tr><th>观点</th><th>信心</th><th>风险</th><th>风险分</th><th>cn_gate</th></tr></thead><tbody>",
         "<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr></tbody></table>"
         % (H.escape(str(v.get('view'))), H.escape(str(v.get('confidence'))),
            H.escape(str(v.get('risk_level'))), H.escape(str(v.get('risk_score'))),
            '放行' if v.get('allow') else H.escape(v.get('note') or '拒')),
         "<div class='take'><b>一句话：</b>%s</div>" % H.escape(_short(d.get('summary'), 400)),
         "<h3>多空研究结论</h3><div style='font-size:12.5px'>%s</div>" % _md(_short(reps.get('research_team_decision'), 1800)),
         "<h3>交易计划</h3><div style='font-size:12.5px'>%s</div>" % _md(_short(reps.get('trader_investment_plan'), 900)),
         ]
    if kr_html:
        h.append("<h3>主要风险点</h3><ul style='font-size:12.5px'>%s</ul>" % kr_html)
    h.append("<div class='sub'>完整版 PDF：/sdcard/Download/%s_CN全面分析_*.pdf（run_full.py 产出，默认带图 v2 另出 *_研报v2_*.pdf）</div>" % code)
    h.append("</section></div>")
    return ''.join(h)


def inject(fn, code):
    h = open(fn, encoding='utf-8').read()
    if SB in h:
        h = re.sub(re.escape(SB) + r'.*?' + re.escape(EB), '', h, flags=re.S)
    blk = SB + build(code) + EB
    i = h.find('<footer')
    if i < 0:
        raise SystemExit('no <footer in ' + fn)
    h = h[:i] + blk + h[i:]
    m = re.search(r'var IDS=(\[.*?\]), LBL=(\{.*?\});', h)
    if m:
        ids = json.loads(m.group(1)); lbl = json.loads(m.group(2))
        if SID not in ids or lbl.get(SID) != LABEL:
            if SID not in ids:
                ids.append(SID)
            lbl[SID] = LABEL
            h = (h[:m.start()] + 'var IDS=' + json.dumps(ids, ensure_ascii=False)
                 + ', LBL=' + json.dumps(lbl, ensure_ascii=False) + ';' + h[m.end():])
    elif 'pager' not in h:
        pass  # 普通长页（没翻书页）——直接插 section 就行
    else:
        raise SystemExit('pager page but no IDS/LBL: ' + fn)
    if "<a href='#scn'>" in h:
        h = re.sub(r"<a href='#scn'>[^<]*</a>", "<a href='#scn'>22 研报</a>", h)
    else:
        m2 = re.search(r"(<div class='toc'>.*?)(</div>)", h, re.S)
        if m2:
            h = h[:m2.end(1)] + "<a href='#scn'>22 研报</a>" + h[m2.end(1):]
    open(fn, 'w', encoding='utf-8').write(h)
    return len(blk)


def main():
    want = [a for a in sys.argv[1:] if re.fullmatch(r'\d{6}', a)]
    files = []
    for f in sorted(glob.glob(os.path.join(PAGES, '[0-9][0-9][0-9][0-9][0-9][0-9]-*.html'))):
        c = os.path.basename(f)[:6]
        if not want or c in want:
            files.append((c, f))
    for c, f in files:
        n = inject(f, c)
        print('%s %s +%dB' % (c, os.path.basename(f), n))


if __name__ == '__main__':
    main()
