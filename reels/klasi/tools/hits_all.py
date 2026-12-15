"""Per-hit times (sec) + normalized power for each source, from Or-box motion peaks + impact audio."""
import numpy as np, wave, json
from scipy.signal import butter, sosfiltfilt, find_peaks
R=json.load(open('/tmp/claude-0/bxp/ortrack.json')); OUT={}
for n in ['2671','2672','2673']:
    w=wave.open(f'/tmp/claude-0/bxp/a{n}.wav'); sr=w.getframerate()
    x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    y=sosfiltfilt(butter(4,[300,6000],'bandpass',fs=sr,output='sos'),x)
    hop=int(sr*0.01); db=20*np.log10(np.sqrt(np.add.reduceat(y**2,np.arange(0,len(y),hop))/hop)+1e-6)
    sp=np.array(R[n]['sp']); s=np.convolve(sp,np.ones(3)/3,'same')
    pk,_=find_peaks(s,prominence=0.03,distance=4)
    H=[]
    for p in pk:
        t=p/30; i=int(t*100)
        seg=db[max(i-6,0):i+8]; j=int(np.argmax(seg)); th=(max(i-6,0)+j)/100   # snap to audio impact
        pw=seg.max()-np.median(db[max(i-100,0):i+100])
        H.append([round(th,3),round(float(pw),1),round(float(s[p]),3)])
    OUT[n]=H; print(n,len(H))
json.dump(OUT,open('/tmp/claude-0/bxp/hits_all.json','w'))
