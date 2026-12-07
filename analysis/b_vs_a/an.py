import json,csv,collections,statistics as st,random,sys
R=sys.argv[1]
L=json.load(open('/home/user/an2/issue_levels.json'))
iss={}
for p in set(r['paper'] for r in L):
    for i in json.load(open(f'{R}/step1/{p}/issues.json'))['issues']: iss[(p,i['id'])]=i
D=collections.defaultdict(dict)
for r in L: D[(r['paper'],r['issue'])][r['arm']]=r
npap=collections.Counter(p for p,_ in D)
P=sorted(npap,key=lambda x:int(x[4:]))
w=lambda p:1/(npap[p]*len(P))
def decomp(X,Y):  # loss of Y relative to X
    c=collections.Counter()
    for (p,i),d in D.items():
        x,y=d[X],d[Y]; diff=(x['t']-y['t'])*w(p)
        if diff>0:
            if y['f']>=x['t']: c['loss_rank']+=diff
            elif y['f']>y['t']: c['loss_partial']+=diff
            else: c['loss_cover']+=diff
        elif diff<0:
            if x['f']>=y['t']: c['gain_rank']+=-diff
            elif x['f']>x['t']: c['gain_partial']+=-diff
            else: c['gain_cover']+=-diff
    return {k:round(v*100,2) for k,v in c.items()}
print('A vs B (B losses):',decomp('armA','armB'))
print('A vs C (C losses):',decomp('armA','armC'))
print('C vs B (B losses):',decomp('armC','armB'))
# full recall means
for a in ['armA','armB','armC']:
    fr=st.mean(st.mean(D[(p,i)][a]['f'] for (pp,i) in D if pp==p) for p in P)
    tr=st.mean(st.mean(D[(p,i)][a]['t'] for (pp,i) in D if pp==p) for p in P)
    print(a,'top3',round(tr*100,1),'full',round(fr*100,1))
# by attribute: issue-weighted pooled means
def by(fn,label):
    g=collections.defaultdict(lambda: collections.defaultdict(list))
    for (p,i),d in D.items():
        k=fn(iss[(p,i)])
        for a in ['armA','armB','armC']: g[k][a].append((d[a]['t'],d[a]['f']))
    print('--',label)
    for k in sorted(g,key=lambda k:-len(g[k]['armA'])):
        n=len(g[k]['armA']); m=lambda a,j:round(100*st.mean(x[j] for x in g[k][a]),1)
        print(f'  {str(k)[:60]:60s} n={n:3d} top3 A {m("armA",0)} B {m("armB",0)} C {m("armC",0)} | full A {m("armA",1)} B {m("armB",1)} C {m("armC",1)}')
by(lambda i:i.get('group') or '?','group')
by(lambda i:'consensus' if (i.get('n_reviewers') or 1)>=2 else 'single','consensus')
by(lambda i:i.get('severity'),'severity')
print('\n==== normalized group, decomposition detail')
import re
gnorm=lambda i:(re.match(r'\(?([a-o])',(i.get('group') or 'other')).group(1) if re.match(r'\(?([a-o])\b|\(?([a-o])\)',(i.get('group') or 'x')) else 'other')
G=json.load(open('/home/user/an/groups.json'))
cited={k:set(v['cited']) for k,v in G.items()}
def wnum(x):
    if x is None: return None
    m=re.search(r'(\d+)',str(x)); 
    return int(m.group(1)) if m and not str(x).startswith('T') else None
cat=collections.Counter(); catg=collections.defaultdict(collections.Counter)
for (p,i),d in D.items():
    a,b=d['armA'],d['armB']; diff=(a['t']-b['t'])*w(p)
    if diff>0 and b['f']>=a['t']:
        wn=wnum(b['fitem'])
        k='phrasing (W cited in B Top3, detail dropped)' if (wn in cited.get(f'{p}/armB',set())) else 'selection (W not cited in B Top3)'
        cat[k]+=diff; catg[k][gnorm(iss[(p,i)])]+=diff
    if diff<0 and a['f']>=b['t']:
        wn=wnum(a['fitem'])
        k='A phrasing' if (wn in cited.get(f'{p}/armA',set())) else 'A selection'
        cat[k]+=-diff
