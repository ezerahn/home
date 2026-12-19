import subprocess,os,json,shutil,sys
sys.path.insert(0,'/home/claude/gen')
from km_data import KEY
R='/home/claude/home/transfer-2027/schools/kookmin/';U='/mnt/user-data/uploads/'
am=[2]*10+[2.5]*4+[2.5,3,2.5,3]+[2.5]*8+[3,3]+[2.5]*3+[3,3]+[2.5,2.5]+[3,2.5]+[3,3,3]
p21=[2]*9+[2.5]*5+[2]+[2.5]*3+[3]*5+[2.5,2.5]+[3]*3+[2.5]*4+[3,3]+[2.5]*6
assert sum(am)==100 and sum(p21)==100 and len(am)==40 and len(p21)==40
items=[('2021-pm1','2021 오후1',U+'f8137353-2021__________1.pdf',KEY['2021 오후1'],p21),('2020-am','2020 오전',U+'89a2bbdc-2020__________.pdf',KEY['2020 오전'],am),('2020-pm','2020 오후',U+'a23aae84-2020__________.pdf',KEY['2020 오후'],None)]
base=R+'papers/';shutil.rmtree(base,ignore_errors=True);os.makedirs(base);out=[]
for pid,label,pdf,key,pts in items:
    d=base+pid+'/';os.makedirs(d)
    subprocess.run(['pdftoppm','-r','110','-gray','-jpeg','-jpegopt','quality=60',pdf,d+'p'],check=True,stderr=subprocess.DEVNULL)
    pg=sorted(os.listdir(d))
    for i,x in enumerate(pg,1): os.rename(d+x,d+'p%02d.jpg'%i)
    out.append({'id':pid,'label':label,'pages':len(pg),'key':''.join(map(str,key)),'pts':pts})
json.dump(out,open(R+'papers.json','w',encoding='utf-8'),ensure_ascii=False);print([(o['id'],o['pages']) for o in out])
