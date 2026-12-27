import importlib
import sys,re,json,subprocess,importlib,html
sys.path.insert(0,'/home/claude/gen')
import qtr
from gc_data import KEY
R='/home/claude/home/transfer-2027/schools/gachon/papers/'
norm=lambda w:re.sub(r'[^a-z0-9가-힣]','',re.sub(r'^\([a-e]\)','',w.lower()))
def words(pdf,pages):
    a=['pdftotext','-bbox']+(['-f',str(pages[0]),'-l',str(pages[1])] if pages else [])+[pdf,'-']
    x=subprocess.run(a,capture_output=True,text=True).stdout;out=[]
    for pi,pg in enumerate(re.split(r'<page ',x)[1:],1):
        W=float(re.search(r'width="([\d.]+)"',pg).group(1));H=float(re.search(r'height="([\d.]+)"',pg).group(1));ws=[]
        for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',pg):
            ws.append([pi,float(m[1])/W,float(m[2])/H,float(m[3])/W,float(m[4])/H,html.unescape(m[5])])
        for c in (0,1):
            col=sorted([w for w in ws if (w[1]>=0.49)==bool(c)],key=lambda w:(w[2],w[1]));lines=[]
            for w in col:
                if lines and abs(w[2]-lines[-1][0][2])<0.006: lines[-1].append(w)
                else: lines.append([w])
            for ln in lines: out+=sorted(ln,key=lambda w:w[1])
    return out
def rect(line,kind,n):
    return {'p':line[0][0],'x':round(min(w[1] for w in line),4),'y':round(min(w[2] for w in line),4),'w':round(max(w[3] for w in line)-min(w[1] for w in line),4),'h':round(max(w[4] for w in line)-min(w[2] for w in line),4),'k':kind,'q':n}
def build(mod):
    m=importlib.import_module('gca.'+mod);ws=words(m.PDF,m.PAGES);nw=[norm(w[5]) for w in ws];qpos={}
    for i,w in enumerate(ws):
        mm=re.fullmatch(r'(\d{1,2})\.',w[5])
        if mm and 1<=int(mm[1])<=40 and (w[1]<0.1 or 0.49<w[1]<0.56) and int(mm[1]) not in qpos and (int(mm[1])==1 or int(mm[1])-1 in qpos): qpos[int(mm[1])]=i
    assert len(qpos)==40,sorted(qpos)
    try: MORE=importlib.import_module('gca.m'+mod[1:]).MORE
    except ModuleNotFoundError: MORE={}
    Q={};M=[];bad=[]
    for n,typ,ans,loc,sig,ev,note in m.A:
        assert KEY[m.EX][n-1]==ans,(n,ans,KEY[m.EX][n-1])
        qi=qpos[n];Q[n]={'p':ws[qi][0],'c':int(ws[qi][1]>=0.49),'y':round(ws[qi][2]-0.004,4),'t':typ,'a':ans,'loc':loc,'note':note,'ask':qtr.ask(qtr.stem(ws,qi),typ)}
        if n in MORE: Q[n]['more']=MORE[n]
        for kind,phs in (('s',sig),('e',ev)):
            for ph in phs:
                toks=[x for x in (norm(x) for x in ph.split()) if x]
                hits=[i for i in range(len(nw)-len(toks)+1) if all(nw[i+j]==toks[j] or (j==len(toks)-1 and nw[i+j].startswith(toks[j])) or (j==0 and nw[i+j].endswith(toks[j])) for j in range(len(toks)))]
                hb=[h for h in hits if h<qi][-1:] if n>22 else [h for h in hits if qi<h<qpos.get(n+1,10**9)][:1]
                if not hb and n>22: hb=[h for h in hits if qi<h<qpos.get(n+1,10**9)][:1]
                if not hb: bad.append((n,ph,len(hits)));continue
                line=[]
                for w in ws[hb[0]:hb[0]+len(toks)]:
                    if line and (w[0]!=line[-1][0] or abs(w[2]-line[-1][2])>0.006 or (w[1]>=0.49)!=(line[-1][1]>=0.49)): M.append(rect(line,kind,n));line=[]
                    line.append(w)
                if line: M.append(rect(line,kind,n))
    json.dump({'ar':round(841/595,4),'cols':2,'q':Q,'m':M},open(R+m.PID+'/anno.json','w',encoding='utf-8'),ensure_ascii=False)
    print(mod,len(Q),len(M),'NOT FOUND:',bad)
if __name__=='__main__':
    for mod in sys.argv[1:]: build(mod)
