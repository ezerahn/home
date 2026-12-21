import pdfplumber,re,json,subprocess,sys,glob,olefile,zlib,struct
sys.path.insert(0,'/home/claude/gen')
from gc_data import KEY as GK
O='/home/claude/gcold/';G='/home/claude/gc/';P='/tmp/claude-tool-results/d294199d-a54f-504e-8b35-465774f851c8/project-files/'
C='①②③④'
def raw(f,pg=None):
    a=['pdftotext','-raw']+(['-f',str(pg[0]),'-l',str(pg[1])] if pg else [])+[f,'-'];return subprocess.run(a,capture_output=True,text=True).stdout
def keypdf(f,page=None):
    t=raw(f,page);k={}
    for l in t.split('\n'):
        m=re.findall(r'(\d{1,2}) ([1-4①②③④])(?: \d\.\d)?(?= |$)',l)
        for n,a in m:
            n=int(n)
            if 1<=n<=40 and n not in k: k[n]=C.index(a)+1 if a in C else int(a)
    assert len(k)==40,(f,len(k));return [k[i] for i in range(1,41)]
def hwptext(f):
    o=olefile.OleFileIO(f);d=zlib.decompress(o.openstream('BodyText/Section0').read(),-15);i=0;out=[]
    while i<len(d):
        h=struct.unpack('<I',d[i:i+4])[0];tag=h&0x3ff;size=(h>>20)&0xfff;i+=4
        if size==0xfff: size=struct.unpack('<I',d[i:i+4])[0];i+=4
        if tag==67: out.append(''.join(c for c in d[i:i+size].decode('utf-16le','ignore') if c>=' ' and not '\u4e00'<=c<='\u9fff').strip())
        i+=size
    return out
def keyhwp(f,which):
    t=hwptext(f);s=' | '.join(t);parts=re.split(r'정답표',s)[1:];p=parts[which];c=[x.strip() for x in p.split('|')];k={}
    for j in range(len(c)-2):
        if re.fullmatch(r'\d{1,2}',c[j]) and re.fullmatch(r'[1-4]',c[j+1]) and re.fullmatch(r'\d\.\d',c[j+2]): k.setdefault(int(c[j]),int(c[j+1]))
    assert len(k)==40,len(k);return [k[i] for i in range(1,41)]
def unders(f,pg=None):
    pdf=pdfplumber.open(f);u=[]
    pages=pdf.pages if not pg else pdf.pages[pg[0]-1:pg[1]]
    for p in pages[:3]:
        ws=p.extract_words();W=p.width
        segs=[(l['x0'],l['x1'],l['top']) for l in p.lines if abs(l['top']-l['bottom'])<1]+[(r['x0'],r['x1'],r['top']) for r in p.rects if r['height']<2]
        segs=sorted(set((round(a),round(b),round(y)) for a,b,y in segs if 6<b-a<200),key=lambda s:(s[0]>W/2,s[2],s[0]))
        for x0,x1,y in segs:
            w=[x['text'] for x in ws if x['x1']>x0+2 and x['x0']<x1-2 and -3<=y-x['bottom']<=5]
            if w: u.append(' '.join(w))
    return u
def parse(t):
    for a,b in zip('➀➁➂➃','①②③④'): t=t.replace(a,b)
    t=re.sub(r'(?m)^\s*- ?\d+ ?-\s*$','',t)
    secs=re.split(r'\n\s*※ ',t);items={};nb=0
    for s in secs:
        h=re.sub(r'\s+',' ',s[:160])
        if 'closest in' in h: kind='syn'
        elif re.search(r'appropriate (word|for)|appropriate for the blank',h) and 'translation' not in h and 'Read the' not in h: nb+=1;kind='blank%d'%nb
        else: continue
        for m in re.finditer(r'(?m)^(\d{1,2})\. (.*(?:\n(?!\d{1,2}\. ).*)*)',s):
            n=int(m.group(1));x=re.sub(r'\s+',' ',m.group(2));p=re.split(r'[①②③④]',x)
            if len(p)>=5 and n not in items: items[n]={'k':kind,'s':p[0].strip(),'o':[re.sub(r'\(\d\.\d\)','',y).strip() for y in p[1:5]]}
    return items
