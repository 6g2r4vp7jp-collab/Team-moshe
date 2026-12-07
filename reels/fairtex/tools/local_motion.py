# Motion energy inside the fighters' box only (box = median motion bbox over +-2s), 15fps gray proxy.
import numpy as np, json, sys
W,H=216,384; c=sys.argv[1]
F=np.memmap(f'{c}.gray',np.uint8,'r'); F=F[:len(F)//(W*H)*W*H].reshape(-1,H,W)
M=json.load(open(f'm_{c}.json')); T=np.array([m[0] for m in M]); B=[m[2] for m in M]
out=[]
for i in range(2,len(F)):
    t=i/15; sel=[b for tt,b in zip(T,B) if abs(tt-t)<2 and b]
    if not sel: out.append(0.0); continue
    b=np.median(np.array(sel),axis=0).astype(int)
    x0,y0,x1,y1=max(b[0]-10,0),max(b[1]-15,0),min(b[2]+10,W),min(b[3]+10,H)
    d=np.abs(F[i,y0:y1,x0:x1].astype(np.int16)-F[i-1,y0:y1,x0:x1].astype(np.int16))
    out.append(float((d>18).mean()))
json.dump(out,open(f'lm_{c}.json','w')); print(c,len(out))
