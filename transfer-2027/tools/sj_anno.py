import sys,re,json,subprocess,os,html,importlib,shutil,csv,io
sys.path.insert(0,'/home/claude/gen')
R='/home/claude/home/transfer-2027/schools/sejong/';S='/home/claude/sj3/'
PAPERS=[(y,y,y) for y in ['2026','2025','2024','2023']]
SCAN=set()
UNSURE={('2023',44)}
ASK={'어휘':'문장의 빈칸에 뜻이 맞는 낱말을 고르는 문제 (Part I · 2.8점, 틀리면 -0.7)','유추':'제시된 두 낱말의 관계와 같은 관계인 쌍을 고르는 문제 (Part II · 3.8점, 틀리면 -0.95)','문법 빈칸':'빈칸에 어순과 문법이 맞는 표현을 고르는 문제 (Part III · 3.2점, 틀리면 -0.8)','틀린 것':'밑줄 네 곳 가운데 문법상 틀린 곳을 고르는 문제 (Part IV · 2.8점, 틀리면 -0.7)','독해':'지문을 읽고 답하는 문제 (Part V · 4.2점, 틀리면 -1.05)'}
norm=lambda w:re.sub(r'[^a-z0-9가-힣]','',w.lower())
def order(ws):
    out=[]
    for p in sorted({w[0] for w in ws}):
        for c in (0,1):
            col=sorted([w for w in ws if w[0]==p and (w[1]>=0.495)==bool(c)],key=lambda w:(w[2],w[1]));lines=[]
            for w in col:
                if lines and abs(w[2]-lines[-1][0][2])<0.006: lines[-1].append(w)
                else: lines.append([w])
            for ln in lines: out+=sorted(ln,key=lambda w:w[1])
    return out
def words_pdf(pdf):
    x=subprocess.run(['pdftotext','-bbox',pdf,'-'],capture_output=True,text=True).stdout;ws=[]
    for pi,pg in enumerate(re.split(r'<page ',x)[1:],1):
        W=float(re.search(r'width="([\d.]+)"',pg).group(1));H=float(re.search(r'height="([\d.]+)"',pg).group(1))
        for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',pg):
            ws.append([pi,float(m[1])/W,float(m[2])/H,float(m[3])/W,float(m[4])/H,html.unescape(m[5])])
    return order(ws),H/W
def words_ocr(pdf,key):
    cache=S+key+'.ocr.json'
    if os.path.exists(cache): d=json.load(open(cache));return order(d['ws']),d['ar']
    tmp='/tmp/ocr_'+key;shutil.rmtree(tmp,ignore_errors=True);os.makedirs(tmp)
    subprocess.run(['pdftoppm','-r','250','-gray','-png',pdf,tmp+'/p'],check=True,stderr=subprocess.DEVNULL);ws=[];ar=1.414
    for pi,f in enumerate(sorted(os.listdir(tmp)),1):
        t=subprocess.run(['tesseract',tmp+'/'+f,'-','--psm','3','-l','eng','tsv'],capture_output=True,text=True).stdout
        rows=[r.split('\t') for r in t.split('\n')[1:] if r.count('\t')>=11]
        pg=[r for r in rows if r[0]=='1'][0];W,H=float(pg[8]),float(pg[9]);ar=H/W
        for r in rows:
            if r[0]=='5' and r[11].strip(): ws.append([pi,float(r[6])/W,float(r[7])/H,(float(r[6])+float(r[8]))/W,(float(r[7])+float(r[9]))/H,r[11].strip()])
    json.dump({'ws':ws,'ar':ar},open(cache,'w'));return order(ws),ar
HEAD={k:0.30 for k in ['2026','2025','2024','2023']};FIRSTSET={k:46 for k in ['2026','2025','2024','2023']}
NOTE='세종대가 공개한 인문계 A형 시험지를 쪽 그대로 넣었습니다. 학교가 정답표를 공개하지 않아 채점 기준은 직접 푼 답입니다. 배점은 문제지 그대로(200점 만점)이고, 실제 시험처럼 틀린 문제는 배점의 1/4을 깎고 안 푼 문제는 0점으로 계산합니다. 고른 답은 이 기기에 저장됩니다.'
def pts(key): return [2.8]*10+[3.8]*5+[3.2]*15+[2.8]*15+[4.2]*15
def rect(line,kind,n):
    return {'p':line[0][0],'x':round(min(w[1] for w in line),4),'y':round(min(w[2] for w in line),4),'w':round(max(w[3] for w in line)-min(w[1] for w in line),4),'h':round(max(w[4] for w in line)-min(w[2] for w in line),4),'k':kind,'q':n}
