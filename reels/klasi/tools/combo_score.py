import numpy as np, wave, json
from scipy.signal import butter, sosfiltfilt, find_peaks
R=json.load(open('/tmp/claude-0/bxp/ortrack.json')); OUT=[]
for n in ['2671','2672','2673']:
    w=wave.open(f'/tmp/claude-0/bxp/a{n}.wav'); sr=w.getframerate()
    x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768
    y=sosfiltfilt(butter(4,[300,6000],'bandpass',fs=sr,output='sos'),x)
    hop=int(sr*0.01); db=20*np.log10(np.sqrt(np.add.reduceat(y**2,np.arange(0,len(y),hop))/hop)+1e-6)
    sp=np.array(R[n]['sp']); wk=np.array(R[n]['work'][:len(sp)])
    s=np.convolve(sp,np.ones(3)/3,'same'); pk,_=find_peaks(s,prominence=0.03,distance=4)
    pk=pk[wk[pk]]
    H=np.array([(o[3]-o[1]) if o else np.nan for o in R[n]['orb']]); ok=~np.isnan(H)
    H=np.interp(np.arange(len(H)),np.where(ok)[0],H[ok])
    t=pk/30; spd=s[pk]
    pw=np.array([db[max(int(tt*100)-6,0):int(tt*100)+8].max()-np.median(db[max(int(tt*100)-100,0):int(tt*100)+100]) for tt in t])
    B=[];cur=[0]
    for i in range(1,len(t)):
        if t[i]-t[i-1]<0.7: cur.append(i)
        else: B.append(cur); cur=[i]
    B.append(cur)
    for b in B:
        if len(b)<3: continue
        tt=t[b]; a,e=tt[0],tt[-1]; dur=e-a
        h=H[int(a*10)-3:int(e*10)+4]; med=np.median(H[max(int(a*10)-30,0):int(e*10)+30])
        dk,_=find_peaks(-h,prominence=med*0.10,distance=4); dkt=[int(a*10)-3+d for d in dk]
        dts=[d/10 for d in dkt]
        pre=sum(1 for x in tt if not dts or x<dts[0]); 
        sig=f"{pre}-{len(dts)}-{len(b)-pre}" if dts else f"{len(b)}-0"
        o=R[n]['orb'][int(a*10)]; c=R[n]['cb'][int(a*10)]
        side='L' if (o and c and o[0]<c[0]) else ('R' if o and c else '?')
        OUT.append(dict(src=n,t0=round(a,2),t1=round(e,2),n=len(b),rate=round((len(b)-1)/dur,2),spd=round(float(spd[b].mean()),3),pow=round(float(pw[b].mean()),1),sig=sig,side=side,ducks=len(dts)))
spm=np.median([o['spd'] for o in OUT]); pm=np.median([o['pow'] for o in OUT])
for o in OUT:
    o['score']=round(min(o['n'],8)*o['rate']*(o['spd']/spm)*(1+max(o['pow']-pm,-6)/12),2)
OUT.sort(key=lambda o:-o['score'])
for o in OUT[:50]: print(o['src'],o['t0'],o['t1'],'n',o['n'],'rate',o['rate'],'spd',o['spd'],'pow',o['pow'],o['side'],o['sig'],'score',o['score'])
json.dump(OUT,open('/tmp/claude-0/bxp/combos.json','w'))
