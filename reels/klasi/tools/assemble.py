import os
# Concatenate the chosen clips (hard cuts, 15ms audio fades at each joint) and do the final encode.
import json, subprocess, sys
out=sys.argv[1]; O=json.load(open(sys.argv[2] if len(sys.argv)>2 else 'tools/order.json'))
inp=[];fl=[]
for i,c in enumerate(O):
    inp+=["-i",f"clips/{c}.mp4"]
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"clips/{c}.mp4"],capture_output=True,text=True).stdout)
    fl.append(f"[{i}:a]afade=t=in:d=0.015,afade=t=out:st={d-0.015:.3f}:d=0.015[a{i}]")
fl.append("".join(f"[{i}:v][a{i}]" for i in range(len(O)))+f"concat=n={len(O)}:v=1:a=1[v][ac]")
fl.append("[ac]highpass=f=55,equalizer=f=100:t=q:w=1.2:g=3,acompressor=threshold=0.08:ratio=3:attack=2:release=80:makeup=2,loudnorm=I=-14:TP=-1.0:LRA=11[a]")
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y",*inp,"-filter_complex",";".join(fl),"-map","[v]","-map","[a]",
  "-c:v","libx264","-preset","slow","-b:v",os.environ.get("VBR","4000k"),"-maxrate","12000k","-bufsize","16000k","-pix_fmt","yuv420p","-r","30",
  "-c:a","aac","-b:a","192k","-ar","48000","-movflags","+faststart",out],check=True)
print(out)
