# -*- coding: utf-8 -*-
import json, urllib.request, time
UA = {"User-Agent": "Mozilla/5.0", "Referer": "https://finance.sina.com.cn/"}
def get(u, t=20):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=t).read().decode("utf-8", "ignore")
def kline(sym, n=800):
    return json.loads(get("https://money.finance.sina.com.cn/quotes_service/api/json_v2.php/CN_MarketData.getKLineData?symbol=%s&scale=240&ma=no&datalen=%d" % (sym, n)))
def mf(sym, n=600):
    return json.loads(get("https://money.finance.sina.com.cn/quotes_service/api/json_v2.php/MoneyFlow.ssl_qsfx_zjlrqs?page=1&num=%d&sort=opendate&asc=0&daima=%s" % (n, sym)))
k = kline("sz000586", 800); json.dump(k, open("k.json", "w")); print("k", len(k), k[0]["day"], k[-1]["day"], k[-1]["close"])
peers = ["sz300308","sz300502","sz300394","sh600487","sh600522","sz002281","sh600498","sz002313","sh603236","sz002396",
         "sz002017","sz002104","sh600198","sh600776","sz300597","sz300322","sz002547","sh688107","sh515880","sz399006","sh000001"]
for p in peers:
    for a in range(3):
        try:
            d = kline(p, 800)
            if d and len(d) > 100:
                json.dump(d, open("k_%s.json" % p, "w")); break
        except Exception as e:
            print("retry", p, repr(e)[:40]); time.sleep(1)
    time.sleep(0.15)
m = mf("sz000586", 600); json.dump(m, open("mf.json", "w")); print("mf", len(m), m[0]["opendate"], m[-1]["opendate"])
