import json, subprocess, sys
clips=json.load(open('clips.json'))
clips=[(n,(0.0+st if n!='final' else 589.6),(L if n!='final' else 3.6)) for n,st,L in clips]
clips=[(n,(580.0 if n=='stiletto' else st),L) for n,st,L in clips]
src=sys.argv[1]; X=0.25
args=["ffmpeg","-v","error","-y"]
for n,st,L in clips: args+=["-ss",f"{st:.2f}","-t",f"{L:.2f}","-i",src]
f=[]
for i,_ in enumerate(clips):
  f.append(f"[{i}:v]scale=1080:1920:flags=lanczos,fps=30,eq=contrast=1.05:saturation=1.10:gamma=1.03,unsharp=5:5:0.4,setpts=PTS-STARTPTS,format=yuv420p[v{i}]")
cur="v0"; off=clips[0][2]-X
for i in range(1,len(clips)):
  f.append(f"[{cur}][v{i}]xfade=transition=fade:duration={X}:offset={off:.3f}[x{i}]"); cur=f"x{i}"; off+=clips[i][2]-X
total=off+X
f.append(f"[{cur}]fade=t=in:st=0:d=0.4,fade=t=out:st={total-0.6:.3f}:d=0.6[out]")
args+=["-filter_complex",";".join(f),"-map","[out]","-an","-c:v","libx264","-profile:v","high","-level","4.1","-crf","18","-preset","medium","-pix_fmt","yuv420p","-movflags","+faststart",sys.argv[2]]
print("total",round(total,2)); subprocess.run(args,check=True)
