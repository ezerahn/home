import sys,re,json,subprocess,os,shutil,html,collections
sys.path.insert(0,'/home/claude/gen')
from kk_data import *
R='/home/claude/home/transfer-2027/schools/konkuk/';K='/home/claude/kk/'
YS=['2026','2025','2024','2023','2022'];CH='①②③④⑤'
norm=lambda w:re.sub(r'[^a-z0-9가-힣]','',re.sub(r'^\([a-e]\)','',w.lower()))
def words(pdf,pages):
    x=subprocess.run(['pdftotext','-bbox','-f',str(pages[0]),'-l',str(pages[1]),pdf,'-'],capture_output=True,text=True).stdout;out=[]
    for pi,pg in enumerate(re.split(r'<page ',x)[1:],1):
        W=float(re.search(r'width="([\d.]+)"',pg).group(1));H=float(re.search(r'height="([\d.]+)"',pg).group(1));ws=[]
        for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>',pg):
            ws.append([pi,float(m[1])/W,float(m[2])/H,float(m[3])/W,float(m[4])/H,html.unescape(m[5])])
        for c in (0,1):
            col=sorted([w for w in ws if (w[1]>=0.495)==bool(c)],key=lambda w:(w[2],w[1]));lines=[]
            for w in col:
                if lines and abs(w[2]-lines[-1][0][2])<0.006: lines[-1].append(w)
                else: lines.append([w])
            for ln in lines: out+=sorted(ln,key=lambda w:w[1])
    return out,H/W
def rect(line,kind,n):
    return {'p':line[0][0],'x':round(min(w[1] for w in line),4),'y':round(min(w[2] for w in line),4),'w':round(max(w[3] for w in line)-min(w[1] for w in line),4),'h':round(max(w[4] for w in line)-min(w[2] for w in line),4),'k':kind,'q':n}
def papers():
    out=[];base=R+'papers/';shutil.rmtree(base,ignore_errors=True);os.makedirs(base)
    for y in YS:
        d=base+y+'/';os.makedirs(d);f,l=PAGES[y]
        subprocess.run(['pdftoppm','-r','110','-gray','-jpeg','-jpegopt','quality=60','-f',str(f),'-l',str(l),K+y+'.pdf',d+'p'],check=True,stderr=subprocess.DEVNULL)
        pg=sorted(os.listdir(d))
        for i,x in enumerate(pg,1): os.rename(d+x,d+'p%02d.jpg'%i)
        out.append({'id':y,'label':y+' A형','pages':len(pg),'key':''.join(map(str,KEY[y])),'pts':PTS[y],'nc':5,'note':'건국대가 공개한 시험지를 쪽 그대로 넣었습니다. 학교가 정답표를 공개하지 않아 채점 기준은 직접 푼 답입니다. 확신이 낮은 문제는 채점 후 설명에 표시했습니다. 고른 답은 이 기기에 저장됩니다.'})
        ws,ar=words(K+y+'.pdf',PAGES[y]);nw=[norm(w[5]) for w in ws];qpos={}
        for i,w in enumerate(ws):
            mm=re.fullmatch(r'(\d{1,2})\.',w[5])
            if mm and 1<=int(mm[1])<=40 and (w[1]<0.12 or 0.495<=w[1]<0.58) and int(mm[1]) not in qpos: qpos[int(mm[1])]=i
        miss=[n for n in range(1,41) if n not in qpos]
        Q={};M=[];bad=[]
        for n,typ,ans,loc,sig,ev,note in D[y]:
            if n not in qpos: continue
            qi=qpos[n];Q[n]={'p':ws[qi][0],'c':int(ws[qi][1]>=0.495),'y':round(ws[qi][2]-0.004,4),'t':typ,'a':ans,'loc':loc,'note':note+(' (학교 정답표가 없어 직접 푼 답이고, 이 문제는 확신이 낮습니다.)' if (y,n) in UNSURE else ''),'ask':''}
            for kind,phs in (('s',sig),('e',ev)):
                for ph in phs:
                    toks=[x for x in (norm(x) for x in ph.split()) if x]
                    hits=[i for i in range(len(nw)-len(toks)+1) if all(nw[i+j]==toks[j] or (j==len(toks)-1 and nw[i+j].startswith(toks[j])) or (j==0 and nw[i+j].endswith(toks[j])) for j in range(len(toks)))]
                    hits=[h for h in hits if ws[h][0]==ws[qi][0] or abs(h-qi)<420]
                    if not hits: bad.append((n,ph));continue
                    h=min(hits,key=lambda h:abs(h-qi));line=[]
                    for w in ws[h:h+len(toks)]:
                        if line and (w[0]!=line[-1][0] or abs(w[2]-line[-1][2])>0.006 or (w[1]>=0.495)!=(line[-1][1]>=0.495)): M.append(rect(line,kind,n));line=[]
                        line.append(w)
                    if line: M.append(rect(line,kind,n))
        json.dump({'ar':round(ar,4),'cols':2,'q':Q,'m':M},open(d+'anno.json','w',encoding='utf-8'),ensure_ascii=False)
        print(y,len(pg),'q',len(Q),'m',len(M),'missing q',miss,'bad',bad)
    json.dump(out,open(R+'papers.json','w',encoding='utf-8'),ensure_ascii=False)
if __name__=='__main__': papers()
