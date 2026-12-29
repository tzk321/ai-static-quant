#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单股量化页 HTML → 白底 A4 PDF（照 CN 研报那种格式）。
用法: python3 page2pdf.py [code ...] [--out DIR]
"""
import base64, glob, io, os, re, sys, subprocess

PAGES = '/root/ai-static-quant/pages'
PRINT_CSS = """
@media print {
  @page{size:A4;margin:9mm 8mm}
  .page{display:block !important; padding:0 !important}
  body{background:#fff !important;color:#1f2933 !important;font-size:12.5px}
  html,body{overflow:visible !important}
  header{border-color:#cbd5e1 !important;padding:6px 0 8px !important}
  .wrap{max-width:100% !important;padding:0 !important}
  footer{color:#64748b !important}
  .card,.sums,.kpi,.vbox,.take,.verdict,.toc a,.stag,.tag{
    background:#fff !important;color:#1f2933 !important;border-color:#cbd5e1 !important}
  .verdict{background:#f8fafc !important}
  .v-red{border-color:#dc2626 !important} .v-yel{border-color:#d97706 !important}
  .v-grn{border-color:#16a34a !important}
  .take{background:#f8fafc !important;color:#1f2933 !important;border-left:3px solid #2f6fb3 !important}
  .take b{color:#111 !important}
  .card h3,.srow .nm,.toc a,.tag{color:#1d4ed8 !important}
  .sub,.kpi span,.vbox .k,.vbox .n,th{color:#64748b !important}
  .srow .tx,.srow{color:#1f2933 !important}
  td,th{border-color:#d5dbe3 !important}
  tr:hover{background:#fff !important}
  .up{color:#c0392b !important} .dn{color:#1d7a3e !important}
  .stag.y{color:#b91c1c !important;border-color:#dc2626 !important;background:#fff !important}
  .stag.n{color:#15803d !important;border-color:#16a34a !important;background:#fff !important}
  .stag.w{color:#b45309 !important;border-color:#d97706 !important;background:#fff !important}
  .stag.d{color:#475569 !important;border-color:#94a3b8 !important;background:#fff !important}
  .dot.r{background:#dc2626 !important}.dot.y{background:#d97706 !important}.dot.g{background:#16a34a !important}
  #pgnav, .pgnav, #pginfo, #pgprev, #pgnext, #pgidx, .pgtop{display:none !important}
  #pg_scn{display:none !important}  /* 合订版：CN 整份研报后面再出，这里不重复 */
  th,td{white-space:normal !important;word-break:break-word;font-size:11px !important}
  table{table-layout:auto !important;width:100% !important}
  .chartimg{max-height:400px;width:100%;object-fit:contain}
  .chartimg + p, .chartimg + div{margin-top:4px}
  .chartimg{max-height:640px;object-fit:contain}
  .card{overflow:visible !important}
}
"""


def _whiten(h):
    """深色底的图 → 白底：像素反转 + 色相转 180°（红绿语义保留）。"""
    from PIL import Image, ImageOps

    def rep(m):
        tag = m.group(0)
        b = re.search(r'base64,([^"]+)', tag)
        if not b:
            return tag
        try:
            im = Image.open(io.BytesIO(base64.b64decode(b.group(1)))).convert('RGB')
            if im.getpixel((1, 1))[0] < 80:
                inv = ImageOps.invert(im).convert('HSV')
                H, S, V = inv.split()
                H = H.point(lambda x: (x + 128) % 256)
                out = Image.merge('HSV', (H, S, V)).convert('RGB')
                buf = io.BytesIO()
                out.save(buf, format='PNG', optimize=True)
                return tag.replace(b.group(1), base64.b64encode(buf.getvalue()).decode())
        except Exception as e:
            print('whiten fail', e)
        return tag

    return re.sub(r'<img[^>]+>', rep, h)


def render(fn, outdir):
    code = os.path.basename(fn)[:6]
    h = open(fn, encoding='utf-8').read()
    h = _whiten(h)
    h = re.sub(r"<a href='#scn'>[^<]*</a>", '', h)  # TOC 里的 22 研报也去掉
    if '</style>' in h:
        h = h.replace('</style>', PRINT_CSS + '\n</style>', 1)
    else:
        h = h.replace('</head>', '<style>' + PRINT_CSS + '</style></head>', 1)
    tmp = '/tmp/page2pdf_%s.html' % code
    open(tmp, 'w', encoding='utf-8').write(h)
    qp = '/tmp/quant_%s.pdf' % code
    out = os.path.join(outdir, 'ai-static-quant_%s.pdf' % code)
    r = subprocess.run(['weasyprint', '-q', tmp, qp], capture_output=True, text=True)
    if r.returncode != 0:
        print(code, 'FAIL', r.stderr[-300:])
        return None
    # 合订：CN 全面研报 v2（详细叙述+图）跟在量化部分后面
    cnp = '/tmp/cnv2_%s.pdf' % code
    g = subprocess.run(['/root/ta-cn/venv/bin/python', '/root/ta-cn/gen_report_v2.py', code, '--out', cnp, '--skip-kline'],
                       cwd='/root/ta-cn', capture_output=True, text=True)
    if g.returncode == 0 and os.path.exists(cnp):
        subprocess.run(['pdfunite', qp, cnp, out], check=True)
    else:
        print(code, 'CN v2 fail, 只出量化部分:', g.stderr[-200:])
        subprocess.run(['cp', qp, out])
    return out


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    outdir = '/sdcard/Download'
    if '--out' in sys.argv:
        outdir = sys.argv[sys.argv.index('--out') + 1]
    want = [a for a in args if re.fullmatch(r'\d{6}', a)]
    files = []
    for f in sorted(glob.glob(os.path.join(PAGES, '[0-9][0-9][0-9][0-9][0-9][0-9]-*.html'))):
        if not want or os.path.basename(f)[:6] in want:
            files.append(f)
    for f in files:
        out = render(f, outdir)
        if out:
            print(os.path.basename(out), os.path.getsize(out))


if __name__ == '__main__':
    main()
