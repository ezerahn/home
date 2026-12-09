import sys,json,importlib,collections,os
n=int(sys.argv[1]);m=importlib.import_module(f'cau_s{n}')
SET=f'세트 {n}';C='①②③④';Q=[]
def add(no,typ,q,ch,ans,det,**kw):
    assert 1<=ans<=4 and len(ch)==4 and all(det.values()),(no,det)
    Q.append(dict(id=f'cau-s{n}-{no}',type=typ,set=SET,no=no,question=q,choices=ch,answer=ans-1,explanation='',**kw,detail=det))
assert (len(m.V),len(m.D),len(m.E),len(m.B),len(m.L),len(m.R))==(7,2,3,8,6,14),(len(m.V),len(m.D),len(m.E),len(m.B),len(m.L),len(m.R))
for i,(q,ch,an,ko,sj,why,mem) in enumerate(m.V):
    assert q.count('**')==2,q
    add(1+i,'동의어',q,ch,an,{'해석':ko,'선지':sj,'왜 정답인가':why,'기억할 것':mem})
for i,(ch,an,sj,why,mem) in enumerate(m.D):
    assert all('A:' in c and 'B:' in c for c in ch)
    add(8+i,'대화 흐름','다음 대화 중 흐름이 가장 적절하지 않은 것은?',ch,an,{'선지':sj,'왜 정답인가':why,'기억할 것':mem})
for i,(q,an,ko,why,rest) in enumerate(m.E):
    assert all(f'**{c} ' in q for c in C[:3]) and q.count('**')==6 and q.endswith('No error.'),(10+i,q)
    add(10+i,'문법',q,['①','②','③','④ No error'],an,{'해석':ko,('왜 틀렸나' if an<4 else '왜 정답인가'):why,'나머지':rest})
for i,(q,ch,an,ko,sj,gn) in enumerate(m.B):
    assert '______' in q
    add(13+i,'빈칸',q,ch,an,{'해석':ko,'선지':sj,'근거':gn})
for i,(q,ch,an,ko,gn,trap) in enumerate(m.L):
    assert '(A) ______' in q and '(B) ______' in q and all(' — ' in c for c in ch),(21+i)
    add(21+i,'문단 빈칸',q,ch,an,{'해석':ko,'근거':gn,'함정':trap})
assert [r[0] for r in m.R]==[1,1,2,2,3,3,4,4,5,5,6,6,7,7]
for i,(pn,q,ch,an,gn,why,trap) in enumerate(m.R):
    P,K=m.PASS[pn]
    add(27+i,'독해',q,ch,an,{'근거':gn,'왜 정답인가':why,'함정':trap},passage=P,passage_ko=K)
print('지문 단어',[len(P.split()) for P,K in m.PASS.values()])
for lo,hi in [(1,7),(8,12),(13,20),(21,26),(27,40),(1,40)]:
    print(lo,hi,dict(sorted(collections.Counter(q['answer']+1 for q in Q if lo<=q['no']<=hi).items())))
path='/home/claude/home/transfer-2027/schools/cau/practice.json'
old=[]
if os.path.exists(path):
    try:old=[q for q in json.load(open(path,encoding='utf-8')) if q.get('set')!=SET]
    except Exception:old=[]
ns=lambda q:(int(q['set'].split()[1]) if q.get('set','').startswith('세트') else 99,q.get('no',0))
json.dump(sorted(old+Q,key=ns),open(path,'w',encoding='utf-8'),ensure_ascii=False,indent=1);print(len(old)+len(Q),'문항 저장')
