import pdfplumber,glob,re,json,subprocess,sys
D='/home/claude/'
EX=[('2017','dkold/2017/*(*).pdf',1),('2018','dkold/2018/1.*',0),('2019','dkold/2019/1.*',0),('2020','dkold/2020/5-1.*',0),('2021 오전','dkold/2021/4-1.*',0),('2021 오후','dkold/2021/4-2.*',0),('2022 오전','dkold/2022/*/4-1*',0),('2022 오후','dkold/2022/*/4-2*',0),
('2023 오전','dk/z2023/*1-1.*',0),('2023 오후','dk/z2023/*2-1.*',0),('2024 오전','dk/z2024/*1-1.*',0),('2024 오후','dk/z2024/*2-1.*',0),('2025 오전','dk/z2025/*1-1.*',0),('2025 오후','dk/z2025/*2-1.*',0),('2026 A형','dk/z2026/*1-1.*',0),('2026 B형','dk/z2026/*2-1.*',0)]
K=json.load(open(D+'dk/keys.json'))
C='①②③④'
out={}
for name,pat,_ in EX:
    fs=sorted(glob.glob(D+pat))
    if name=='2017': fs=[f for f in fs if '인문' in subprocess.run(['pdftotext','-l','2',f,'-'],capture_output=True,text=True).stdout[:400]]
    f=fs[0];raw=subprocess.run(['pdftotext','-raw',f,'-'],capture_output=True,text=True).stdout
    # key
    kk=name.replace(' ','_')
    if kk in K: key=K[kk][:10]
    else:
        m=re.search(r'문제번호 1 2 3 4 5 6 7 8 9 10\s*\n정 답 ((?:[①②③④] ?){10})',raw);key=[C.index(c)+1 for c in m.group(1).replace(' ','')]
    t=raw[raw.find('가장 가까운'):];e=t.find('※',5);t=t[:e]
    t='\n'.join(l for l in t.split('\n') if not re.match(r'\s*(- \d+ -|단국대학교.*|영어 \[.*|문제유형.*|DANKOOK.*|\(오전\)|\(오후\)|\s*)$',l))
    items={}
    for m in re.finditer(r'(?m)^(\d{1,2})\. (.*(?:\n(?!\d{1,2}\. ).*)*)',t):
        n=int(m.group(1));x=re.sub(r'\s+',' ',m.group(2));p=re.split(r'[①②③④]',x)
        if 1<=n<=10 and len(p)>=5 and n not in items: items[n]={'s':p[0].strip(),'o':[y.strip() for y in p[1:5]]}
    # underlines
    pdf=pdfplumber.open(f);und=[]
    for p in pdf.pages:
        ws=p.extract_words()
        stop=min([w['top'] for w in ws if ('어법' in w['text'] or '빈칸' in w['text']) and w['top']>60]+[9999])
        segs=[(l['x0'],l['x1'],l['top']) for l in p.lines if abs(l['top']-l['bottom'])<1]+[(r['x0'],r['x1'],r['top']) for r in p.rects if r['height']<2]
        segs=sorted(set((round(a),round(b),round(y)) for a,b,y in segs if b-a<250),key=lambda s:(s[2],s[0]))
        for x0,x1,y in segs:
            if y>stop: continue
            u=[w['text'] for w in ws if w['x1']>x0+2 and w['x0']<x1-2 and -3<=y-w['bottom']<=5]
            if u: und.append(' '.join(u))
        if stop<9999 and und: break
    for n in items: items[n]['a']=key[n-1]
    out[name]={'items':items,'und':und}
    print(name,len(items),len(und),und)
json.dump(out,open(D+'gen/dk_rec.json','w'),ensure_ascii=False,indent=0)
