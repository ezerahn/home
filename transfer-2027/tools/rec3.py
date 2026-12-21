import json,re,csv,collections,sys
SUF=['ingly','edly','ations','ation','ities','ity','ments','ment','ness','ences','ence','ances','ance','ously','ous','ively','ive','ically','ical','ally','ions','ion','ing','ied','ed','ers','er','ies','es','ly','al','ent','ant','ic','y','s']
def root(w):
    w=re.sub(r'[^a-z]','',w.lower())
    for _ in range(3):
        for suf in SUF:
            if w.endswith(suf) and len(w)-len(suf)>=4: w=w[:-len(suf)];break
        else: break
    w=w.rstrip('e')
    if len(w)>4 and w[-1]==w[-2]: w=w[:-1]
    return w
EASY=set('''about which their there would could should other these those being having after before under while where because through between against during without within really people things something anything nothing always never often sometimes however therefore although though either neither rather quite almost already still again every another first second least little great small large number different important possible special general public human social world state group order point place right money power water change means system since until whether instead'''.split())
def words(opt):
    o=[]
    for w in re.split(r'[^A-Za-z\-’\']+',opt):
        w=w.strip('-’\'')
        if len(w)>=5 and w.lower() not in EASY: o.append(w)
    return o
def load(school):
    occ=[]
    if school=='dk':
        d=json.load(open('/home/claude/gen/dk_rec.json'))
        for ex,v in d.items():
            for n,it in v['items'].items():
                n=int(n)
                for w in words(v['und'][n-1]): occ.append((ex[:4],ex,n,'밑줄',w))
                for i,o in enumerate(it['o']):
                    for w in words(o): occ.append((ex[:4],ex,n,'정답' if i+1==it['a'] else '오답',w))
    else:
        d=json.load(open('/home/claude/gen/gc_rec.json'))
        for ex,v in d.items():
            ks=sorted({it['k'] for it in v['items'].values()});last=[k for k in ks if k.startswith('blank')][-1]
            for n,it in v['items'].items():
                n=int(n)
                if it['k']=='syn':
                    for w in words(it.get('u','')): occ.append((ex[:4],ex,n,'밑줄',w))
                elif it['k']!=last: continue
                for i,o in enumerate(it['o']):
                    for w in words(o): occ.append((ex[:4],ex,n,('정답' if i+1==it['a'] else '오답')+('' if it['k']=='syn' else '(논리)'),w))
    return occ
if __name__=='__main__':
    school=sys.argv[1];occ=load(school)
    g=collections.defaultdict(list)
    for o in occ: g[root(o[4])].append(o)
    rep={r:v for r,v in g.items() if len({o[0] for o in v})>=2}
    print(school,'등장',len(occ),'서로 다른 낱말',len(g),'2개 학년도 이상',len(rep))
    pred=[r['단어'] for r in csv.DictReader(open('/home/claude/home/transfer-2027/schools/%s/predicted.csv'%('dankook' if school=='dk' else 'gachon'),encoding='utf-8-sig'))]
    pr={root(p):p for p in pred}
    for r,v in sorted(rep.items(),key=lambda kv:min(o[0] for o in kv[1])):
        seen=[];
        for o in sorted(v):
            k=(o[0],o[3][:2])
            if k not in seen: seen.append(k)
        print('%-15s %s %s'%(v[0][4][:15],' → '.join('%s %s'%(y[2:],k) for y,k in seen),'★' if r in pr else ''))
    print('예상목록 중 반복 낱말에 없는 것:',[p for r,p in pr.items() if r not in rep])
    json.dump({r:v for r,v in rep.items()},open('/home/claude/gen/%s_rep.json'%school,'w'),ensure_ascii=False)
