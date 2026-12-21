import re,sys
sys.path.insert(0,'/home/claude/gen')
from dka.a2026A import A as AA
EX='2026_B형';PID='2026-2'
MAP={21:25,22:26,23:27,24:28,25:29,26:30,27:21,28:22,29:23,30:24,31:35,32:36,33:37,34:38,35:39,36:40,37:31,38:32,39:33,40:34}
def opts(ex):
    t=open('/home/claude/dk/%s_문제.raw.txt'%ex).read()
    t=re.sub(r'\n- \d+ -\n+단국대학교 2026학년도 편입학모집\n+문제유형 \([AB]형\)\n',' ',t);o={}
    for m in re.finditer(r'(?m)^((?:2[1-9]|3\d|40))\. (.*(?:\n(?!\d{2}\. |※).*){0,12})',t):
        x=re.sub(r'\s+',' ',m.group(2));x=re.split(r' - \d+ -| 단국대학교',x)[0] if x.count('④') and (' - ' in x.split('④')[-1] or '단국대학교' in x.split('④')[-1]) else x;p=re.split(r'[①②③④]',x)
        if len(p)>=5 and int(m.group(1)) not in o: o[int(m.group(1))]=[re.sub(r'\W','',y.lower())[:40] for y in p[1:5]]
    return o
oa,ob=opts('2026_A형'),opts('2026_B형');C='①②③④';ad={x[0]:x for x in AA};A=[]
for b in range(21,41):
    a=MAP[b];n,typ,ans,loc,sig,ev,note=ad[a]
    perm={i:ob[b].index(oa[a][i]) for i in range(4)}
    note2=''.join(C[perm[C.index(ch)]] if ch in C else ch for ch in note)
    A.append((b,typ,perm[ans-1]+1,loc,sig,ev,note2))
# ---- 1~20번: 같은 문장을 찾아 번호만 옮김
import json
from dka.a2026A import A2 as AA2
def blocks(ex):
    t=open('/home/claude/dk/%s_문제.raw.txt'%ex).read();t=t[:t.find('※ 다음 글을 읽고')];o={}
    for m in re.finditer(r'(?m)^(\d{1,2})\. (.*(?:\n(?!\d{1,2}\. ).*){0,8})',t):
        n=int(m.group(1))
        if 1<=n<=20 and n not in o: o[n]=re.sub(r'[^a-z]','',re.sub(r'[①②③④]','',m.group(2)).lower())[:45]
    return o
ba,bb=blocks('2026_A형'),blocks('2026_B형');KB=json.load(open('/home/claude/dk/keys.json'))['2026_B형'];A2=[];miss=[]
inv={v:k for k,v in bb.items()}
for n,typ,ans,loc,sig,ev,note in AA2:
    b=inv.get(ba.get(n))
    if b is None: miss.append(n);continue
    if (n<=10)!=(b<=10) or (11<=n<=15)!=(11<=b<=15): miss.append(n);continue
    A2.append((b,typ,KB[b-1],loc,sig,ev,note))
A2.sort();print('2026B 1-20 mapped',len(A2),'miss',miss,[(x[0],x[2]) for x in A2][:20])
