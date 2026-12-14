# Cut each combo from the 4K HLG iPhone originals to 1080x1920 SDR 30fps, crop centred on the fighters.
import json, subprocess, sys, numpy as np, os
RAW=os.environ.get('RAW','/tmp/claude-0/klasi'); MOT=os.environ.get('MOT','/tmp/claude-0/klp')
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0:peak=4,zscale=t=bt709:m=bt709:r=tv:f=lanczos:w=1080:h=1920"
P=json.load(open(sys.argv[1])); only=sys.argv[2:]
def crop(src,a,b):
    M=json.load(open(f'{MOT}/m_{src}.json')); bs=np.array([m[2] for m in M if a<=m[0]<=b and m[2]])
    x0,y0=np.percentile(bs[:,0],15),np.percentile(bs[:,1],15); x1,y1=np.percentile(bs[:,2],85),np.percentile(bs[:,3],85)
    cx=(x0+x1)/2/216; cy=(y0+y1)/2/384
    w=float(np.clip(max((x1-x0+50)/216,(y1-y0+50)/384),0.56,0.9))
    x=min(max(cx-w/2,0),1-w); y=min(max(cy-w/2+0.01,0),1-w)
    return f"crop=iw*{w:.4f}:ih*{w:.4f}:iw*{x:.4f}:ih*{y:.4f}"
os.makedirs('clips',exist_ok=True)
for c in P:
    if only and c['id'] not in only: continue
    d=c['b']-c['a']; cr=crop(c['src'],c['a'],c['b'])
    subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-ss",str(c['a']),"-i",f"{RAW}/{c["src"]}.{os.environ.get("EXT","MOV")}","-t",f"{d:.3f}","-map","0:v:0","-map","0:a:0",
      "-vf",f"fps=30,{cr},{TM},eq=contrast=1.05:saturation=1.08,format=yuv420p","-c:v","libx264","-preset","fast","-crf","16",
      "-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-c:a","aac","-b:a","256k","-ar","48000",f"clips/{c['id']}.mp4"],check=True)
    print(c['id'],cr,flush=True)
