import re
OV=[("best explains the morality","동물과 인간의 도덕성을 가장 잘 설명한 문장은?"),
("which can describe the American city","지문에 따르면 미국의 도시를 가장 잘 묘사한 말은?"),
("NOT true about the American city","지문에 따르면 미국의 도시에 관해 맞지 않는 것은?"),
("why was fear especially important","지문에 따르면 옛날에 두려움이 특히 중요했던 이유는?"),
("NOT true about the photographs","글쓴이가 말한 사진에 관해 맞지 않는 것은?"),
("How does the author suggest we handle","글쓴이는 도움이 안 되는 생각과 감정을 어떻게 다루라고 하는가?"),
("NOT true about Julian Huxley","지문에 따르면 줄리언 헉슬리의 주장에 관해 맞지 않는 것은?"),
("What does Matin Clarkberg suggest","마틴 클라크버그는 결혼에서 남성의 전통적 역할에 관해 무엇이라고 말하는가?"),
("logical ground of the underlined part","지문에 따르면 밑줄 친 볼테르 주장의 논리적 근거는?"),
("primary criterion that distinguishes","지문에 따르면 SNS 중독을 정상적인 SNS 사용과 구별하는 가장 중요한 기준은?")]
BYTYPE={'동의어':'밑줄 친 부분과 뜻이 가장 가까운 것을 고르는 문제','어법 오류':'밑줄 친 네 곳 중 어법에 맞지 않는 것을 고르는 문제',
'어법 빈칸':'어법상 빈칸에 가장 알맞은 것을 고르는 문제','어법·표현 빈칸':'빈칸에 가장 알맞은 단어나 구를 고르는 문제','논리 빈칸':'글의 흐름상 빈칸에 가장 알맞은 단어나 구를 고르는 문제'}
def ask(stem,typ):
    if typ in BYTYPE: return BYTYPE[typ]
    s=stem
    for k,v in OV:
        if k.lower() in s.lower(): return v
    q=re.search(r'[“"]([^”"]+)[”"]',s);qq='“%s”'%q.group(1) if q else ''
    u=re.search(r'underlined\s*\(([A-E])\)',s);uu='(%s)'%u.group(1) if u else ''
    if re.search(r'order',s): return '(A), (B), (C)를 가장 알맞은 순서로 배열한 것은?'
    m=re.search(r'blanks \(([A-E])\) and \(([A-E])\)',s)
    if m: return '빈칸 (%s)와 (%s)에 가장 알맞은 것은?'%(m.group(1),m.group(2))
    m=re.search(r'blank \(([A-E])\)',s)
    if m: return '빈칸 (%s)에 가장 알맞은 것은?'%m.group(1)
    if re.search(r'blank',s): return '빈칸에 가장 알맞은 것은?'
    if re.search(r'least appropriate',s): return '밑줄 친 %s와 바꿔 쓰기에 가장 알맞지 않은 것은? (least = 가장 ~하지 않은)'%qq
    if re.search(r'refer to',s): return '밑줄 친 %s이(가) 가리키는 것은?'%qq
    if re.search(r'closest',s): return '밑줄 친 %s 뜻이 가장 가까운 것은?'%((uu+'와') if uu else '부분과')
    if re.search(r'Where would the below sentence',s): return '아래 문장이 들어갈 가장 알맞은 곳은?'
    if re.search(r'best paraphrases',s): return '지문에 따르면, 존 케이지의 음악관을 가장 잘 바꿔 말한 것은?'
    if re.search(r'NOT appropriate',s): return '밑줄 친 (A)~(D) 중 문맥에 맞지 않게 쓰인 낱말은?'
    if re.search(r'CANNOT be inferred',s): return '지문에서 추론할 수 없는 것은? (CANNOT)'
    if re.search(r'tone',s): return '글쓴이의 어조를 가장 잘 나타낸 말은?'
    if re.search(r'Why did the author mention',s): return '글쓴이가 %s을(를) 언급한 이유는?'%qq
    if re.search(r'initial expectation',s): return '연구자들이 처음에 예상했을 내용으로 알맞은 것은?'
    if re.search(r'NOT',s): return '지문 내용과 맞지 않는 것은? (NOT true)'
    if re.search(r'(?i)\btrue\b',s): return '지문 내용과 맞는 것은?'
    if re.search(r'inferred',s): return '지문에서 추론할 수 있는 것은?'
    if re.search(r'title',s): return '글의 제목으로 가장 알맞은 것은?'
    if re.search(r'summarizes',s): return '글의 요점을 가장 잘 요약한 것은?'
    if re.search(r'main idea',s): return '글의 요지로 알맞은 것은?'
    if re.search(r'topic',s): return '글의 주제로 알맞은 것은?'
    return stem
def stem(ws,qi):
    out=[]
    for w in ws[qi+1:qi+45]:
        t=w[5]
        if t[:1] in '①②③④' or re.fullmatch(r'\(\d\.\d\)',t): break
        out.append(t)
    return ' '.join(out)