MAN={('2012',1):'compatible',('2012',2):'testimony',('2012',3):'layman',('2013 A형',2):'insipid',('2013 A형',4):'pivotal',('2013 A형',5):'disdain',('2013 B형',1):'retarding',('2013 B형',2):'deficiency',('2014 A형',1):'obsolete',('2014 A형',2):'underhand',('2014 A형',3):'ingrained',('2014 A형',4):'immaculate',('2014 A형',5):'implements'}
EX=[('2012',O+'3a5dc578.pdf',None,lambda:keypdf(O+'dc577f68.pdf')),
('2013 A형',O+'8963bb3e.pdf',None,lambda:keypdf(O+'b979dbaa.pdf')),('2013 B형',O+'8cc98012.pdf',None,lambda:keypdf(O+'305c6731.pdf')),
('2014 A형',O+'46f45703.pdf',None,lambda:keypdf(O+'bf4c0263.pdf')),('2014 B형',O+'97b2a8f6.pdf',None,lambda:keypdf(O+'c17361e1.pdf')),
('2015 A형',O+'d426e265.pdf',None,lambda:keypdf(O+'7e7f23b6.pdf')),('2015 B형',O+'b8e867bc.pdf',None,lambda:keypdf(O+'2a66359c.pdf')),
('2016 1차',O+'80d6259e.pdf',None,lambda:keypdf(O+'0208ac26.pdf')),('2016 2차',O+'1986206b.pdf',None,lambda:keypdf(O+'6e660319.pdf')),
('2017 B형',O+'5df20550.pdf',None,lambda:keypdf(O+'4a0b75be.pdf')),('2017 C형',O+'59a65e88.pdf',None,lambda:keypdf(O+'ad4e0203.pdf')),
('2018 A형',O+'8e17321f.pdf',None,lambda:keypdf(O+'bdfd9e67.pdf')),('2018 B형',O+'543cf10f.pdf',None,lambda:keypdf(O+'3a0f0fe4.pdf')),
('2019 A형',O+'0d39b3c9.pdf',None,lambda:keypdf(O+'14decbff.pdf')),('2019 C형',O+'3fdff41d.pdf',None,lambda:keyhwp(glob.glob(P+'*0bfd1579*')[0],0)),
('2020 B형','hwp:e2ee8713',None,lambda:keyhwp(glob.glob(P+'*ee9f4c86*')[0],0)),('2020 C형','hwp:8f41a635',None,lambda:keyhwp(glob.glob(P+'*ee9f4c86*')[0],1)),
('2021 A형',O+'d7a7a2de.pdf',None,lambda:keypdf(O+'a974a18b.pdf',(1,1))),('2021 B형',O+'a9b27f7b.pdf',None,lambda:keypdf(O+'a974a18b.pdf',(2,2))),
('2023 A형',G+'2023A_q.pdf',None,None),('2023 B형',G+'2023B_q.pdf',None,None),('2024 A형',G+'2024_q.pdf',(1,10),None),('2024 B형',G+'2024_q.pdf',(11,20),None),('2025',G+'2025_q.pdf',None,None),('2026',G+'2026_q.pdf',None,None)]
if __name__=='__main__':
    print(list(GK.keys()) if isinstance(GK,dict) else type(GK))
    out={}
    for name,f,pg,kf in EX:
        try:
            if f.startswith('hwp:'): t=open(O+f[4:]+'.hwp.txt').read();u={'e2ee8713':['invaluable tips','aversion','offset','smug','stanched','in hibernation'],'8f41a635':['compiles','exigency','baring','dreary','regaled','extortion']}[f[4:]]
            else: t=raw(f,pg);u=unders(f,pg)
            it=parse(t);key=kf() if kf else GK[name]
            i=0;cl=lambda w:re.sub(r'[.,;:’\'"]+$','',w)
            for n in sorted(k for k in it if it[k]['k']=='syn'):
                got=[]
                while i<len(u) and not re.match(r'[①②③④]',u[i]) and cl(u[i]) in it[n]['s'] and len(got)<3: got.append(cl(u[i]));i+=1
                it[n]['u']=' '.join(got) or MAN.get((name,n),'')
            for n in it: it[n]['a']=key[n-1]
            out[name]={'items':it,'und':u,'key':key}
            syn=[n for n in it if it[n]['k']=='syn'];bl=[n for n in it if it[n]['k'].startswith('blank')]
            print(name,'syn',[(n,it[n]['u']) for n in syn],'blank',bl[0],bl[-1],len(bl))
        except Exception as e: print(name,'ERR',repr(e)[:200])
    json.dump(out,open('/home/claude/gen/gc_rec.json','w'),ensure_ascii=False)
