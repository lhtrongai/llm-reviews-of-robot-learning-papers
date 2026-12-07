import json,re,os,sys,collections,statistics as st
root='/home/user/data/all'
def weaks(t):
    # split weakness section into W blocks
    m=re.split(r'\n(?=(?:\*\*|#+ *|- \*\*)W\d+)',t)
    out={}
    for b in m:
        mm=re.match(r'(?:\*\*|#+ *|- \*\*)W(\d+)',b)
        if not mm: continue
        n=int(mm.group(1))
        if n in out: continue
        head=b[:600]
        h1=head.split('\n')[0]+'\n'+'\n'.join(head.split('\n')[1:3])
        gs=re.findall(r'\(([a-go])\)',h1)+re.findall(r'\b([a-go])\d{1,2}\b',h1)
        names={'measurement':'g','claims beyond':'d','baseline':'b','scope':'a','insight':'a','so what':'a','novelty':'e','prior art':'e','statistic':'c','compliance':'f','clarity':'o','reproducib':'o'}
        if not gs:
            low=h1.lower()
            gs=[v for kk,v in names.items() if kk in low]
        sev=re.search(r'\b(BLOCK|MAJOR|MINOR)\b',head)
        out[n]=dict(groups=gs,sev=sev.group(1) if sev else None)
    return out
ex=json.load(open('/home/user/an/ex.json'))
res={}
for k,v in ex.items():
    p,arm=k.split('/')
    t=open(f'{root}/{p}/{arm}/review.md',encoding='utf-8').read()
    w=weaks(t)
    cited=set(int(x) for x in re.findall(r'\bW(\d+)',v['top']))
    res[k]=dict(w={str(a):b for a,b in w.items()},cited=sorted(cited))
json.dump(res,open('/home/user/an/groups.json','w'),indent=0)
for arm in ['armA','armB','armAmax','armBmax']:
    topc=collections.Counter(); allc=collections.Counter(); miss=0;n=0
    primary=collections.Counter()
    for k,r in res.items():
        if not k.endswith('/'+arm): continue
        for wn,info in r['w'].items():
            for g in set(info['groups']): allc[g]+=1
            if not info['groups']: miss+=1
            n+=1
        for c in r['cited']:
            info=r['w'].get(str(c))
            if info:
                for g in set(info['groups']): topc[g]+=1
    tt=sum(topc.values()); at=sum(allc.values())
    print(arm,'W',n,'nogroup',miss)
    print('  full:',{g:f'{allc[g]/at:.0%}' for g in 'gdbaeco f'.replace(' ','')})
    print('  top3:',{g:f'{topc[g]/tt:.0%}' for g in 'gdbaecof'})
