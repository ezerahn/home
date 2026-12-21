import sys,re,json,glob,subprocess,importlib,html
sys.path.insert(0,'/home/claude/gen')
import qtr
R='/home/claude/home/transfer-2027/schools/dankook/papers/';KEY=json.load(open('/home/claude/dk/keys.json'))
norm=lambda w:re.sub(r'[^a-z0-9가-힣()]','',w.lower())
def words(pdf):
    x=subprocess.run(['pdftotext','-bbox',pdf,'-'],capture_output=True,text=True).stdout;out=[]
    for pi,pg in enumerate(re.split(r'<page ',x)[1:],1):
        W=float(re.search(r'width="([\d.]+)"',pg).group(1));H=float(re.search(r'height="([\d.]+)"',pg).group(1))
        for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',pg):
            out.append((pi,float(m[1])/W,float(m[2])/H,float(m[3])/W,float(m[4])/H,html.unescape(m[5])))
    return out
def build(mod):
    m=importlib.import_module('dka.'+mod);y,t=m.EX.split('_')
    pdf=glob.glob('/home/claude/dk/z%s/*인문계열*(%s)*문제.pdf'%(y,t))[0];ws=[w for w in words(pdf)];nw=[norm(w[5]) for w in ws]
    qpos={}
    for i,w in enumerate(ws):
        mm=re.fullmatch(r'(\d{2})\.',w[5])
        mm=mm or re.fullmatch(r'(\d)\.',w[5])
        if mm and 1<=int(mm[1])<=40 and w[1]<0.2 and int(mm[1]) not in qpos and (int(mm[1])==1 or int(mm[1])-1 in qpos): qpos[int(mm[1])]=i
    assert len(qpos)==40,sorted(qpos)
    Q={};M=[];bad=[]
    for n,typ,ans,loc,sig,ev,note in list(getattr(m,'A2',[]))+list(m.A):
        assert KEY[m.EX][n-1]==ans,(n,ans,KEY[m.EX][n-1])
        qi=qpos[n];Q[n]={'p':ws[qi][0],'y':round(ws[qi][2]-0.004,4),'t':typ,'a':ans,'loc':loc,'note':note,'ask':qtr.ask(qtr.stem(ws,qi),typ)}
        for kind,phs in (('s',sig),('e',ev)):
            for ph in phs:
                toks=[norm(x) for x in ph.split()];toks=[x for x in toks if x]
                hits=[i for i in range(len(nw)-len(toks)+1) if all(nw[i+j]==toks[j] or (j==len(toks)-1 and nw[i+j].startswith(toks[j])) or (j==0 and nw[i+j].endswith(toks[j])) for j in range(len(toks)))]
                lim=qpos.get(n+1,10**9) if typ=='순서 배열' else qi
                hb=[h for h in hits if h<lim] if n>20 else [h for h in hits if qi<h<qpos.get(n+1,10**9)][:1]
                if not hb: bad.append((n,ph,len(hits)));continue
                h=hb[-1];line=[]
                for w in ws[h:h+len(toks)]:
                    if line and (w[0]!=line[-1][0] or abs(w[2]-line[-1][2])>0.006): M.append(rect(line,kind,n));line=[]
                    line.append(w)
                if line: M.append(rect(line,kind,n))
    json.dump({'ar':round(841/595,4),'q':Q,'m':M},open(R+m.PID+'/anno.json','w',encoding='utf-8'),ensure_ascii=False)
    print(mod,len(Q),len(M),'NOT FOUND:',bad)
def rect(line,kind,n):
    return {'p':line[0][0],'x':round(min(w[1] for w in line),4),'y':round(min(w[2] for w in line),4),'w':round(max(w[3] for w in line)-min(w[1] for w in line),4),'h':round(max(w[4] for w in line)-min(w[2] for w in line),4),'k':kind,'q':n}
if __name__=='__main__':
    for mod in sys.argv[1:]: build(mod)
