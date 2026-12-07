import json,re,sys,collections,statistics as st
R=sys.argv[1]; S1=sys.argv[2]
exec(open('/home/user/an2/norm.py').read().split("mp=json.load")[0].split("R=sys.argv[1]")[1])
mp=json.load(open(f'{R}/sealed/mapping_2b_carbon.json')); mp=mp.get('mapping',mp)
out=[]
for p in mp:
    g=json.load(open(f'{R}/step2b_carbon/g2b_carbon/{p}/graded.json'))
    for X,arm in mp[p].items():
        if 'reviews' in g: pi=find_pi(g['reviews'][X])
        else: pi={i:v[X] for i,v in g['per_issue'].items()}
        if pi is None:
            x=g['reviews'][X]; pi={i:{'top3':x['best_match_top3'][i],'full':x['best_match_full'].get(i,{})} for i in x['best_match_top3']}
        for iid,v in pi.items():
            out.append(dict(paper=p,arm=arm,issue=iid,t=lv(v['top3'].get('level')),f=lv((v.get('full') or {}).get('level'))))
D=collections.defaultdict(dict)
for r in out: D[(r['paper'],r['issue'])][r['arm']]=r
print('arms',set(r['arm'] for r in out))
iss={}
for p in mp:
    for i in json.load(open(f'{S1}/step1/{p}/issues.json'))['issues']: iss[(p,i['id'])]=i
npap=collections.Counter(p for p,_ in D)
dem=['not isolated by an ablation','Missing parameters','internal log','closest current method']
for A,B in [(a,b) for a in set(r['arm'] for r in out) for b in set(r['arm'] for r in out) if a<b]:
    pass
arms=sorted(set(r['arm'] for r in out)); print(arms)
def dec(A,B):
    c=collections.Counter()
    for (p,i),d in D.items():
        if A not in d or B not in d: continue
        a,b=d[A],d[B]; diff=(b['t']-a['t'])*100/(npap[p]*len(npap))
        c['total']+=diff
        if diff<0: c['rank' if b['f']>=a['t'] else 'cover']+=diff
        elif diff>0: c['rank' if a['f']>=b['t'] else 'cover']+=diff
        if any(x in (iss[(p,i)].get('kind') or '') for x in dem): c['demoted']+=diff
    return {k:round(v,2) for k,v in c.items()}
for A,B in [(arms[0],arms[1]),(arms[2],arms[3])]: print(B,'minus',A,dec(A,B))
for a in arms:
    dm=[d[a]['t'] for (p,i),d in D.items() if a in d and any(x in (iss[(p,i)].get('kind') or '') for x in dem)]
    print(a,'demoted-kind top3',round(100*st.mean(dm),1),'n',len(dm))
