import re,json,glob
D='/home/claude/dk/'
KEY=json.load(open(D+'keys.json'))
def stems(ex):
    t=open(D+ex+'_문제.raw.txt').read();t=re.sub(r'\n(?!\d{1,2}\.\s)',' ',t);q={}
    for m in re.finditer(r'(?m)^(\d{1,2})\.\s+(.*)',t):
        n=int(m.group(1))
        if 1<=n<=40 and n not in q: q[n]=m.group(2)
    return q
CONN=r'\b(However|Moreover|For example|In addition|Therefore|In other words|In summary|On the contrary|Instead|Thus|otherwise|nonetheless|Furthermore|In response|Since|If|when|Because|Despite|Rather|Thanks to|on the other hand|in addition|thus|For this)\b'
def cls(s):
    h=s.split('①')[0];o=s[len(h):]
    o=re.split(r'※|\s-\s\d+\s-|\s{2}단국',o)[0];o=o[:o.find('④')+45] if '④' in o else o
    if re.search(r'order',h): return 'ORDER'
    if re.search(r'best place',h): return 'INSERT'
    if re.search(r'NOT appropriate in the context|NOT correct',h): return 'ETC'
    if re.search(r'closest|least appropriate for the underlined',h): return 'SYN'
    if re.search(r'refer to|logical ground',h): return 'REF'
    if re.search(r'blanks',h): return 'CONNP' if re.search(CONN,o) else 'BLANKP'
    if re.search(r'blank',h): return 'CONN' if re.search(CONN,o) else 'BLANK'
    if re.search(r'NOT',h): return 'NOT'
    if re.search(r'(?i)which is true|TRUE',h): return 'TRUE'
    if re.search(r'(?i)topic|main idea|title|purpose|summary|best explains',h): return 'MAIN'
    return 'DETAIL'
LAB={'MAIN':'주제·요지·제목','TRUE':'일치 (true)','NOT':'불일치 (NOT true)','DETAIL':'세부 질문 (what, why, how)','BLANK':'빈칸 1개 (단어·구)','CONN':'빈칸 1개 (연결어)','BLANKP':'빈칸 (A)(B) 단어 짝','CONNP':'빈칸 (A)(B) 연결어 짝','SYN':'밑줄 뜻','REF':'밑줄이 가리키는 것','ORDER':'순서 배열','INSERT':'문장 삽입','ETC':'기타 (문맥·어법에 안 맞는 밑줄)'}
def items():
    for ex in KEY:
        q=stems(ex)
        for n in range(1,41):
            p='S' if n<=10 else 'G1' if n<=15 else 'G2' if n<=20 else 'R'
            yield ex,n,p,(cls(q[n]) if p=='R' else p),KEY[ex][n-1]
