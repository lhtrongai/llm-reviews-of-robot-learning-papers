import json,os,re,csv,sys
R=sys.argv[1]
def lv(x):
    if x is None: return 0.0
    if isinstance(x,(int,float)): return float(x)
    x=str(x).lower()
    return {'yes':1.0,'partial':0.5,'no':0.0,'none':0.0}.get(x,0.0)
def nid(it):
    if it in (None,'none','null',''): return None
    it=str(it); it=re.sub(r'^(X\d+[.-]|top3:|full:)','',it); m=re.match(r'([TW]?\d+)',it)
    return (m.group(1) if m else it)
def find_pi(x):
    for k,v in x.items():
        if isinstance(v,dict) and v and all(re.match(r'I\d+$',kk) for kk in v) : 
            s=next(iter(v.values()))
            if isinstance(s,dict) and 'top3' in s: return v
    return None
mp=json.load(open(f'{R}/sealed/mapping_2a.json'))['mapping']
out=[]
for p in mp:
    g=json.load(open(f'{R}/step2a/g2a/{p}/graded.json'))
    for X,arm in mp[p].items():
        if 'reviews' in g: pi=find_pi(g['reviews'][X])
        else: pi={i:v[X] for i,v in g['per_issue'].items()}
        for iid,v in pi.items():
            out.append(dict(paper=p,arm=arm,issue=iid,t=lv(v['top3'].get('level')),f=lv((v.get('full') or {}).get('level')),titem=nid(v['top3'].get('item')),fitem=nid((v.get('full') or {}).get('item'))))
json.dump(out,open('/home/user/an2/issue_levels.json','w'))
# validate
import collections
agg=collections.defaultdict(list)
for r in out: agg[(r['paper'],r['arm'])].append(r['t'])
ref={(r['paper'],r['arm']):float(r['top3_recall']) for r in csv.DictReader(open(f'{R}/step2a/results_2a.tsv'),delimiter='\t')}
bad=[(k,round(sum(v)/len(v),4),ref.get(k)) for k,v in agg.items() if abs(sum(v)/len(v)-ref.get(k,-9))>0.002]
print('rows',len(out),'reviews',len(agg),'mismatch',len(bad)); print(bad[:10])
