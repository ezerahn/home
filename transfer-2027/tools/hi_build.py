
import sys,json,importlib,collections,os
n=int(sys.argv[1]);m=importlib.import_module(f'hi_s{n}')
SET=f'세트 {n}';C='①②③④';Q=[]
def add(no,typ,q,ch,ans,det,**kw):
    assert 1<=ans<=4 and len(ch)==4 and all(det.values()),(no,det)
    Q.append(dict(id=f'hongik-s{n}-{no}',type=typ,set=SET,no=no,question=q,choices=ch,answer=ans-1,explanation='',**kw,detail=det))
assert (len(m.V),len(m.E),len(m.B),len(m.R))==(10,8,10,12)
for i,(q,ch,an,ko,sj,why,trap,mem) in enumerate(m.V):
    assert q.count('**')==2 and all(f'{C[k]} ' in sj for k in range(4)),q
    add(1+i,'동의어',q,ch,an,{'해석':ko,'선지':sj,'왜 정답인가':why,'함정':trap,'기억할 것':mem})
for i,(q,an,ko,why,rest,trap,mem) in enumerate(m.E):
    assert all(f'**{c} ' in q for c in C) and q.count('**')==8,(11+i,q)
    assert all(c in rest for k,c in enumerate(C) if k!=an-1) and C[an-1] not in rest,(11+i,rest)
    add(11+i,'틀린 것',q,list(C),an,{'해석':ko,'왜 틀렸나':why,'나머지':rest,'함정':trap,'기억할 것':mem})
for i,(q,ch,an,ko,sj,gn,why,trap,mem) in enumerate(m.B):
    assert '______' in q
    add(19+i,'빈칸',q,ch,an,{'해석':ko,'선지':sj,'근거':gn,'왜 정답인가':why,'함정':trap,'기억할 것':mem})
for i,(pn,q,ch,an,ko,sj,gn,why,trap,mem) in enumerate(m.R):
    P,K=m.PASS[pn]
    add(29+i,'독해',q,ch,an,{'해석':ko,'선지':sj,'근거':gn,'왜 정답인가':why,'함정':trap,'기억할 것':mem},passage=P,passage_ko=K)
assert [r[0] for r in m.R]==[1]*3+[2]*3+[3]*3+[4]*3
for pn,(P,K) in m.PASS.items():print('지문',pn,len(P.split()),'단어')
for lo,hi in [(1,10),(11,18),(19,28),(29,40),(1,40)]:
    print(lo,hi,dict(sorted(collections.Counter(q['answer']+1 for q in Q if lo<=q['no']<=hi).items())))
path='/home/claude/home/transfer-2027/schools/hongik/practice.json'
old=[]
if os.path.exists(path):
    try:old=[q for q in json.load(open(path,encoding='utf-8')) if q.get('set')!=SET]
    except Exception:old=[]
ns=lambda q:(int(q['set'].split()[1]) if q.get('set','').startswith('세트') else 99,q.get('no',0))
allq=sorted(old+Q,key=ns)
json.dump(allq,open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1);print(len(allq),'문항 저장')
