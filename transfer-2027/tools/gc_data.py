import re,collections
D='/home/claude/gc/'
def keys(f):
    out={};cur=None
    for l in open(D+f):
        m=re.search(r'정답표\s*(?:\(\s*([AB])\s*형\))?',l)
        if m: cur=m.group(1) or '';out[cur]={}
        for a,b,c in re.findall(r'(\d{1,2})\s+([1-4])\s+(\d\.\d)',l):
            out[cur][int(a)]=(int(b),float(c))
    return out
KEY={};PT={}
for y,f in (('2023','2023_a.txt'),('2024','2024_a.txt'),('2025','2025_a.txt'),('2026','2026_a.txt')):
    for t,d in keys(f).items():
        ex=(y+' '+t+'형').strip() if t else y
        KEY[ex]=[d[i][0] for i in range(1,41)];PT[ex]=[d[i][1] for i in range(1,41)]
QF={'2023 A형':'2023A','2023 B형':'2023B','2024 A형':'2024','2025':'2025','2026':'2026'}
def stems(ex):
    t=re.sub(r'\s+',' ',open(D+QF[ex]+'.r.txt').read());q={}
    for m in re.finditer(r'(?<!\d)(\d{2})\.\s((?:Which|What|According|Why|How|Where|Choose)[^?:]{5,220}[?:.])',t):
        n=int(m.group(1))
        if 23<=n<=40 and n not in q: q[n]=m.group(2)
    return q
def cls(h):
    if re.search(r'best fit|best place',h): return 'INSERT'
    if re.search(r'closest in meaning',h): return 'SYN'
    if re.search(r'blanks',h): return 'BLANKP'
    if re.search(r'blank',h): return 'BLANK'
    if re.search(r'CANNOT|NOT true|NOT be|not true|NOT mentioned|NOT',h) and not re.search(r'incorrect|appropriately',h): return 'NOT'
    if re.search(r'inferred|infer|imply|implied',h): return 'INFER'
    if re.search(r'title|main|summar|tone|purpose|topic|attitude',h): return 'MAIN'
    if re.search(r'true|correct',h) and not re.search(r'incorrect',h): return 'TRUE'
    if re.search(r'best place|best fit|inserted|order',h): return 'INSERT'
    if re.search(r'incorrect|NOT appropriate|inappropriate|not appropriate|contextually',h): return 'WRONG'
    return 'DETAIL'
LAB={'BLANK':'빈칸 1개','BLANKP':'빈칸 2개 짝','SYN':'밑줄 동의어','INFER':'추론 (can be inferred)','NOT':'불일치·추론할 수 없는 것','TRUE':'일치','MAIN':'제목·요지·어조','DETAIL':'세부 질문','WRONG':'쓰임이 틀린 낱말','INSERT':'문장 삽입·순서'}
def part(n): return 'S' if n<=8 else 'G1' if n<=11 else 'G2' if n<=14 else 'C' if n<=22 else 'R'
