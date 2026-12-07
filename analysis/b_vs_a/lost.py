import json,collections,re,sys
R=sys.argv[1]
L=json.load(open('/home/user/an2/issue_levels.json'))
D=collections.defaultdict(dict)
for r in L: D[(r['paper'],r['issue'])][r['arm']]=r
iss={}
for p in set(r['paper'] for r in L):
    for i in json.load(open(f'{R}/step1/{p}/issues.json'))['issues']: iss[(p,i['id'])]=i
G=json.load(open('/home/user/an/groups.json'))
kc=collections.Counter();kg=collections.Counter()
for (p,i),d in sorted(D.items(),key=lambda x:(int(x[0][0][4:]),int(x[0][1][1:]))):
    a,b=d['armA'],d['armB']
    if a['t']>b['t']:
        I=iss[(p,i)]; k=(I.get('kind') or '')[:55]
        kc[k]+=a['t']-b['t']
        print(f"{p} {i} n={I.get('n_reviewers')} {I.get('severity')} A{a['t']}/{a['f']} B{b['t']}/{b['f']} Bf={b['fitem']} [{k}] {I['issue'][:150]}")
    if b['t']>a['t']: kg[(iss[(p,i)].get('kind') or '')[:55]]+=b['t']-a['t']
print('\nLOST by kind'); [print(f'  {v:.1f} {k}') for k,v in kc.most_common(12)]
print('GAINED by kind'); [print(f'  {v:.1f} {k}') for k,v in kg.most_common(8)]