def build(only=None):
    out=[];os.makedirs(R+'papers',exist_ok=True)
    for pid,label,key in PAPERS:
        try: m=importlib.import_module('sja.h'+pid)
        except ModuleNotFoundError: continue
        d=R+'papers/'+pid+'/'
        if not os.path.exists(d+'p01.jpg'):
            os.makedirs(d,exist_ok=True)
            subprocess.run(['pdftoppm','-r','110','-gray','-jpeg','-jpegopt','quality=60',S+key+'.pdf',d+'p'],check=True,stderr=subprocess.DEVNULL)
            for i,x in enumerate(sorted(f for f in os.listdir(d) if f.startswith('p-') or re.match(r'p-?\d+\.jpg',f)),1): os.rename(d+x,d+'p%02d.jpg'%i)
        npg=len([f for f in os.listdir(d) if f.endswith('.jpg')])
        out.append({'id':pid,'label':label+'학년도','pages':npg,'key':''.join(str(a[2]) for a in sorted(m.A)),'pts':pts(key),'neg':0.25,'note':NOTE})
        if only and pid not in only: continue
        ws,ar=(words_ocr if key in SCAN else words_pdf)(S+key+'.pdf',*( [key] if key in SCAN else []));ws=[w for w in ws if norm(w[5])];nw=[norm(w[5]) for w in ws];qpos={}
        for i,w in enumerate(ws):
            mm=re.fullmatch(r'(\d{1,2})[.,]',w[5])
            if mm and 1<=int(mm[1])<=60 and (w[1]<0.115 or 0.495<=w[1]<0.56) and int(mm[1]) not in qpos and not (w[0]==1 and w[1]<0.495 and w[2]<HEAD.get(key,0)): qpos[int(mm[1])]=i
        Q={};M=[];bad=[];FIX=getattr(m,'POS',{})
        for row in sorted(m.A):
            n,typ,ans,loc,sig,ev,note,more=row[:8];ask=row[8] if len(row)>8 else ASK.get(typ,'')
            if n in FIX: p,c,y=FIX[n];qi=min(range(len(ws)),key=lambda i:(ws[i][0]!=p)*9+((ws[i][1]>=0.495)!=bool(c))*9+abs(ws[i][2]-y))
            elif n in qpos: qi=qpos[n];p,c,y=ws[qi][0],int(ws[qi][1]>=0.495),ws[qi][2]
            else: bad.append(('NOPOS',n));continue
            Q[n]={'p':p,'c':c,'y':round(y-0.004,4),'t':typ,'a':ans,'loc':loc,'note':note+(' (학교 정답표가 없어 직접 푼 답이고, 이 문제는 확신이 낮습니다.)' if (pid,n) in UNSURE else ''),'ask':ask,'more':more}
            for kind,phs in (('s',sig),('e',ev)):
                for ph in phs:
                    toks=[x for x in (norm(x) for x in ph.split()) if x]
                    hits=[i for i in range(len(nw)-len(toks)+1) if all(nw[i+j]==toks[j] or (j==len(toks)-1 and nw[i+j].startswith(toks[j])) or (j==0 and nw[i+j].endswith(toks[j])) or (len(toks[j])>=4 and (nw[i+j].endswith(toks[j]) or nw[i+j].startswith(toks[j]))) for j in range(len(toks)))]
                    if n<FIRSTSET.get(pid,16): hits=[h for h in hits if -15<=h-qi<160]
                    if not hits: bad.append((n,ph));continue
                    h=min(hits,key=lambda h:abs(h-qi));line=[]
                    for w in ws[h:h+len(toks)]:
                        if line and (w[0]!=line[-1][0] or abs(w[2]-line[-1][2])>0.006 or (w[1]>=0.495)!=(line[-1][1]>=0.495)): M.append(rect(line,kind,n));line=[]
                        line.append(w)
                    if line: M.append(rect(line,kind,n))
        json.dump({'ar':round(ar,4),'cols':2,'q':Q,'m':M},open(d+'anno.json','w',encoding='utf-8'),ensure_ascii=False)
        print(pid,'pages',npg,'q',len(Q),'m',len(M),'bad',bad)
    json.dump(out,open(R+'papers.json','w',encoding='utf-8'),ensure_ascii=False)
def probe():
    for pid,label,key in PAPERS:
        ws,ar=(words_ocr if key in SCAN else words_pdf)(S+key+'.pdf',*( [key] if key in SCAN else []));qpos={}
        for i,w in enumerate(ws):
            mm=re.fullmatch(r'(\d{1,2})[.,]',w[5])
            if mm and 1<=int(mm[1])<=60 and (w[1]<0.115 or 0.495<=w[1]<0.56) and int(mm[1]) not in qpos and not (w[0]==1 and w[1]<0.495 and w[2]<HEAD.get(key,0)): qpos[int(mm[1])]=i
        print(pid,len(ws),'ar',round(ar,3),'missing',[n for n in range(1,61) if n not in qpos],'order ok',all(qpos[a]<qpos[b] for a,b in zip(sorted(qpos),sorted(qpos)[1:])))
if __name__=='__main__':
    probe() if sys.argv[1:]==['probe'] else build(sys.argv[1:] or None)
