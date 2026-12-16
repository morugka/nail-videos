import numpy as np, json, subprocess, sys, os
a=np.load('metrics.npy'); t,s,m=a.T
# name, range start, range end, crop center x (0..1), crop top y (0..1)
C=[("01_nogot-do",13,19,.47,.08),("02_freza-kraj",23.5,30.5,.45,.08),("03_freza-sboku",31.5,38,.52,.08),
("04_kutikula",77.5,92,.5,.07),("05_poverhnost",130,141,.47,.08),("06_freza-bokovoj-valik",141,149,.5,.07),
("07_podgotovlennyj-nogot",152,156,.47,.08),("08_praimer",188.5,193,.5,.09),("09_blesk-posle-praimera",193.5,206,.47,.08),
("10_baza-kistju",212.5,225,.47,.08),("11_nogot-pered-tipsoj",243,246,.5,.08),("12_tipsa-primerka",246,254,.5,.09),
("13_tipsa-pod-uglom",265.5,276,.5,.08),("14_tipsa-krupno",294,299,.55,.10),("15_stilet",579.8,583,.47,.10),
("16_gotovyj-nogot",583.5,596.5,.45,.13)]
src,outdir=sys.argv[1],sys.argv[2]; os.makedirs(outdir,exist_ok=True)
W,H=2160,3840; z=1.2; cw,ch=int(W/z)//2*2,int(H/z)//2*2
log=[]
for name,a0,b0,cx,ty in C:
  L=min(4.0,b0-a0); best=None
  for st in np.arange(a0,b0-L+1e-6,0.2):
    k=(t>=st)&(t<st+L)
    sc=np.log(s[k].mean()+1)-0.03*m[k].mean()-0.02*m[k].max()+0.5*np.log(s[k].min()+1)
    if best is None or sc>best[0]: best=(sc,st)
  st=float(best[1]); x=int(min(max(cx*W-cw/2,0),W-cw))//2*2; y=int(min(ty*H,H-ch))//2*2
  vf=f"crop={cw}:{ch}:{x}:{y},scale=1080:1920:flags=lanczos,eq=contrast=1.05:saturation=1.10:gamma=1.03,unsharp=5:5:0.4,format=yuv420p"
  subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{st:.2f}","-t",f"{L:.2f}","-i",src,"-vf",vf,"-an","-r","30",
    "-c:v","libx264","-profile:v","high","-crf","16","-preset","medium","-movflags","+faststart",f"{outdir}/{name}.mp4"],check=True)
  log.append(dict(file=name+".mp4",source_start=round(st,1),duration=L)); print(name,round(st,1),L)
json.dump(log,open(f"{outdir}/clips.json","w"),indent=1,ensure_ascii=False)
