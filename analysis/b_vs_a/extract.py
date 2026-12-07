import re,sys,json,os
root=sys.argv[1]
out={}
for p in sorted(os.listdir(root)):
    for arm in ['armA','armB','armC','armAmax','armBmax']:
        f=os.path.join(root,p,arm,'review.md')
        if not os.path.exists(f): continue
        t=open(f,encoding='utf-8').read()
        lines=t.split('\n')
        # find headings
        hs=[(i,l) for i,l in enumerate(lines) if re.match(r'^#{1,3} ',l)]
        def sec(pat):
            for k,(i,l) in enumerate(hs):
                if re.search(pat,l,re.I):
                    # end at next heading of same or higher level
                    lvl=len(l.split(' ')[0])
                    j=len(lines)
                    for i2,l2 in hs[k+1:]:
                        if len(l2.split(' ')[0])<=lvl: j=i2;break
                    return '\n'.join(lines[i+1:j])
            return ''
        top=sec(r'top ?3|top three')
        weak=sec(r'weakness')
        log=json.load(open(os.path.join(root,p,arm,'log.json'),encoding='utf-8'))
        nW=len(re.findall(r'^\*\*W\d+|^#+ *W\d+|^\*\*\d+\.|^### ',weak,re.M))
        sev={s:len(re.findall(r'\b'+s+r'\b',weak)) for s in ['BLOCK','MAJOR','MINOR']}
        out[f'{p}/{arm}']=dict(words=len(t.split()),top=top,top_words=len(top.split()),weak_words=len(weak.split()),nW=nW,sev=sev,ns=log.get('n_searches'),nf=log.get('n_fetches'),heads=[l for i,l in hs])
json.dump(out,open(sys.argv[2],'w'),indent=1)
