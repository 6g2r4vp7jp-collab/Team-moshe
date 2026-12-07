# Pre-render every segment as 1080x1920 SDR (HDR tonemap, 9:16 crop centred on the fighters).
# Real-time segments: 120fps source -> 30fps, original audio. Replay: every 120fps frame shown at 30fps (0.25x), no audio.
import json, subprocess, os, numpy as np
P=json.load(open('tools/plan.json')); RAW='/tmp/claude-0/fx'; MOT='/tmp/claude-0/fxp'
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0:peak=4,zscale=t=bt709:m=bt709:r=tv:f=lanczos:w=1080:h=1920"
def crop(src,a,b):
    M=json.load(open(f'{MOT}/m_{src}.json')); bs=[m[2] for m in M if a-0.3<=m[0]<=b+0.3 and m[2]]
    bb=np.median(np.array(bs),axis=0); cx=(bb[0]+bb[2])/2/216; cy=(bb[1]+bb[3])/2/384
    w=0.64; h=w*2160/3840*16/9   # 9:16 window in source pixels
    x=min(max(cx-w/2,0),1-w); y=min(max(cy-h/2+0.02,0),1-h)
    return f"crop=iw*{w:.4f}:ih*{h:.4f}:iw*{x:.4f}:ih*{y:.4f}"
def real(name,s):
    d=s['b']-s['a']; c=crop(s['src'],s['a'],s['b'])
    subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-ss",str(s['a']),"-i",f"{RAW}/{s['src']}.mov","-t",f"{d:.3f}","-map","0:v:0","-map","0:a:0",
      "-vf",f"fps=30,{c},{TM},eq=contrast=1.05:saturation=1.06,format=yuv420p","-c:v","libx264","-preset","medium","-crf","16",
      "-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-c:a","aac","-b:a","256k","-ar","48000",f"public/clips/{name}.mp4"],check=True)
os.makedirs('public/clips',exist_ok=True)
real('opener',P['opener'])
for i,s in enumerate(P['combos']): real(f'combo{i}',s)
real('bridge',P['bridge'])
r=P['replay']; c=crop(r['src'],P['opener']['a'],P['opener']['b'])
subprocess.run(["ffmpeg","-hide_banner","-loglevel","error","-y","-ss",str(r['a']),"-t",f"{r['b']-r['a']:.3f}","-i",f"{RAW}/{r['src']}.mov","-map","0:v:0",
  "-vf",f"setpts=PTS/{r['rate']},fps=30,{c},{TM},eq=contrast=1.05:saturation=1.06,format=yuv420p","-c:v","libx264","-preset","medium","-crf","16",
  "-color_primaries","bt709","-color_trc","bt709","-colorspace","bt709","-an","public/clips/replay.mp4"],check=True)
print('ok')
