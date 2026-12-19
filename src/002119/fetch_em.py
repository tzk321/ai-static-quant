# -*- coding: utf-8 -*-
import json, time, urllib.request, urllib.parse
UA={"User-Agent":"Mozilla/5.0","Referer":"https://data.eastmoney.com/"}
BASE="https://datacenter-web.eastmoney.com/api/data/v1/get?reportName=%s&columns=ALL&filter=%s&pageNumber=1&pageSize=%d&sortColumns=%s&sortTypes=-1"
def get(rp, flt, ps=50, sc="", st="-1"):
    u=BASE%(rp, urllib.parse.quote(flt), ps, sc)
    try:
        d=urllib.request.urlopen(urllib.request.Request(u,headers=UA),timeout=20).read().decode("utf-8","ignore")
        j=json.loads(d)
        return ((j.get("result") or {}).get("data")) or []
    except Exception as e:
        print("ERR",rp,repr(e)[:80]); return []

C="002119"
out={}
out["holders"]=get("RPT_F10_EH_FREEHOLDERS","(SECURITY_CODE=\"%s\")"%C,20,"END_DATE")
time.sleep(0.4)
out["holder_num"]=get("RPT_HOLDERNUMLATEST","(SECURITY_CODE=\"%s\")"%C,5,"END_DATE")
time.sleep(0.4)
out["org"]=get("RPT_MAIN_ORGHOLD","(SECURITY_CODE=\"%s\")"%C,30,"REPORT_DATE")
time.sleep(0.4)
out["rzrq"]=get("RPTA_WEB_RZRQ_GGMX","(SCODE=\"%s\")"%C,10,"DATE")
time.sleep(0.4)
out["block"]=get("RPT_DATA_BLOCKTRADE","(SECURITY_CODE=\"%s\")"%C,15,"TRADE_DATE")
time.sleep(0.4)
out["pledge"]=get("RPT_CSDC_LIST","(SECURITY_CODE=\"%s\")"%C,5,"TRADE_DATE")
time.sleep(0.4)
out["predict"]=get("RPT_PUBLIC_OP_NEWPREDICT","(SECURITY_CODE=\"%s\")"%C,8,"NOTICE_DATE")
time.sleep(0.4)
out["jmas"]=get("RPT_DMSK_TS_STOCKNEW","(SECURITY_CODE=\"%s\")"%C,2,"")
for k,v in out.items():
    json.dump(v, open(k+".json","w"), ensure_ascii=False)
    print(k, len(v))
    if v: print("   ", json.dumps(v[0],ensure_ascii=False)[:300])
