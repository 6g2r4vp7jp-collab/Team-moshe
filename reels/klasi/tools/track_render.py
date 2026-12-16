"""Virtual-cameraman render: crop follows Or (dark torso) + coach using YOLO boxes.
usage: python3 track_render.py clips.json   (list of {id,src,a,b})
env: RAW (dir of {src}.mov), YOLO (dir of yolo_{src}.json, 10fps, 540x960 proxy coords)"""
import json, os, sys, subprocess, numpy as np
RAW=os.environ.get('RAW','/tmp/claude-0/box'); YD=os.environ.get('YOLO','/tmp/claude-0/bxp')
SW,SH,SC=2160,3840,4.0
TM=("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0:peak=4,"
    "zscale=t=bt709:m=bt709:r=tv:f=lanczos:w=1080:h=1920")
def gauss(a,s):
    r=int(3*s); k=np.exp(-0.5*(np.arange(-r,r+1)/s)**2); k/=k.sum()
    p=np.pad(a,(len(k)//2,len(k)//2),mode='edge'); return np.convolve(p,k,'valid')
def interp(v):
    v=np.array(v,float); ok=~np.isnan(v)
    if ok.sum()==0: return None
    return np.interp(np.arange(len(v)),np.where(ok)[0],v[ok])
cache={}
def track(src):
    if src in cache: return cache[src]
    Y=json.load(open(f'{YD}/yolo_{src}.json')); rows=[]
    for P in Y:
        P=[p for p in P if p[3]-p[1]>150]
        o=min(P,key=lambda p:p[5]) if P else None
        if o and o[5]>140: o=None
        c=max(P,key=lambda p:p[5]) if len(P)>=2 else None
        if c and c[5]<130: c=None
        n=np.nan; rows.append([*(o[:4] if o else [n]*4),*(c[:4] if c else [n]*4)])
    cache[src]=np.array(rows)*SC; return cache[src]
def path(src,a,b):
    T=track(src); i0=max(int(a*10)-10,0); i1=min(int(b*10)+11,len(T))
    seg=T[i0:i1]; t10=np.arange(i0,i1)/10
    o=[interp(seg[:,k]) for k in range(4)]; c=[interp(seg[:,k]) for k in range(4,8)]
    ocx=(o[0]+o[2])/2
    if c[0] is not None:
        ccx=(c[0]+c[2])/2; cx=0.62*ocx+0.38*ccx
        ux0=np.minimum(o[0],c[0]); ux1=np.maximum(o[2],c[2]); uy0=np.minimum(o[1],c[1]); uy1=np.maximum(o[3],c[3])
    else:
        cx=ocx; ux0,ux1,uy0,uy1=o[0],o[2],o[1],o[3]
    uw=np.percentile(ux1-ux0,85); uh=np.percentile(uy1-uy0,85)
    TF=float(os.environ.get("TIGHT","1")); w=float(np.clip(max(uw*1.02*TF,uh*1.35*9/16*TF),1080,1300)); w=int(w)//2*2; h=int(w*16/9)//2*2
    cy=(uy0+uy1)/2-0.10*h
    t30=np.arange(a,b,1/30)
    X=np.interp(t30,t10,gauss(cx,2.5)); Yc=np.interp(t30,t10,gauss(cy,3))
    X=np.clip(X-w/2,0,SW-w); Yc=np.clip(Yc-h/2,0,SH-h)
    return w,h,X,Yc,t30-a
def render(cl,outdir):
    src=cl['src']; a,b=cl['a'],cl['b']; w,h,X,Y,t=path(src,a,b)
    sc=f"{outdir}/{cl['id']}.cmd"
    with open(sc,'w') as f:
        for ti,x,y in zip(t,X,Y): f.write(f"{ti:.4f} crop@c x {int(x)}, crop@c y {int(y)};\n")
    vf=(f"fps=30,sendcmd=f={sc},crop@c=w={w}:h={h}:x={int(X[0])}:y={int(Y[0])},{TM},"
        "unsharp=5:5:0.7:3:3:0.0,eq=contrast=1.06:saturation=1.1,format=yuv420p")
    subprocess.run(["ffmpeg","-loglevel","error","-y","-ss",str(a),"-i",f"{RAW}/{src}.mov","-t",str(round(b-a,3)),
        "-vf",vf,"-c:v","libx264","-preset","fast","-crf","14","-c:a","aac","-b:a","256k","-ar","48000",
        f"{outdir}/{cl['id']}.mp4"],check=True)
    print(cl['id'],src,a,b,'crop',w,h,flush=True)
if __name__=='__main__':
    L=json.load(open(sys.argv[1])); os.makedirs('clips',exist_ok=True)
    only=sys.argv[2:]
    for cl in L:
        if not only or cl['id'] in only: render(cl,'clips')
