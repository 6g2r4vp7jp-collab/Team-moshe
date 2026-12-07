# Pad-impact onset detection from the clip audio: sharp rise above a rolling median.
import numpy as np, json, sys
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
from scipy.ndimage import median_filter
out={}
for p in sys.argv[2:]:
    c=p.rsplit('/',1)[-1][:-4]
    sr,x=wavfile.read(p); x=x.astype(np.float32)/32768
    y=sosfilt(butter(4,[300,5000],btype='band',fs=sr,output='sos'),x)
    hop=int(sr*0.005); n=len(y)//hop
    db=20*np.log10(np.sqrt(np.mean(y[:n*hop].reshape(n,hop)**2,axis=1))+1e-6)
    bg=median_filter(db,size=200); hits=[];last=-99
    for i in range(3,n-6):
        if db[i]-db[i-3]>7 and db[i]-bg[i]>9 and (i-last)>16:
            j=i+int(np.argmax(db[i:i+6])); hits.append((round(j*0.005,3),round(float(db[j]-bg[j]),1))); last=i
    out[c]=hits
json.dump(out,open(sys.argv[1],'w'))
for c,h in out.items(): print(c,len(h))
