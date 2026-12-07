# Group onsets into combinations; rank by strikes/sec x mean impact.
import json,sys
H=json.load(open(sys.argv[1])); B=[]
for c,h in H.items():
    cur=[]
    def fl(cur):
        if len(cur)>=3 and cur[-1][0]-cur[0][0]<=3.5:
            d=cur[-1][0]-cur[0][0]+0.01; avg=sum(x for _,x in cur)/len(cur)
            B.append(dict(c=c,a=round(cur[0][0]-0.45,2),b=round(cur[-1][0]+0.45,2),n=len(cur),rate=round((len(cur)-1)/d,2),avg=round(avg,1),hits=[t for t,_ in cur],score=round((len(cur)-1)/d*(avg-8),1)))
    for t,d in h:
        if cur and t-cur[-1][0]>0.6: fl(cur);cur=[]
        cur.append((t,d))
    fl(cur)
B.sort(key=lambda b:-b['score']); json.dump(B,open(sys.argv[2],'w'))
for b in B[:40]: print(b['c'],b['a'],b['b'],'n',b['n'],'rate',b['rate'],'avg',b['avg'],'score',b['score'])
