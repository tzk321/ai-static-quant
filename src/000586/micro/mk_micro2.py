# -*- coding: utf-8 -*-
import json
M=json.load(open('micro.json',encoding='utf-8'))
z=json.load(open('zt.json',encoding='utf-8')); zp=z['data']['pool']
c=json.load(open('core.json',encoding='utf-8'))
buy=json.load(open('lhb_buy.json',encoding='utf-8'))['result']['data']
sell=json.load(open('lhb_sell.json',encoding='utf-8'))['result']['data']
stt=json.load(open('seat_stats.json',encoding='utf-8'))
self_=[x for x in zp if x['c']=='000586'][0]
same=[x for x in zp if x['hybk']=='通信设备']
out=dict(
 layers=M['layers'], temp18=M['temp18'], temp17=M['temp17'], temp38=M['temp38'], hist=M['hist'],
 boards=[b['BOARD_NAME'] for b in c['ssbk']][:26],
 zt18=dict(tot=z['data']['tc'], mx=3,
           same=[dict(c=x['c'],n=x['n'],lbc=x['lbc'],fbt=x['fbt'],lbt=x['lbt'],zbc=x['zbc'],fund=round(x['fund']/1e4)) for x in same],
           self=dict(fbt=self_['fbt'],lbt=self_['lbt'],zbc=self_['zbc'],fund=round(self_['fund']/1e4),hs=round(self_['hs'],1),ltsz=round(self_['ltsz']/1e8,2))),
 buy=[dict(n=x['OPERATEDEPT_NAME'][:22],buy=round(x['BUY']/1e4),sell=round(x['SELL']/1e4),net=round(x['NET']/1e4),p=x.get('RISE_PROBABILITY_3DAY')) for x in buy],
 sell=[dict(n=x['OPERATEDEPT_NAME'][:22],buy=round(x['BUY']/1e4),sell=round(x['SELL']/1e4),net=round(x['NET']/1e4),p=x.get('RISE_PROBABILITY_3DAY')) for x in sell],
 seat=stt)
json.dump(out,open('micro2.json','w'),ensure_ascii=False)
print('ok', len(out['buy']), json.dumps(out['zt18']['self'],ensure_ascii=False))
