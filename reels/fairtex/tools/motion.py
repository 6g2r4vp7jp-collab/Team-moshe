# Per-frame motion energy + bounding box of the main moving region (15fps gray proxy, 216x384).
import numpy as np, sys, json
from scipy.ndimage import uniform_filter, label
W,H=216,384
F=np.fromfile(sys.argv[1],np.uint8); F=F[:len(F)//(W*H)*W*H].reshape(-1,H,W).astype(np.int16)
out=[]
for i in range(2,len(F)):
    m=uniform_filter((np.abs(F[i]-F[i-2])>20).astype(np.float32),5)>0.3
    e=int(m.sum())
    if e<30: out.append((i/15,e,None)); continue
    lab,n=label(m); s=np.bincount(lab.ravel())[1:]; k=np.argmax(s)+1
    yy,xx=np.nonzero(lab==k); cy,cx=yy.mean(),xx.mean(); sel=np.zeros_like(m)
    for j in range(1,n+1):
        if s[j-1]<15: continue
        y2,x2=np.nonzero(lab==j)
        if abs(y2.mean()-cy)<70 and abs(x2.mean()-cx)<70: sel|=(lab==j)
    yy,xx=np.nonzero(sel)
    if len(xx)==0: yy,xx=np.nonzero(lab==k)
    out.append((i/15,e,[int(xx.min()),int(yy.min()),int(xx.max()),int(yy.max())]))
json.dump(out,open(sys.argv[2],'w'))
