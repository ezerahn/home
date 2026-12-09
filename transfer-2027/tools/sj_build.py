
import sys,json,importlib,collections
n=int(sys.argv[1]);a=importlib.import_module(f'sj_s{n}a');b=importlib.import_module(f'sj_s{n}b')
SET=f'세트 {n}';C='①②③④';Q=[]
def add(no,typ,q,ch,ans,det,**kw):
    assert 1<=ans<=4 and len(ch)==4 and all(det.values()),(no,det)
    Q.append(dict(id=f'sejong-s{n}-{no}',type=typ,set=SET,no=no,question=q,choices=ch,answer=ans-1,explanation='',**kw,detail=det))
assert (len(a.V),len(a.A),len(a.G),len(a.E),len(b.R))==(10,5,15,15,15)
for i,(q,ch,an,ko,sj,gn,why,trap,mem) in enumerate(a.V):
    assert '______' in q and all(f'{C[k]} ' in sj for k in range(4))
    add(1+i,'어휘',q,ch,an,{'해석':ko,'선지':sj,'근거':gn,'왜 정답인가':why,'함정':trap,'기억할 것':mem})
for i,(q,ch,an,rel,sub,trap,mem) in enumerate(a.A):
    assert all(' : ' in c for c in ch) and all(C[k] in sub for k in range(4))
    add(11+i,'유추',q+' 와 같은 관계는?',ch,an,{'관계':rel,'선지 대입':sub,'함정':trap,'기억할 것':mem})
for i,(q,ch,an,ko,full,rule,trap,mem) in enumerate(a.G):
    assert q.replace('______',ch[an-1])==full,(16+i,q.replace('______',ch[an-1]),full)
    add(16+i,'문법 빈칸',q,ch,an,{'해석':ko,'완성 문장':full,'규칙':rule,'함정':trap,'기억할 것':mem})
for i,(q,an,ko,why,rest,trap,mem) in enumerate(a.E):
    assert all(f'**{c} ' in q for c in C) and q.count('**')==8,(31+i,q)
    others=[c for k,c in enumerate(C) if k!=an-1]
    assert all(c in rest for c in others) and C[an-1] not in rest,(31+i,rest)
    add(31+i,'틀린 것',q,list(C),an,{'해석':ko,'왜 틀렸나':why,'나머지':rest,'함정':trap,'기억할 것':mem})
for i,(pn,q,ch,an,ko,sj,gn,why,trap,mem) in enumerate(b.R):
    P,K=b.PASS[pn]
    add(46+i,'독해',q,ch,an,{'해석':ko,'선지':sj,'근거':gn,'왜 정답인가':why,'함정':trap,'기억할 것':mem},passage=P,passage_ko=K)
assert [b.R[i][0] for i in range(15)]==[1]*3+[2]*4+[3]*4+[4]*4
for pn,(P,K) in b.PASS.items():print('지문',pn,len(P.split()),'단어')
for lo,hi in [(1,10),(11,15),(16,30),(31,45),(46,60),(1,60)]:
    print(lo,hi,dict(sorted(collections.Counter(q['answer']+1 for q in Q if lo<=q['no']<=hi).items())))
print('정답',''.join(C[q['answer']] for q in Q))
path='/home/claude/home/transfer-2027/schools/sejong/practice.json'
old=[q for q in json.load(open(path,encoding='utf-8')) if q.get('set')!=SET]
ns=lambda q:(int(q['set'].split()[1]) if q.get('set','').startswith('세트') else 99,q.get('no',0))
allq=sorted(old+Q,key=ns)
json.dump(allq,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1);print(len(allq),'문항 저장')
