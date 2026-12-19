import json, subprocess, time, urllib.request, base64
import websocket

SRC = "/PATH/IN.html"
OUT = "/PATH/shot"
PROF = "/tmp/chr_qqq"
subprocess.run("pkill -f 'remote-debugging-port=9346' 2>/dev/null", shell=True)
subprocess.run("rm -rf " + PROF, shell=True)
proc = subprocess.Popen(["chromium", "--headless=new", "--remote-debugging-port=9346",
    "--user-data-dir=" + PROF, "--no-sandbox", "--disable-gpu", "--disable-dev-shm-usage",
    "--hide-scrollbars", "--remote-allow-origins=*", "about:blank"],
    stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
tgt = None
for _ in range(80):
    try:
        js = json.loads(urllib.request.urlopen("http://127.0.0.1:9346/json/list", timeout=1).read())
        ps = [x for x in js if x.get("type") == "page"]
        if ps:
            tgt = ps[0]; break
    except Exception:
        pass
    time.sleep(0.25)
ws = websocket.create_connection(tgt["webSocketDebuggerUrl"], timeout=60)
mid = 0
def send(m, p=None):
    global mid; mid += 1; i = mid
    ws.send(json.dumps({"id": i, "method": m, "params": p or {}}))
    while True:
        r = json.loads(ws.recv())
        if r.get("id") == i:
            return r
def ev(x):
    return send("Runtime.evaluate", {"expression": x, "returnByValue": True}).get("result", {}).get("result", {}).get("value")
send("Runtime.enable"); send("Page.enable")
send("Emulation.setDeviceMetricsOverride", {"width": 420, "height": 900, "deviceScaleFactor": 1, "mobile": True})
send("Page.navigate", {"url": "file://" + SRC})
time.sleep(3)
print("scrollW", ev("[document.documentElement.scrollWidth, window.innerWidth]"))
print("imgs", ev("Array.from(document.images).map(a=>[a.naturalWidth,a.clientWidth,a.alt])"))
print("tables", ev("Array.from(document.querySelectorAll('table')).map(t=>[t.scrollWidth,t.parentElement.clientWidth])"))
h = ev("document.body.scrollHeight")
print("height", h)
for i, y in enumerate([0, 850, 1700, 3400, 5100]):
    send("Runtime.evaluate", {"expression": "window.scrollTo(0,%d)" % y})
    time.sleep(0.5)
    r = send("Page.captureScreenshot", {"format": "png"})
    open(OUT + "_%d.png" % i, "wb").write(base64.b64decode(r["result"]["data"]))
proc.kill()
print("ok")
