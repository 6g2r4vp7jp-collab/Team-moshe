"""Cinematic pad-work render: tracked virtual camera + impact punch-in/shake on every hit + film grade.
usage: python3 cine_render.py clips.json [ids...]   (env FLASH=id1,id2 for white-flash-in clips)"""
import json, os, sys, subprocess, numpy as np
sys.path.insert(0,os.path.dirname(__file__))
import track_render as TR
HITS=json.load(open(os.environ.get('HITS','/tmp/claude-0/bxp/hits_all.json')))
GRADE=("eq=contrast=1.13:brightness=-0.025:saturation=0.93,"
       "colorbalance=rs=-0.04:gs=-0.01:bs=0.05:rh=0.05:gh=0.01:bh=-0.04,"
       "curves=master='0/0 0.12/0.07 0.5/0.5 0.88/0.94 1/1',"
       "vignette=angle=PI/4.6,unsharp=5:5:0.75:3:3:0,noise=alls=5:allf=t")
def render(cl,outdir,flash=False):
    src=cl['src']; a,b=cl['a'],cl['b']; W,H,X,Y,t=TR.path(src,a,b)
    hits=[h for h in HITS[src] if a<=h[0]<=b]
    zt=[];xt=[];yt=[]
    for th,pw,spd in hits:
        th=round(th-a,3); A=0.045+0.045*float(np.clip(pw/14,0,1)); amp=round(9*float(np.clip(pw/12,0.3,1.2)),1)
        K=f"if(lt(it,{th}),0,if(lt(it,{th}+0.067),(it-{th})/0.067,exp(-(it-{th}-0.067)/0.14)))"
        zt.append(f"{A:.3f}*{K}")
        S=f"gte(it,{th})*lt(it,{th}+0.25)*exp(-(it-{th})/0.07)"
        xt.append(f"{amp}*{S}*sin((it-{th})*95)"); yt.append(f"{amp*0.6:.1f}*{S}*cos((it-{th})*80)")
    Z="1+min(0.11,"+("+".join(zt) if zt else "0")+")"
    if os.environ.get('STILL'): Z="1"; xt=[]; yt=[]
    DX="+".join(xt) if xt else "0"; DY="+".join(yt) if yt else "0"
    sc=f"{outdir}/{cl['id']}.cmd"
    with open(sc,'w') as f:
        for ti,x,y in zip(t,X,Y): f.write(f"{ti:.4f} crop@c x {int(x)}, crop@c y {int(y)};\n")
    TM=TR.TM.replace('w=1080:h=1920','w=1216:h=2160')
    zp=(f"zoompan=z='{Z}':x='max(0,min(iw-iw/zoom,(iw-iw/zoom)/2+({DX})))':"
        f"y='max(0,min(ih-ih/zoom,(ih-ih/zoom)*0.42+({DY})))':d=1:s=1080x1920:fps=30")
    vf=(f"fps=30,sendcmd=f={sc},crop@c=w={W}:h={H}:x={int(X[0])}:y={int(Y[0])},{TM},format=yuv420p,{zp},setsar=1,{GRADE}"
        +(",fade=t=in:st=0:d=0.14:color=white" if flash else "")+",format=yuv420p")
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(a),"-i",f"{TR.RAW}/{src}.mov","-t",str(round(b-a,3)),
        "-vf",vf,"-c:v","libx264","-preset","fast","-crf","14","-c:a","aac","-b:a","256k","-ar","48000",
        f"{outdir}/{cl['id']}.mp4"],check=True)
    print(cl['id'],src,a,b,'hits',len(hits),flush=True)
    return [round(h[0]-a,3) for h in hits],[h[1] for h in hits]
if __name__=='__main__':
    L=json.load(open(sys.argv[1])); only=sys.argv[2:]; FL=os.environ.get('FLASH','').split(',')
    os.makedirs('cine',exist_ok=True); meta={}
    if os.path.exists('cine/hits.json'): meta=json.load(open('cine/hits.json'))
    for cl in L:
        if not only or cl['id'] in only:
            ht,hp=render(cl,'cine',cl['id'] in FL); meta[cl['id']]=dict(t=ht,p=hp)
    json.dump(meta,open('cine/hits.json','w'))
