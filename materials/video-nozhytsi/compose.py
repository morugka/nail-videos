# usage: python3 compose.py spec.json
import json, subprocess, sys
spec = json.load(open(sys.argv[1]))
src, ov, out = spec["src"], spec["ovdir"], spec["out"]
G = "curves=master='0/0 0.25/0.23 0.5/0.5 0.75/0.78 1/1',eq=saturation=1.05:gamma=1.02,colorbalance=rs=0.015:bs=-0.015:rm=0.01:bm=-0.01"
cx, cy = spec.get("crop", [380, 768])
args = ["ffmpeg", "-v", "error", "-y"]
fl = []
for i, s in enumerate(spec["segments"]):  # [start, end, speed]
    args += ["-ss", str(s[0]), "-t", str(s[1]-s[0]), "-i", src]
    fl.append(f"[{i}:v]setpts=(PTS-STARTPTS)/{s[2]},fps=30,crop=648:1152:{cx}:{cy},scale=1080:1920:flags=lanczos,setsar=1[s{i}]")
n = len(spec["segments"])
fl.append("".join(f"[s{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=0,{G},unsharp=5:5:0.4,vignette=angle=PI/9[base0]")
total = sum((s[1]-s[0])/s[2] for s in spec["segments"])
args += ["-loop", "1", "-i", f"{ov}/g.png"]
fl.append(f"[{n}:v]format=rgba,trim=duration={total:.3f}[g]")
fl.append("[base0][g]overlay=0:0:shortest=1[v0]")
last = "v0"
for k, (st, en) in enumerate(spec["times"]):
    idx = n + 1 + k
    args += ["-loop", "1", "-i", f"{ov}/c{k+1}.png"]
    d = en - st
    f = f"[{idx}:v]format=rgba,trim=duration={d:.3f}"
    if st > 0: f += ",fade=t=in:st=0:d=0.25:alpha=1"
    if en < total - 0.05: f += f",fade=t=out:st={d-0.3:.3f}:d=0.3:alpha=1"
    f += f",setpts=PTS-STARTPTS+{st}/TB[c{k}]"
    fl.append(f)
    fl.append(f"[{last}][c{k}]overlay=0:0:eof_action=pass[v{k+1}]"); last = f"v{k+1}"
fl.append(f"[{last}]format=yuv420p[v]")
args += ["-filter_complex", ";".join(fl), "-map", "[v]", "-an", "-c:v", "libx264", "-preset", "slow", "-crf", "17",
         "-profile:v", "high", "-r", "30", "-movflags", "+faststart", "-t", f"{total:.3f}", out]
subprocess.run(args, check=True)
print("total", round(total, 2))
