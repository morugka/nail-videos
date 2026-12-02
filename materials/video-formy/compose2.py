import json, subprocess, sys
spec = json.load(open(sys.argv[1]))
ov, out = spec["ovdir"], spec["out"]
G = "curves=master='0/0 0.25/0.23 0.5/0.5 0.75/0.78 1/1',eq=saturation=1.05:gamma=1.02,colorbalance=rs=0.015:bs=-0.015:rm=0.01:bm=-0.01"
args = ["ffmpeg", "-v", "error", "-y"]; fl = []
segs = spec["segments"]
for i, s in enumerate(segs):  # {src,start,end,speed,crop:[x,y,w,h]}
    args += ["-ss", str(s["start"]), "-t", str(s["end"]-s["start"]), "-i", s["src"]]
    x,y,w,h = s["crop"]
    fl.append(f"[{i}:v]setpts=(PTS-STARTPTS)/{s['speed']},fps=30,crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,setsar=1[s{i}]")
n = len(segs)
fl.append("".join(f"[s{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0,{G},unsharp=5:5:0.3,vignette=angle=PI/9[base0]")
total = sum((s["end"]-s["start"])/s["speed"] for s in segs)
idx = n
args += ["-loop","1","-i",f"{ov}/g.png"]; fl.append(f"[{idx}:v]format=rgba,trim=duration={total:.3f}[g]"); fl.append("[base0][g]overlay=0:0:shortest=1[v0]"); idx+=1
last="v0"; k=0
layers = [(f"{ov}/c{j+1}.png", st, en) for j,(st,en) in enumerate(spec["times"])] + [tuple(e) for e in spec.get("extra",[])]
for path, st, en in layers:
    args += ["-loop","1","-i",path]; d=en-st
    f=f"[{idx}:v]format=rgba,trim=duration={d:.3f}"
    if st>0: f+=",fade=t=in:st=0:d=0.25:alpha=1"
    if en<total-0.05: f+=f",fade=t=out:st={d-0.3:.3f}:d=0.3:alpha=1"
    f+=f",setpts=PTS-STARTPTS+{st}/TB[l{k}]"; fl.append(f)
    fl.append(f"[{last}][l{k}]overlay=0:0:eof_action=pass[w{k}]"); last=f"w{k}"; idx+=1; k+=1
fl.append(f"[{last}]format=yuv420p[v]")
args += ["-filter_complex",";".join(fl),"-map","[v]","-an","-c:v","libx264","-preset","slow","-crf","17","-profile:v","high","-r","30","-movflags","+faststart","-t",f"{total:.3f}",out]
subprocess.run(args, check=True); print("total", round(total,2))
