import json,collections,sys,statistics as st
R=sys.argv[1]
L=json.load(open('/home/user/an2/issue_levels.json'))
D=collections.defaultdict(dict)
for r in L: D[(r['paper'],r['issue'])][r['arm']]=r
iss={}
for p in set(r['paper'] for r in L):
    for i in json.load(open(f'{R}/step1/{p}/issues.json'))['issues']: iss[(p,i['id'])]=i
dem=['not isolated by an ablation','Missing parameters','internal log','closest current method']
pro=['So what','so what','Simulation only','Incremental over named','does not measure what','claimed consequence','Unrealistic premise','One model, one benchmark']
stat=['Single run','Rank flips','Sparse cells','Intervals that ignore']
def cls(k):
    k=k or ''
    if any(x in k for x in dem): return 'demoted by B rule (b4,o3,o1,b2)'
    if any(x in k for x in pro): return 'promoted by B rule'
    if any(x in k for x in stat): return 'statistics (c)'
    return 'other'
npap=collections.Counter(p for p,_ in D); w=lambda p:100/(npap[p]*20)
g=collections.defaultdict(lambda:collections.defaultdict(list)); net=collections.Counter()
for (p,i),d in D.items():
    c=cls(iss[(p,i)].get('kind'))
    for a in ['armA','armB','armC']: g[c][a].append((d[a]['t'],d[a]['f']))
    net[c]+=(d['armB']['t']-d['armA']['t'])*w(p)
for c in g:
    m=lambda a,j:round(100*st.mean(x[j] for x in g[c][a]),1)
    print(f"{c:35s} n={len(g[c]['armA']):3d} top3 A {m('armA',0)} B {m('armB',0)} C {m('armC',0)} | full A {m('armA',1)} B {m('armB',1)} C {m('armC',1)} | B-A pts {net[c]:+.2f}")
