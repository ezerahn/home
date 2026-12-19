import subprocess,glob,os,json,shutil,sys
sys.path.insert(0,'/home/claude/gen')
R='/home/claude/home/transfer-2027/schools/'
def build(sid,items):
    out=[];base=R+sid+'/papers/';shutil.rmtree(base,ignore_errors=True);os.makedirs(base)
    for pid,label,pdf,f,l,key,pts in items:
        d=base+pid+'/';os.makedirs(d)
        a=['pdftoppm','-r','110','-gray','-jpeg','-jpegopt','quality=60']
        if f: a+=['-f',str(f),'-l',str(l)]
        subprocess.run(a+[pdf,d+'p'],check=True,stderr=subprocess.DEVNULL)
        pg=sorted(os.listdir(d));
        for i,x in enumerate(pg,1): os.rename(d+x,d+'p%02d.jpg'%i)
        out.append({'id':pid,'label':label,'pages':len(pg),'key':''.join(map(str,key)),'pts':pts})
    json.dump(out,open(R+sid+'/papers.json','w',encoding='utf-8'),ensure_ascii=False)
    print(sid,[(o['id'],o['pages']) for o in out])
import json as J
dk=J.load(open('/home/claude/dk/keys.json'));dp=[2]*30+[4]*10
def dkf(y,t): return glob.glob('/home/claude/dk/z%s/*인문계열*(%s)*문제.pdf'%(y,t))[0]
build('dankook',[('%s-%s'%(y,i),'%s %s'%(y,t),dkf(y,t),None,None,dk['%s_%s'%(y,t)],dp) for y,ts in (('2026',('A형','B형')),('2025',('오전','오후')),('2024',('오전','오후')),('2023',('오전','오후'))) for i,t in enumerate(ts,1)])
from gc_data import KEY,PT
g='/home/claude/gc/'
build('gachon',[('2026','2026',g+'2026_q.pdf',None,None,KEY['2026'],PT['2026']),('2025','2025',g+'2025_q.pdf',None,None,KEY['2025'],PT['2025']),
 ('2024-A','2024 A형',g+'2024_q.pdf',1,10,KEY['2024 A형'],PT['2024 A형']),('2024-B','2024 B형',g+'2024_q.pdf',11,20,KEY['2024 B형'],PT['2024 B형']),
 ('2023-A','2023 A형',g+'2023A_q.pdf',None,None,KEY['2023 A형'],PT['2023 A형']),('2023-B','2023 B형',g+'2023B_q.pdf',None,None,KEY['2023 B형'],PT['2023 B형'])])
