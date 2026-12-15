"""Concat cine/ clips + layered sub-impact on every hit + hard cut to black ending.
usage: python3 cine_assemble.py out.mp4 order.json"""
import json, subprocess, sys, wave, numpy as np
out=sys.argv[1]; O=json.load(open(sys.argv[2])); M=json.load(open('cine/hits.json'))
SR=48000; TAIL=0.7
dur=[float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"cine/{c}.mp4"],capture_output=True,text=True).stdout) for c in O]
total=sum(dur)+TAIL; trk=np.zeros(int(total*SR)+SR)
def thump(g,big=False):
    L=int(SR*(0.9 if big else 0.25)); t=np.arange(L)/SR
    f=45+55*np.exp(-t/0.03); ph=2*np.pi*np.cumsum(f)/SR
    body=np.sin(ph)*np.exp(-t/(0.35 if big else 0.085))
    click=np.random.default_rng(1).standard_normal(L)*np.exp(-t/0.004)*0.25
    return g*(body+click)
off=0; hits=[]
for c,d in zip(O,dur):
    for th,pw in zip(M[c]['t'],M[c]['p']): hits.append((off+th,pw))
    off+=d
for k,(t0,pw) in enumerate(hits):
    big=(k==len(hits)-1); g=(0.9 if big else 0.30+0.35*float(np.clip(pw/14,0,1)))
    s=thump(g,big); i=int(t0*SR); trk[i:i+len(s)]+=s[:len(trk)-i]
trk=np.clip(trk,-1,1); w=wave.open('cine/thump.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((trk*32000).astype(np.int16).tobytes()); w.close()
inp=[];fl=[]
for i,c in enumerate(O):
    inp+=["-i",f"cine/{c}.mp4"]
    fl.append(f"[{i}:a]aresample=48000,afade=t=in:d=0.012,afade=t=out:st={dur[i]-0.012:.3f}:d=0.012[a{i}]")
n=len(O); inp+=["-i","cine/thump.wav"]
fl.append("".join(f"[{i}:v][a{i}]" for i in range(n))+f"concat=n={n}:v=1:a=1[vc][ac]")
last=hits[-1][0]
fl.append(f"[vc]trim=0:{last+0.04:.3f},setpts=PTS-STARTPTS,tpad=stop_mode=add:stop_duration={TAIL}:color=black[v]")
fl.append(f"[ac]atrim=0:{last+0.04:.3f},asetpts=PTS-STARTPTS,afade=t=out:st={last:.3f}:d=0.04,apad=pad_dur={TAIL},"
          "highpass=f=60,equalizer=f=2500:t=q:w=1:g=2,acompressor=threshold=0.1:ratio=3:attack=2:release=80:makeup=2[ab]")
fl.append(f"[{n}:a]aformat=channel_layouts=mono,atrim=0:{last+0.04+TAIL:.3f},lowpass=f=180[th]")
fl.append("[ab][th]amix=inputs=2:weights='1 0.85':normalize=0,alimiter=limit=0.95,loudnorm=I=-13:TP=-1.0:LRA=11[a]")
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y",*inp,"-filter_complex",";".join(fl),"-map","[v]","-map","[a]",
  "-c:v","libx264","-preset","slow","-b:v","9000k","-maxrate","12000k","-bufsize","16000k","-pix_fmt","yuv420p","-r","30",
  "-c:a","aac","-b:a","256k","-ar","48000","-movflags","+faststart",out],check=True)
print(out,len(hits),'hits')
