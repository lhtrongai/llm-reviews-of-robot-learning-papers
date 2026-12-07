import json,re,sys,collections,random,statistics as st,csv
R='<project-files>/grading/step2b_gpt_results/grading_step2b_gpt'
S1='<project-files>/grading/grading_step1_step2a'
def lv(x):
    if x is None: return 0.0
    if isinstance(x,(int,float)): return float(x)
    return {'yes':1.0,'partial':0.5,'no':0.0,'none':0.0}.get(str(x).lower(),0.0)
def find_pi(x):
    for k,v in x.items():
        if isinstance(v,dict) and v and all(re.match(r'I\d+$',kk) for kk in v):
            s=next(iter(v.values()))
            if isinstance(s,dict) and 'top3' in s: return v
    return None
mp=json.load(open(f'{R}/sealed/mapping_2b_gpt.json'))['mapping']
out=[]; schema=collections.Counter()
for p in mp:
    g=json.load(open(f'{R}/step2b_gpt/g2b_gpt/{p}/graded.json'))
    for X,arm in mp[p].items():
        if 'reviews' in g:
            pi=find_pi(g['reviews'][X]); schema['reviews']+=1
        else:
            pi={i:v[X] for i,v in g['per_issue'].items()}; schema['per_issue']+=1
        if pi is None:
            x=g['reviews'][X]['per_issue']
            if isinstance(x,list): pi={e['issue']:{'top3':e['top3'],'full':e.get('full')} for e in x}
            else: pi={i:{'top3':e['top3_best'],'full':e.get('full_best')} for i,e in x.items()}
        for iid,v in pi.items():
            out.append(dict(paper=p,arm=arm,issue=iid,t=lv(v['top3'].get('level')),f=lv((v.get('full') or {}).get('level'))))
print(schema)
# validate vs tsv
agg=collections.defaultdict(list)
for r in out: agg[(r['paper'],r['arm'])].append(r['t'])
rows=list(csv.DictReader(open(f'{R}/step2b_gpt/results_2b_gpt.tsv'),delimiter='\t'))
print('tsv cols',list(rows[0].keys())[:12])

ref={(r['paper'],r['condition']):float(r['top3_recall']) for r in rows if r['paper'].startswith('main') and r.get('condition','').count('/')==1 and r['top3_recall'].replace('.','').isdigit()}
k0=list(ref)[0]; print('ref key example',k0, ref[k0])
scale=100 if max(ref.values())>1.5 else 1
bad=[(k,round(scale*sum(v)/len(v),2),ref.get(k)) for k,v in agg.items() if abs(scale*sum(v)/len(v)-ref.get(k,-999))>0.2]
print('reviews',len(agg),'mismatch',len(bad),bad[:5])
D=collections.defaultdict(dict)
for r in out: D[(r['paper'],r['issue'])][r['arm']]=r
iss={}
for p in mp:
    for i in json.load(open(f'{S1}/step1/{p}/issues.json'))['issues']: iss[(p,i['id'])]=i
dem=['not isolated by an ablation','Missing parameters','internal log','closest current method']
isdem=lambda p,i: any(x in (iss[(p,i)].get('kind') or '') for x in dem)
P=sorted(set(p for p,_ in D)); npap=collections.Counter(p for p,_ in D)
def per_paper(A,B):
    per=collections.defaultdict(collections.Counter)
    for (p,i),d in D.items():
        if A not in d or B not in d: continue
        a,b=d[A],d[B]; diff=(b['t']-a['t'])*100/npap[p]
        per[p]['total']+=diff
        if isdem(p,i): per[p]['demoted']+=diff
        if diff<0: per[p]['rank' if b['f']>=a['t'] else 'cover']+=diff
        elif diff>0: per[p]['rank' if a['f']>=b['t'] else 'cover']+=diff
    return per
def boot(per):
    Ps=list(per); rnd=random.Random(20261208); res={}
    for k in ['total','rank','cover','demoted']:
        m=st.mean(per[p][k] for p in Ps); bs=[]
        for _ in range(10000):
            smp=[rnd.choice(Ps) for _ in Ps]; bs.append(st.mean(per[p][k] for p in smp))
        bs.sort(); res[k]=(round(m,2),round(bs[250],2),round(bs[9749],2))
    return res
print('GPT B minus A', boot(per_paper('gpt/armA','gpt/armB')))
for a in ['gpt/armA','gpt/armB','gpt/armC']:
    dm=[d[a]['t'] for (p,i),d in D.items() if a in d and isdem(p,i)]
    fm=[d[a]['f'] for (p,i),d in D.items() if a in d and isdem(p,i)]
    print(a,'demoted-kind top3',round(100*st.mean(dm),1),'full',round(100*st.mean(fm),1),'n',len(dm))
