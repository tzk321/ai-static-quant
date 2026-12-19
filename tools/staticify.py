import json, subprocess, time, urllib.request, os, sys, re
import websocket

# 用法: python3 staticify.py in.html out.html
SRC, DST = sys.argv[1], sys.argv[2]
PROF="/tmp/chr_stat"
subprocess.run("pkill -f 'remote-debugging-port=9340' 2>/dev/null", shell=True)
subprocess.run("rm -rf "+PROF, shell=True)
proc=subprocess.Popen(["chromium","--headless=new","--remote-debugging-port=9340","--user-data-dir="+PROF,"--no-sandbox","--disable-gpu","--disable-dev-shm-usage","--hide-scrollbars","--remote-allow-origins=*","about:blank"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
tgt=None
for _ in range(80):
    try:
        js=json.loads(urllib.request.urlopen("http://127.0.0.1:9340/json/list",timeout=1).read())
        ps=[x for x in js if x.get("type")=="page"]
        if ps: tgt=ps[0]; break
    except Exception: pass
    time.sleep(0.25)
ws=websocket.create_connection(tgt["webSocketDebuggerUrl"],timeout=60); mid=0
def send(m,p=None):
    global mid; mid+=1; i=mid
    ws.send(json.dumps({"id":i,"method":m,"params":p or {}}))
    while True:
        r=json.loads(ws.recv())
        if r.get("id")==i: return r
def ev(x):
    r=send("Runtime.evaluate",{"expression":x,"returnByValue":True})
    return r.get("result",{}).get("result",{}).get("value")
send("Runtime.enable"); send("Page.enable")
send("Emulation.setDeviceMetricsOverride",{"width":1200,"height":1000,"deviceScaleFactor":2,"mobile":False})
send("Page.navigate",{"url":"file://"+SRC})
time.sleep(5)
ids=ev("Array.from(document.querySelectorAll('.chart,.chart2')).map(e=>e.id)")
print("charts:", ids)
imgs={}
for cid in ids:
    d=ev("(function(){var el=document.getElementById('%s');var c=echarts.getInstanceByDom(el);return c?c.getDataURL({type:'png',pixelRatio:2,backgroundColor:'#151b24'}):null})()" % cid)
    if d: imgs[cid]=d
print("got", len(imgs), "imgs, total b64", sum(len(v) for v in imgs.values()))
proc.kill()

h=open(SRC,encoding="utf-8").read()
# 删掉所有 <script>...</script>
import re as _re
h = _re.sub(r"<script>.*?</script>", "", h, flags=_re.S)
parts = [h]
def repl(m):
    cid=m.group(1)
    return '<img class="chartimg" src="%s" alt="%s">' % (imgs.get(cid, ""), cid)
# chart divs: <div class="chart" id="chMain"></div>
head2 = re.sub(r'<div class=["\']chart2?["\'] id=["\']([A-Za-z0-9_]+)["\']></div>', repl, parts[0])
out = head2 + "<style>.chartimg{width:100%;height:auto;display:block;border-radius:8px}</style>\n</body></html>\n"
open(DST,"w",encoding="utf-8").write(out)
print("wrote", DST, len(out))
