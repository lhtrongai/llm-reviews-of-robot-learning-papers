import json,collections,sys,random,statistics as st
exec(open('/home/user/an2/cls.py').read().split("npap=")[0])
npap=collections.Counter(p for p,_ in D)
per=collections.defaultdict(collections.Counter)
for (p,i),d in D.items():
    a,b=d['armA'],d['armB']; diff=(b['t']-a['t'])*100/npap[p]
    per[p]['total']+=diff
    per[p]['demoted']+=diff if cls(iss[(p,i)].get('kind')).startswith('demoted') else 0
    if diff<0: per[p]['rank' if b['f']>=a['t'] else 'cover']+=diff
    elif diff>0: per[p]['rank' if a['f']>=b['t'] else 'cover']+=diff
P=list(per); rnd=random.Random(20261208)
for k in ['total','rank','cover','demoted']:
    m=st.mean(per[p][k] for p in P); bs=[]
    for _ in range(10000):
        s=[rnd.choice(P) for _ in P]; bs.append(st.mean(per[p][k] for p in s))
    bs.sort(); print(k,round(m,2),'CI95',round(bs[250],2),round(bs[9749],2))
