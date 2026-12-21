import sys,collections;sys.path.insert(0,'/home/claude/gen')
from dka import a2026A,a2025AM,a2025PM
S='/home/claude/home/transfer-2027/schools/dankook/reading.md';MK='\n## 유형별 근거 위치 (2025 오전·오후, 2026학년도 60문제)'
rows=[(m.EX.replace('_',' ').replace(' A형',''),)+x for m in (a2026A,a2025AM,a2025PM) for x in m.A]
N='①②③④';G=collections.OrderedDict()
grp=lambda t:'빈칸' if t.startswith('빈칸') else '밑줄 뜻·근거' if t.startswith('밑줄') else t
for r in rows: G.setdefault(grp(r[2]),[]).append(r)
order=['주제·요지','일치','불일치','세부 질문','빈칸','연결어 짝','순서 배열','밑줄 뜻·근거']
TIP={'주제·요지':'''- **첫 문장(또는 첫 두 문장)이 근거인 문제가 12문제 중 7문제**입니다. 2026 21·25·29·37번, 2025 오후 26·28·38번
- 나머지는 방향이 바뀌는 말 뒤(though, discovered that)가 2문제, 문단마다 첫 문장을 모으는 문제가 3문제(first ~ second ~, 이론 두 개, 비유 두 번)
- 읽는 순서: 첫 문장 → though, however, but이 있으면 그 뒤 → 각 문단 첫 문장
- 오답은 한 문단의 내용만 가리키는 선지가 가장 많았습니다''',
'일치':'''- 정답 근거는 첫 문단 3문제, 중간 6문제, 마지막 문단 3문제로 **위치에 쏠림이 없습니다**. 선지의 핵심어로 지문을 찾아가야 합니다
- 정답은 지문 문장을 거의 그대로 옮기거나(2026 36번, 2025 오전 34번) 뒤집어 말한 것입니다(never forgets → always remembers, fats를 빨리 못 태움 → sugars를 더 빨리 태움)
- **오답 세 개에는 never, always, everyone, only, identical, most important 같은 딱 잘라 말하는 말**이 들어 있었습니다. 지문의 rather than only, not the sole, some과 대조합니다''',
'불일치':'''- 정답(틀린 선지)이 만들어진 방식 10문제: **반대말로 뒤집기 6**(hold ↔ don't hold, reflect ↔ not a reflection, easy ↔ not easy, regret ↔ positive, natural ↔ factitious, 공격 대상 ↔ 지혜), only나 내용을 덧붙이기 1, 주체·꾸미는 말의 자리 바꾸기 2, 맞는 말에 틀린 말 붙이기 1
- 근거 위치는 마지막 문장·문단 3, 중간 7로 흩어져 있습니다
- 나머지 세 선지는 지문을 다른 말로 옮긴 것이라, 선지에서 not, 반대말, only를 먼저 찾는 편이 빠릅니다''',
'세부 질문':'''- 4문제 모두 **질문의 핵심어(ancient times, unhelpful thoughts, traditional role, describe the American city)를 지문에서 찾으면 그 문장이나 바로 뒤가 답**이었습니다
- 정답은 한두 단어만 바꿔 옮깁니다(life-or-death → life-threatening, without fighting → without resistance)''',
'빈칸':'''- 9문제 중 **4문제는 빈칸 바로 뒤**(which절, 세미콜론, so절, 뜻풀이)에, 5문제는 빈칸이 있는 문장 안(and로 나란한 말, not opposites, if절, 앞뒤 절의 대비)에 근거가 있었습니다
- 문법으로 풀리는 빈칸도 있습니다: 2025 오전 37번(if it were → would not have p.p.), 27번(빈칸 뒤가 -ing)
- 빈칸 (A)(B) 단어 짝은 쉬운 쪽 하나로 반대말 선지를 먼저 지웁니다(at risk of food _____ → abundance 탈락)''',
'연결어 짝':'''- 4문제 모두 **빈칸의 앞 문장과 뒤 문장만 비교**하면 풀립니다. 같은 말 다시 하기(In other words), 사례(For example), 반대(However, Although), 문제 → 대응(In response), 대신(Instead)
- 결정적 단서가 빈칸 뒤에 있는 경우: Ideally 뒤의 "Of course, this is impossible", For example 뒤의 당뇨 환자 사례
- 쉬운 빈칸 하나로 선지를 줄입니다. 2026 35번은 (B)가 사례라는 것만 알아도 ①이 남습니다''',
'순서 배열':'''- 2문제 모두 조각의 첫 단어가 단서입니다: Ever since then, Also, Instead of, How do we choose between **them**
- 대명사(them, then)가 가리키는 말이 앞 조각에 있어야 합니다
- 마지막 조각은 뒤에 이어지는 문장(That way, Since they are cheap and popular)과 맞춰 봅니다''',
'밑줄 뜻·근거':'''- 밑줄 뜻 5문제: 밑줄 문장 안의 짝(undo + assumptions, for all + regardless of)이나 **같은 내용을 되풀이하는 다른 문장**(assertively → dominantly)에서 답이 나옵니다
- 2026 28번처럼 least(가장 맞지 않는 것)를 묻기도 합니다
- 밑줄이 가리키는 것·근거 2문제: this + 명사는 바로 앞 문장, 인용문의 근거는 인용 바로 앞 문장들'''}
s=MK+'''
- 2025학년도 오전·오후, 2026학년도(A형 기준, B형은 같은 문제)의 독해 60문제를 한 문제씩 풀어 근거 위치를 적은 것입니다. 정답은 학교 정답표, 근거 위치와 설명은 제 분석입니다
- **기출 시험지** 탭에서 이 4회분을 풀고 채점하면, 시험지 위에 신호(파란 밑줄)와 정답 근거(주황 표시)가 표시되고 문제마다 설명 상자가 나옵니다
- 2023·2024학년도 4회분은 아직 이 작업을 하지 않았습니다

| 유형 | 문항 수 |
|---|---|
'''
for k in order: s+='| %s | %d |\n'%(k,len(G[k]))
for k in order:
    s+='\n### %s (%d문제)\n%s\n\n| 회차 | 번호 | 정답 | 근거 위치 | 근거 문장 (일부) |\n|---|---|---|---|---|\n'%(k,len(G[k]),TIP[k])
    for ex,n,t,a,loc,sig,ev,note in G[k]: s+='| %s | %d | %s | %s | %s |\n'%(ex,n,N[a-1],loc,' / '.join(e if len(e)<70 else e[:67]+'…' for e in ev[:2]))
t=open(S,encoding='utf-8').read();t=t.split(MK)[0].rstrip('\n')+'\n'
open(S,'w',encoding='utf-8').write(t+s);print({k:len(v) for k,v in G.items()})
