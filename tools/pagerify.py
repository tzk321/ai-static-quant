# -*- coding: utf-8 -*-
"""pagerify.py SRC OUT  —— 长的单页（staticify 后 st.html）→ 翻书页（一块一屏，上一页/下一页/目录/左右滑/键盘）
所有 section 扁平排列的长页通用。"""
import re, sys, json

src, out = sys.argv[1], sys.argv[2]
h = open(src, encoding='utf-8').read()

w0 = h.find("<div class='wrap'>")
if w0 < 0:
    w0 = h.find('<div class="wrap">')
f0 = h.find('<footer', w0)
if w0 < 0 or f0 < 0:
    raise SystemExit('no wrap/footer')
head, inner, foot = h[:w0], h[w0:f0], h[f0:]
# header 只放第一页；footer 只放最后一页
hm = re.search(r"<header>.*?</header>", inner, re.S)
hd = ''
if hm:
    hd = hm.group(0)
    inner = inner.replace(hd, '', 1)
pre = re.match(r"<div class=['\"]wrap['\"]>", inner).group(0)
rest = inner[len(pre):].strip()
if rest.endswith('</div>'):
    rest = rest[:-6].rstrip()

# kpis 行（不在 section 里）→ 挂到 s1 页顶部
kstart = rest.find("<div class='kpis'>")
ktext = ''
if kstart >= 0:
    nxt = rest.find("<section", kstart)
    ktext = rest[kstart:nxt].strip()
    rest = rest[:kstart] + rest[nxt:]

parts = []
for m in re.finditer(r"<section\b.*?</section>|<div class=['\"]toc['\"]>.*?</div>", rest, re.S):
    b = m.group(0)
    sm = re.match(r"<section[^>]*\bid=['\"]([A-Za-z0-9_]+)['\"]", b)
    if sm:
        sid = sm.group(1)
        parts.append([sid, b, None])
    elif b.startswith("<div class='toc'") or b.startswith('<div class="toc"'):
        parts.append(['toc', b, None])
if ''.join(x[1] for x in parts).replace('\n', '') != rest.replace('\n', ''):
    raise SystemExit('sections not flat')

ids = [x[0] for x in parts]
label = {}
for sid, b0, _ in parts:
    b = b0
    if sid == 'verdict':
        label[sid] = '① 阶段结论'
    elif sid == 'sums':
        label[sid] = '② 结论索引'
    elif sid == 'toc':
        label[sid] = '③ 目录'
    else:
        h2 = re.search(r'<h2[^>]*>(.*?)</h2>', b, re.S)
        t = re.sub(r'<[^>]+>', '', h2.group(1)).strip() if h2 else sid
        label[sid] = re.sub(r'\s+', ' ', t)

pg_html = "\n".join(f"<div class='page' id='pg_{x[0]}' data-sid='{x[0]}'>{(hd if x[0]=='verdict' else '') + (x[2] if x[2] else x[1])}</div>" for x in parts)

topbar = ("<div class='pgtop' id='pgtop'><span id='pgtitle'>000586 汇源通信 · 单股量化</span>"
          "<a class='pgidx' id='pgidx' href='#pg_sums'>目录</a></div>")
nav = ("<div class='pgnav' id='pgnav'>"
       "<button type='button' id='pgprev'>‹ 上一页</button>"
       "<div class='pginfo' id='pginfo'></div>"
       "<button type='button' id='pgnext'>下一页 ›</button></div>")

