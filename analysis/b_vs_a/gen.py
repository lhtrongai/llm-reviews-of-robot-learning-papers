import json,re,sys,collections,statistics as st,random,os
R,S1,MAP,GD,A,B=sys.argv[1:7]
exec(open('/home/user/an2/norm.py').read().split("mp=json.load")[0].split("R=sys.argv[1]")[1])
mp=json.load(open(f'{R}/{MAP}')); mp=mp.get('mapping',mp)
out=[];bad=[]
for p in mp:
    g=json.load(open(f'{R}/{GD}/{p}/graded.json'))
    for X,arm in mp[p].items():
        if arm not in (A,B): continue
        pi=None
        if 'reviews' in g:
            x=g['reviews'][X]; pi=find_pi(x)
            if pi is None and isinstance(x.get('per_issue'),list):
                pi={e['issue']:e for e in x['per_issue']}
            if pi is None and isinstance(x.get('per_issue'),dict):
                pi={i:{'top3':v.get('top3_best',v.get('top3',{})),'full':v.get('full_best',v.get('full',{}))} for i,v in x['per_issue'].items()}
            if pi is None and 'best_match_top3' in x:
                pi={i:{'top3':x['best_match_top3'][i],'full':x.get('best_match_full',{}).get(i,{})} for i in x['best_match_top3']}
        elif 'per_issue' in g: pi={i:v[X] for i,v in g['per_issue'].items()}
        if pi is None: bad.append((p,X,list((g.get('reviews') or {}).get(X,{}).keys()) or list(g.keys()))); continue
        for iid,v in pi.items():
            out.append(dict(paper=p,arm=arm,issue=iid,t=lv(v['top3'].get('level')),f=lv((v.get('full') or {}).get('level'))))
print('unparsed',bad[:5])
D=collections.defaultdict(dict)
for r in out: D[(r['paper'],r['issue'])][r['arm']]=r
iss={}
for p in mp:
    for i in json.load(open(f'{S1}/step1/{p}/issues.json'))['issues']: iss[(p,i['id'])]=i
npap=collections.Counter(p for p,_ in D)
dem=['not isolated by an ablation','Missing parameters','internal log','closest current method']
per=collections.defaultdict(collections.Counter)
for (p,i),d in D.items():
    if A not in d or B not in d: continue
    a,b=d[A],d[B]; diff=(b['t']-a['t'])*100/npap[p]
    per[p]['total']+=diff
    if diff<0: per[p]['rank' if b['f']>=a['t'] else 'cover']+=diff
    elif diff>0: per[p]['rank' if a['f']>=b['t'] else 'cover']+=diff
    if any(x in (iss[(p,i)].get('kind') or '') for x in dem): per[p]['demoted']+=diff
P=list(per); rnd=random.Random(20261208)
print('papers',len(P))
for k in ['total','rank','cover','demoted']:
    m=st.mean(per[p][k] for p in P); bs=[]
    for _ in range(10000):
        s=[rnd.choice(P) for _ in P]; bs.append(st.mean(per[p][k] for p in s))
    bs.sort(); print(k,round(m,2),'CI95',round(bs[250],2),round(bs[9749],2))
for a in (A,B):
    dm=[d[a]['t'] for (p,i),d in D.items() if a in d and any(x in (iss[(p,i)].get('kind') or '') for x in dem)]
    fl=st.mean(st.mean(d[a]['f'] for (pp,i),d in D.items() if pp==p and a in d) for p in P)
    t3=st.mean(st.mean(d[a]['t'] for (pp,i),d in D.items() if pp==p and a in d) for p in P)
    print(a,'top3',round(100*t3,1),'full',round(100*fl,1),'demoted-kind top3',round(100*st.mean(dm),1),'n',len(dm))
