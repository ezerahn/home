import sys,json,re,io,contextlib;sys.path.insert(0,'/home/claude/gen')
with contextlib.redirect_stdout(io.StringIO()):
    import km_build1 as b1, km_build2 as b2, km_orig as ko
from km_data import KEY
D='/home/claude/home/transfer-2027/';N='①②③④';out=[]
sm={(e,n):(u,um,a,am) for e,n,u,um,a,am,w in b1.S}
for e,n,q,o in ko.V:
    u,um,a,am=sm[(e,n)];k=KEY[e][n-1]-1
    out.append({'id':'km-s-%s-%d'%(e.replace(' ',''),n),'type':'동의어','school':'kookmin','question':'[%s %d번 기출] 밑줄 친 말과 뜻이 가장 가까운 것: '%(e,n)+q.replace('++','**'),'choices':o,'answer':k,'explanation':'%s은(는) "%s"라는 뜻이고, 정답 %s은(는) "%s"입니다. (정답: 학교 정답표)'%(u,um,o[k],am)})
gm={(e,n):(w,f,cat,why) for e,n,a,w,f,cat,why in b1.G}
for e,n,q in ko.G:
    seg=re.findall(r'[①②③④] \+\+(.+?)\+\+',q);k=KEY[e][n-1]-1;w,f,cat,why=gm[(e,n)]
    out.append({'id':'km-g-%s-%d'%(e.replace(' ',''),n),'type':'문법','school':'kookmin','question':'[%s %d번 기출] 밑줄 친 부분 중 어법상 틀린 것: '%(e,n)+q.replace('++','**'),'choices':seg,'answer':k,'explanation':'%s → %s. %s: %s. (정답: 학교 정답표)'%(w,f,cat,why)})
for e,n,en,ko_,a,w,clue,kind in b2.B:
    k=KEY[e][n-1]-1;ans=re.sub(r'\s*[가-힣(~].*$','',a).strip();wr=[re.sub(r'\s*[가-힣(].*$','',x).strip() for x in w.split(', ')]
    ch=wr[:];ch.insert(k,ans)
    out.append({'id':'km-c-%s-%d'%(e.replace(' ',''),n),'type':'논리','school':'kookmin','question':'[%s %d번 기출] 빈칸에 알맞은 것: '%(e,n)+en.replace('___','_______'),'choices':ch,'answer':k,'explanation':'해석: %s 정답 %s. 단서(%s): %s. 오답 선지: %s. (정답: 학교 정답표, 선지 순서는 원문과 다를 수 있음)'%(ko_,a,kind,clue,w)})
json.dump(out,open(D+'schools/kookmin/practice.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
p=D+'common/practice.json';c=json.load(open(p,encoding='utf-8'))
for q in c:
    if q.get('type')=='동의어' and '**' not in q['question']:
        w=re.match(r'([A-Za-z]+)',q['explanation']).group(1);assert re.search(r'\b%s\b'%w,q['question']),w
        q['question']=re.sub(r'\b%s\b'%w,'**%s**'%w,q['question'],1)
json.dump(c,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
print(len(out),[ (x['id'],x['choices'],x['answer']) for x in out if x['type']=='논리'][:12])