print({k:round(v*100,2) for k,v in cat.items()})
for k,v in catg.items(): print(k,{g:round(x*100,2) for g,x in sorted(v.items(),key=lambda z:-z[1])})
# by normalized group
print('-- normalized group, top3 means and B-A net points contributed')
g=collections.defaultdict(lambda: collections.defaultdict(list)); contrib=collections.Counter()
for (p,i),d in D.items():
    k=gnorm(iss[(p,i)])
    for a in ['armA','armB','armC']: g[k][a].append((d[a]['t'],d[a]['f']))
    contrib[k]+=(d['armB']['t']-d['armA']['t'])*w(p)*100
for k in sorted(g,key=lambda k:-len(g[k]['armA'])):
    m=lambda a,j:round(100*st.mean(x[j] for x in g[k][a]),1)
    print(f'  {k} n={len(g[k]["armA"]):3d} top3 A {m("armA",0)} B {m("armB",0)} C {m("armC",0)} | full A {m("armA",1)} B {m("armB",1)} C {m("armC",1)} | B-A contrib {contrib[k]:+.2f}')
# per paper regression
print('\n-- per paper')
S={}
for r in csv.DictReader(open('<project-files>/analysis/text_stats_per_review.tsv'),delimiter='\t'): S[(r['paper'],r['arm'])]=r
xs=[];ys=[];ms=[];tw=[]
for p in P:
    t=lambda a:st.mean(D[(p,i)][a]['t'] for (pp,i) in D if pp==p)
    dy=(t('armB')-t('armA'))*100
    dx=int(S[(p,'armB')]['top3_unique_W'])-int(S[(p,'armA')]['top3_unique_W'])
    xs.append(dx);ys.append(dy);ms.append(int(S[(p,'armB')]['top3_meta_words'])-int(S[(p,'armA')]['top3_meta_words']))
    print(p,f'dT3 {dy:+.1f} duW {dx:+d} dmeta {ms[-1]:+d}')
def corr(a,b):
    ma,mb=st.mean(a),st.mean(b); sa=sum((x-ma)**2 for x in a)**.5; sb=sum((y-mb)**2 for y in b)**.5
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/(sa*sb)
def slope(a,b):
    ma,mb=st.mean(a),st.mean(b); return sum((x-ma)*(y-mb) for x,y in zip(a,b))/sum((x-ma)**2 for x in a)
print('corr dT3~duW',round(corr(xs,ys),2),'slope',round(slope(xs,ys),2),'intercept',round(st.mean(ys)-slope(xs,ys)*st.mean(xs),2))
print('corr dT3~dmeta',round(corr(ms,ys),2))
# bootstrap CI for corr
rnd=random.Random(1);bs=[]
for _ in range(5000):
    idx=[rnd.randrange(20) for _ in range(20)]
    a=[xs[k] for k in idx];b=[ys[k] for k in idx]
    if len(set(a))>1: bs.append(corr(a,b))
bs.sort();print('corr CI',round(bs[125],2),round(bs[-126],2))
# all arms pooled: T3 recall vs uniqueW within paper (demeaned)
xx=[];yy=[]
for p in P:
    vals=[(int(S[(p,a)]['top3_unique_W']),st.mean(D[(p,i)][a]['t'] for (pp,i) in D if pp==p)*100) for a in ['armA','armB','armC']]
    mx=st.mean(v[0] for v in vals);my=st.mean(v[1] for v in vals)
    for v in vals: xx.append(v[0]-mx);yy.append(v[1]-my)
print('within-paper pooled A,B,C: corr',round(corr(xx,yy),2),'slope pts per extra W',round(slope(xx,yy),2))
