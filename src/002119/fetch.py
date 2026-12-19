# -*- coding: utf-8 -*-
import json, urllib.request, time

UA = {"User-Agent": "Mozilla/5.0", "Referer": "https://finance.sina.com.cn/"}

def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=20).read().decode("utf-8", "ignore")

def kline(sym, n=800):
    u = ("https://money.finance.sina.com.cn/quotes_service/api/json_v2.php/"
         "CN_MarketData.getKLineData?symbol=%s&scale=240&ma=no&datalen=%d" % (sym, n))
    return json.loads(get(u))

def mf(sym, n=600):
    u = ("https://money.finance.sina.com.cn/quotes_service/api/json_v2.php/"
         "MoneyFlow.ssl_qsfx_zjlrqs?page=1&num=%d&sort=opendate&asc=0&daima=%s" % (n, sym))
    return json.loads(get(u))

k = kline("sz002119", 800)
json.dump(k, open("k.json", "w"))
print("k", len(k), k[0]["day"], k[-1]["day"], k[-1]["close"])

peers = ["sz002185","sh600584","sz002156","sh688362","sh603005","sh688216","sh688135","sh688352",
         "sz301348","sh688409","sz002077","sz002079","sh600360","sz300373","sh600460","sz300623",
         "sh605111","sh603290","sh688187","sh512480","sz399006","sh000001"]
for p in peers:
    for attempt in range(3):
        try:
            d = kline(p, 800)
            if d and len(d) > 100:
                json.dump(d, open("k_%s.json" % p, "w")); break
        except Exception as e:
            print("retry", p, repr(e)[:50]); time.sleep(1)
    time.sleep(0.2)

m = mf("sz002119", 600)
json.dump(m, open("mf.json", "w"))
print("mf", len(m), m[0]["opendate"])