CSS2 = """
<style>
body{padding-bottom:92px}
.pgtop{position:sticky;top:0;z-index:60;display:flex;align-items:center;justify-content:space-between;gap:8px;padding:7px 12px;background:rgba(14,17,22,.95);backdrop-filter:blur(6px);border-bottom:1px solid #1c2430}
.pgtop span{font-size:12.5px;color:#93c5fd;font-weight:600;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.pgidx{flex:0 0 auto;font-size:12px;color:#0e1116;background:#93c5fd;padding:4px 10px;border-radius:7px;text-decoration:none;font-weight:700}
.page{display:none;padding:0 10px 8px}
.page.on{display:block;animation:pgf .16s ease}
@keyframes pgf{from{opacity:.4}to{opacity:1}}
.pgnav{position:fixed;left:0;right:0;bottom:0;z-index:70;display:flex;align-items:center;gap:8px;padding:8px 10px calc(8px + env(safe-area-inset-bottom));background:rgba(14,17,22,.97);border-top:1px solid #1c2430}
.pgnav button{flex:0 0 auto;background:#1b2430;color:#dbe3ee;border:1px solid #2a3544;border-radius:10px;font-size:14px;font-weight:700;padding:11px 14px;min-width:88px}
.pgnav button:active{background:#243044}
.pgnav button:disabled{opacity:.32}
.pginfo{flex:1;min-width:0;text-align:center;font-size:12px;color:#8b98ab;line-height:1.35}
.pginfo b{display:block;color:#e2e8f0;font-size:13px;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.srow{cursor:pointer}
.toc a{display:inline-block}
</style>
"""

JS2 = """
<script>
(function(){
  var IDS=__IDS__, LBL=__LBL__;
  var pages=[].slice.call(document.querySelectorAll('.page'));
  var cur=0, info=document.getElementById('pginfo'), prev=document.getElementById('pgprev'), next=document.getElementById('pgnext');
  function show(i, push){
    i=Math.max(0,Math.min(pages.length-1,i));
    if(pages[cur]) pages[cur].classList.remove('on');
    cur=i; pages[cur].classList.add('on');
    info.innerHTML='<b>'+LBL[IDS[cur]]+'</b>'+(cur+1)+' / '+pages.length;
    prev.disabled=(cur===0); next.disabled=(cur===pages.length-1);
    try{ window.scrollTo(0,0); }catch(e){}
    if(push){ try{ history.replaceState(null,'','#pg_'+IDS[cur]); }catch(e){} }
  }
  function bySid(sid){ for(var k=0;k<IDS.length;k++) if(IDS[k]===sid) return k; return -1; }
  prev.onclick=function(){ show(cur-1,true); };
  next.onclick=function(){ show(cur+1,true); };
  document.addEventListener('click', function(e){
    var t=e.target, a=t&&t.closest?t.closest('a[href^="#"]'):null;
    if(!a) return;
    var h=a.getAttribute('href')||''; var sid=h.replace(/^#(pg_)?/,'');
    var k=bySid(sid);
    if(k>=0){ e.preventDefault(); show(k,true); }
  });
  var idx=document.getElementById('pgidx');
  if(idx) idx.onclick=function(e){ var k=bySid('sums'); if(k>=0){ e.preventDefault(); show(k,true);} };
  var sx=0, sy=0, st=0;
  document.addEventListener('touchstart', function(e){ if(e.touches.length!==1) return; sx=e.touches[0].clientX; sy=e.touches[0].clientY; st=Date.now(); }, {passive:true});
  document.addEventListener('touchend', function(e){
    if(!e.changedTouches.length) return;
    var dx=e.changedTouches[0].clientX-sx, dy=e.changedTouches[0].clientY-sy;
    if(Date.now()-st>600) return;
    if(Math.abs(dx)<70 || Math.abs(dx)<Math.abs(dy)*1.6) return;
    if(dx<0) show(cur+1,true); else show(cur-1,true);
  }, {passive:true});
  document.addEventListener('keydown', function(e){
    if(e.key==='ArrowRight') show(cur+1,true);
    if(e.key==='ArrowLeft') show(cur-1,true);
  });
  window.__pgShow=show; window.__pgCur=function(){return cur};
  var h0=(location.hash||'').replace(/^#(pg_)?/,''); var k0=bySid(h0);
  show(k0>=0?k0:0,false);
})();
</script>
"""

js = JS2.replace('__IDS__', json.dumps(ids, ensure_ascii=False)).replace('__LBL__', json.dumps(label, ensure_ascii=False))
doc = head + "<div class='wrap'>" + pg_html + "</div>" + foot
doc = doc.replace('</head>', CSS2 + '</head>', 1)
doc = doc.replace('<body>', '<body>' + topbar, 1)
i = doc.rfind('</body>')
doc = doc[:i] + nav + js + doc[i:]
open(out, 'w', encoding='utf-8').write(doc)
print('pagerify ok', len(doc), 'pages', len(ids), ids)
