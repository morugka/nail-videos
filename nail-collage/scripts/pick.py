import numpy as np, json
a=np.load('metrics.npy'); t,s,m=a.T
cands=[("before",13,18.5),("cone",23.5,30),("drill_side",31.5,37.5),("cuticle",77.5,91.5),("surface",130,140),
 ("prepped",152,155.8),("primer",188.5,193),("shine",197.5,205),("base",212.5,222.5),("tip_on",246,253),
 ("tip_fit",265.5,275),("tip_close",286,290),("lamp",573,579.5),("stiletto",579.8,583),("final",587.5,596.5)]
L=2.4; out=[]
for name,a0,b0 in cands:
  best=None
  for st in np.arange(a0,b0-L+1e-6,0.2):
    k=(t>=st)&(t<st+L)
    sc=np.log(s[k].mean()+1)-0.03*m[k].mean()-0.02*m[k].max()+0.5*np.log(s[k].min()+1)
    if best is None or sc>best[0]: best=(sc,st)
  st=round(float(best[1]),1); out.append((name,st,L)); print(name,st,round(best[0],2))
json.dump(out,open('clips.json','w'))
