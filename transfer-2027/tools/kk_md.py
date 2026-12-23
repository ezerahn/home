import sys,re,collections
sys.path.insert(0,'/home/claude/gen')
from kk_data import *
R='/home/claude/home/transfer-2027/schools/konkuk/'
YS=['2026','2025','2024','2023','2022'];CH='①②③④⑤'
NOTE='> 건국대는 정답표를 공개하지 않아, 아래 정답은 모두 직접 푼 답입니다. 확신이 낮은 문제는 ※로 표시했습니다.\n'
u=lambda y,n:' ※' if (y,n) in UNSURE else ''
allq=[(y,)+q for y in YS for q in D[y]]
def rng(ns):
    ns=sorted(ns);out=[];s=p=ns[0]
    for n in ns[1:]+[None]:
        if n!=p+1:
            out.append(str(s) if s==p else '%d~%d'%(s,p));s=n
        p=n
    return ', '.join(out)
# ---------- overview
GR=[('동의어',[S]),('빈칸 (어휘·논리)',[B,C]),('어법',[G]),('문맥상 어색한 낱말',[W]),('낱말 짝 고르기',[P]),('무관 문장·문장 넣기',[X,I]),('주제·제목·요지',[T]),('일치·불일치',[M])]
ov='''# 건국대 시험 개요

## 시험 형식
- 전형 방법: 1단계 영어 100%(7배수) → 2단계 1단계 70% + 서류 30%
- 필기고사: 2026.12.24(목) 인문 10:00~11:00
- 40문항, 60분, 100점, **5지선다**, 오답 감점 안내 없음
- 문제지 첫 줄에 배점이 적혀 있습니다. 2024학년도부터 **1~20번 2점, 21~40번 3점**

## 영역별 문항 수와 점수 (2022~2026학년도 기출 5회분)
| 영역 | '''+' | '.join(y for y in YS)+''' |
|---|'''+'---|'*5+'\n'
for name,ts in GR:
    ov+='| %s | '%name+' | '.join((lambda qs:'%d문항 %d점'%(len(qs),sum(PTS[y][q[0]-1] for q in qs)) if qs else '-')([q for q in D[y] if q[1] in ts]) for y in YS)+' |\n'
ov+='| 합계 | '+' | '.join('40문항 %d점'%sum(PTS[y]) for y in YS)+' |\n'
ov+='''
- 빈칸에는 연결어를 고르는 문제(매년 1문항)를 넣어 셌습니다
- **2026학년도 기준**: 동의어 10점, 빈칸 33점, 어법 15점, 문맥상 어색한 낱말 15점, 나머지 독해 27점

## 연도별 문항 배치
| 학년도 | 배점 | 배치 |
|---|---|---|
'''
for y in YS:
    seq=[];cur=None
    for q in D[y]:
        t=q[1]
        if t!=cur: seq.append([t,[q[0]]]);cur=t
        else: seq[-1][1].append(q[0])
    ov+='| %s | %s | %s |\n'%(y,'1~20번 2점, 21~40번 3점' if PTS[y][0]==2 else '1~20번 3점, 21~40번 2점',' / '.join('%s %s'%(rng(ns),t) for t,ns in seq))
ov+='''
## 5년 동안 달라진 점
- **배점이 뒤집혔습니다.** 2022·2023학년도는 앞 20문항이 3점, 2024학년도부터는 뒤 20문항이 3점입니다. 지금은 어법, 문맥상 어색한 낱말, 독해가 모두 3점 구간에 있습니다
- **동의어가 줄고 빈칸이 늘었습니다.** 동의어 8문항(2023) → 6(2024) → 4(2025) → 5(2026), 빈칸 10문항(2022) → 16~17문항(2024~2026)
- **문맥상 어색한 낱말 문제가 늘었습니다.** 1문항(2022) → 5문항(2026). 2026학년도에는 15점으로 어법과 같은 비중입니다
- **어법은 4~6문항**으로 꾸준합니다. 2025학년도부터는 장문 지문 안에도 어법 문제가 하나씩 들어갑니다
- **일치·불일치 선지는 한국어**로 나옵니다. 제목·주제 선지는 영어와 한국어가 섞여 나옵니다
- **같은 지문이 다시 나온 적이 있습니다.** 2024학년도 39~40번 지문(동물의 언어와 침팬지)이 2025학년도 31번에 그대로 나왔습니다

## 정답에 대하여
- 건국대는 정답표를 공개하지 않습니다. 이 사이트의 건국대 정답은 모두 직접 푼 답입니다
- 200문제 중 확신이 낮은 문제는 7개입니다: 2026학년도 37·38번, 2025학년도 10·40번, 2023학년도 12·40번, 2022학년도 37번

## 출처
- 건국대 모집요강 p.15~16
- 건국대 편입학 필기고사 문제지 인문·예체능계 A형 2022~2026학년도 (5회분)
'''
open(R+'overview.md','w',encoding='utf-8').write(ov)
# ---------- grammar
CAT={('2026',21):'수일치·주어 찾기',('2026',22):'전치사',('2026',23):'that·what·관계사',('2026',24):'분사·능동수동',('2026',33):'분사·능동수동',('2025',21):'분사·능동수동',('2025',22):'that·what·관계사',('2025',34):'수일치·주어 찾기',('2024',21):'that·what·관계사',('2024',22):'and 나란히',('2024',23):'분사·능동수동',('2024',24):'전치사',('2023',11):'수일치·주어 찾기',('2023',12):'수일치·주어 찾기',('2023',13):'수일치·주어 찾기',('2023',14):'and 나란히',('2023',15):'분사·능동수동',('2023',16):'분사·능동수동',('2022',11):'분사·능동수동',('2022',12):'품사',('2022',13):'전치사',('2022',14):'가주어와 to부정사',('2022',15):'that·what·관계사',('2022',16):'분사·능동수동'}
gq=[q for q in allq if q[2]==G];assert len(gq)==len(CAT)
cc=collections.Counter(CAT.values());cy={c:sorted({k[0] for k in CAT if CAT[k]==c}) for c in cc}
pos=collections.Counter(q[3] for q in gq)
g='''# 건국대 문법 (기출 5회분 24문제)
'''+NOTE+'''
## 문제 형식
- 지문이나 문장에 (A)~(E) 다섯 곳에 밑줄이 있고, 어법상 틀린 한 곳을 고릅니다
- 2026학년도 5문항(21~24번, 33번) 15점. 2025학년도부터 장문 지문 안에도 한 문제가 들어갑니다
- 정답 위치: '''+', '.join('%s %d번'%(CH[i-1],pos[i]) for i in range(1,6))+''' (24문제 기준)

## 무엇이 나왔나
| 항목 | 문제 수 | 나온 학년도 |
|---|---|---|
'''
for c,k in cc.most_common(): g+='| %s | %d | %s |\n'%(c,k,', '.join(cy[c]))
g+='''
- **분사·능동수동은 5년 모두** 나왔고 24문제 중 8문제입니다
- **that·what·관계사**는 4개 학년도, **수일치**는 3개 학년도에 나왔습니다. 이 세 항목이 24문제 중 17문제입니다

## 외워야 할 공식
### 매년 나온 것: 분사·능동수동
1. **뒤에 목적어가 있으면 능동, 없으면 수동**: were changed their clothing (×) → changed / could be convinced that (○)
2. **명사를 꾸미는 분사**: 명사가 하는 쪽이면 -ing, 당하는 쪽이면 p.p. unattached atoms(결합되지 않은), challenging behaviors(힘들게 하는)
3. **including + 목적어**: included interest (×) → including interest
4. **한 절에 동사는 하나**: there are 25 children live (×) → living / began to recognize ~, established (×) → establishing
5. **be + p.p. 관용 표현**: be convinced that, be revealed in, be devoted to

### 자주 나온 것
6. **주어 찾기**: 주어와 동사 사이의 수식어(to which ~, combined with ~, that students learn ~)를 지우고 수를 맞춥니다. The way ~ is / The rising sea level ~ spells / The extent ~ varies
7. **선행사에 맞추기**: compromise, which leads / -ics로 끝나는 학문 이름은 단수
8. **that과 what**: 앞에 선행사가 없고 뒤에 목적어가 빠져 있으면 what. find what we are looking for / hate what being ill does
9. **관계사 뒤가 완전한 문장이면 전치사 + which(where)**: cases in which tag questions do not ~
10. **부사 앞은 how**: how effectively people interact
11. **전치사**: despite(of 없음), with little concern for, be devoted to + -ing

### 한 번씩 나온 것
12. **and는 같은 꼴을 잇는다**: to transport and perform / infusing and making
13. **목적어 자리에는 명사**: experienced reductions
14. **it ~ for A to부정사**: it has become an obsession for many Americans to find

## 10초 판별 순서
1. 밑줄이 **동사나 -ing, p.p.**이면: 그 절에 동사가 이미 있는가 → 뒤에 목적어가 있는가 → 주어가 단수인가
2. 밑줄이 **that, what, which, how**이면: 뒤 문장에 빠진 것이 있는가, 앞에 선행사가 있는가
3. 밑줄이 **전치사나 접속사**이면: despite of, 전치사 to 뒤 동사원형을 의심
4. 밑줄이 **형용사나 부사 한 단어**이고 문제가 없어 보이면 넘어갑니다. 24문제 중 형용사·부사 단어 하나가 정답인 경우는 없었습니다

## 기출 24문제
| 학년도·번호 | 정답 | 항목 | 고칠 곳과 공식 |
|---|---|---|---|
'''
for q in gq: g+='| %s %d번%s | %s | %s | %s |\n'%(q[0],q[1],u(q[0],q[1]),CH[q[3]-1],CAT[(q[0],q[1])],q[7])
open(R+'grammar.md','w',encoding='utf-8').write(g)
# ---------- blank
bq=[q for q in allq if q[2] in (B,C)]
def where(loc):
    a='앞' in loc or '첫' in loc or '주어' in loc;b='뒤' in loc or '마지막' in loc
    return '앞뒤' if a and b else ('뒤' if b else ('앞' if a else '문장 안'))
wc=collections.Counter(where(q[4]) for q in bq)
b='''# 건국대 빈칸 (논리) 기출 5회분 '''+str(len(bq))+'''문제
'''+NOTE+'''
## 문제 형식
- 2026학년도 16문항(6~20번, 40번). 한 문장짜리(6~9번) → 두세 문장(10~13번) → 짧은 글(14~20번)로 갈수록 길어집니다
- 선지는 대부분 단어 하나입니다. 구나 절이 선지인 문제는 한 해에 1~3문제입니다
- **연결어 빈칸이 매년 1문제** 나왔습니다: However(2026), on the other hand(2025), Above all(2024), As a result(2023), In fact(2022)
- **뜻풀이 문제**가 있습니다: "To ___ is to ~", "If you describe someone as ___, you mean ~". 2022·2024·2025학년도에 두 문제씩 나왔고, 단어 뜻을 알면 바로 풉니다

## 단서는 어디에 있었나
| 단서 위치 | 문제 수 |
|---|---|
'''
for k in ('뒤','앞','앞뒤','문장 안'): b+='| %s | %d |\n'%({'뒤':'빈칸 뒤','앞':'빈칸 앞','앞뒤':'앞과 뒤 모두','문장 안':'뜻풀이·한 문장 안'}[k],wc[k])
b+='''
- **빈칸 뒤를 먼저 읽습니다.** 뒤 문장, because·since 뒤, 세미콜론이나 대시 뒤가 빈칸의 뜻을 풀어 주는 경우가 가장 많았습니다
- 빈칸이 글의 **마지막 문장**에 있으면 앞 문장을 다시 말한 것입니다 (2026학년도 17·20번, 2023학년도 37번)

## 푸는 순서
1. 빈칸 문장에서 **방향 신호**를 찾습니다: not, but, although, whereas, rather than, despite가 있으면 반대말, and, also, since, because, 세미콜론이 있으면 같은 방향
2. 신호가 가리키는 쪽에서 **같은 뜻의 말**을 찾아 밑줄을 긋습니다
3. 선지에서 **반대말 짝**을 먼저 찾습니다. 정답은 그 짝 안에 있는 경우가 많습니다 (hasty ↔ tentative, convergent ↔ incompatible, rigidity ↔ flexibility, emancipated ↔ constrained)
4. 남은 선지 가운데 모르는 단어는 지우지 말고 둡니다. 아는 단어로 지워서 남은 것을 고릅니다

## 자주 쓰인 신호
| 신호 | 읽는 법 | 기출 |
|---|---|---|
| because, since | 뒤가 이유 → 빈칸은 그 결과 | 2026 6·9번 |
| had it not been for | ~이 없었다면 → 실제와 반대 | 2026 8번 |
| not A (but B) | 빈칸은 A의 반대 | 2026 11번, 2025 13번 |
| also | 앞 문장과 같은 말 | 2026 19번, 2025 14번 |
| This + 빈칸 | 앞 문장을 한 단어로 | 2026 13번 |
| For example, 뒤의 예 | 예가 빈칸의 뜻풀이 | 2025 15·37번, 2023 26번 |
| Although, whereas | 앞뒤가 반대 | 2022 1·22번 |

## 다시 나온 정답 단어
| 단어 | 나온 기록 |
|---|---|
| implausible 그럴듯하지 않은 | 2024 30번 정답 → 2025 9번 정답 |
| universal 보편적인 | 2024 13번 정답 → 2026 15번 정답 |
| epitomize, epitome 전형 | 2025 5번 정답 → 2026 11번 정답 |
| ubiquity, ubiquitous 어디에나 있음 | 2024 9번 정답 → 2026 4번 오답 |
| spurious 가짜의 | 2024 2번 정답 → 2026 5번 오답 |
| precarious 불안정한 | 2023 7번, 2024 6번, 2026 16번 오답 |

- 5회분에서 확인한 것만 적었습니다. 건국대는 빈칸 정답 단어를 다시 쓴 일이 세 번 있었습니다

## 기출 문제별 정리
| 학년도·번호 | 정답 | 단서 위치 | 풀이 |
|---|---|---|---|
'''
opt=lambda q:CH[q[3]-1]
for q in bq: b+='| %s %d번%s | %s | %s | %s |\n'%(q[0],q[1],u(q[0],q[1]),opt(q),q[4],q[7])
open(R+'blank.md','w',encoding='utf-8').write(b)
# ---------- reading
wq=[q for q in allq if q[2]==W];wp=collections.Counter(q[3] for q in wq)
tq=[q for q in allq if q[2]==T];mq=[q for q in allq if q[2]==M];iq=[q for q in allq if q[2]==I];xq=[q for q in allq if q[2]==X];pq=[q for q in allq if q[2]==P]
r='''# 건국대 독해 (기출 5회분)
'''+NOTE+'''
## 유형별 문제 수
| 유형 | '''+' | '.join(YS)+''' | 합계 |
|---|'''+'---|'*6+'\n'
for name,t in (('문맥상 어색한 낱말',W),('주제·제목·요지',T),('일치·불일치',M),('문장 넣기',I),('무관 문장',X),('낱말 짝 고르기',P)):
    cs=[sum(1 for q in D[y] if q[1]==t) for y in YS];r+='| %s | '%name+' | '.join(map(str,cs))+' | %d |\n'%sum(cs)
r+='''
- 지문은 대부분 한 문단(150~200단어)이고, 33~40번은 지문 하나에 두 문제씩 붙습니다
- 장문 두 문제는 **주제·제목 + 빈칸**, **주제 + 어법**, **주제 + 문맥 낱말**, **일치 + 빈칸** 짝으로 나옵니다

## 문맥상 어색한 낱말 ('''+str(len(wq))+'''문제): 건국대의 대표 유형
- (A)~(E) 다섯 낱말 가운데 문맥에 맞지 않는 하나를 고릅니다. 2026학년도 5문항 15점
- **정답 위치**: '''+', '.join('(%s) %d번'%('ABCDE'[i-1],wp[i]) for i in range(1,6))+'''. **(A)가 정답인 적은 없고**, 16문제 중 '''+str(wp[3]+wp[4]+wp[5])+'''문제가 (C)·(D)·(E)였습니다
- **대부분 반대말로 바꿔 놓았습니다**: digital ↔ print, presence ↔ absence, irresponsible ↔ responsible, abnormal ↔ natural, indigence ↔ affluence, extraordinary ↔ ordinary, first ↔ last, former ↔ latter, similarities ↔ differences, perished ↔ existed
- **푸는 법**
1. 글의 주장을 한 줄로 잡습니다 (무엇이 좋다, 나쁘다, 늘었다, 줄었다)
2. 뒤쪽 낱말 (E) → (D) → (C) 순서로, 낱말을 **반대말로 바꿔 읽어** 봅니다. 반대말이 더 자연스러우면 그것이 정답
3. **not, never, without, no 바로 뒤의 낱말**을 특히 조심합니다. 부정어와 겹쳐 뜻이 뒤집힌 문제가 두 번 나왔습니다 (not publicly irresponsible, would not have perished)
4. 바로 뒤 문장에 같은 뜻의 말이 있는지 봅니다 (indigence 뒤 prosperity, preventing 뒤 moderated)

| 학년도·번호 | 정답 | 근거 위치 | 풀이 |
|---|---|---|---|
'''
for q in wq: r+='| %s %d번%s | (%s) | %s | %s |\n'%(q[0],q[1],u(q[0],q[1]),'ABCDE'[q[3]-1],q[4],q[7])
tl=collections.Counter(('첫 문장' if '첫' in q[4] else ('마지막 문장·끝부분' if ('마지막' in q[4] or '끝' in q[4] or '뒷' in q[4]) else '전환어·가운데 문장')) for q in tq)
r+='''
## 주제·제목·요지 ('''+str(len(tq))+'''문제)
- 근거 위치: '''+', '.join('%s %d문제'%(k,v) for k,v in tl.most_common())+'''
- 첫 문장만 읽고 고르면 틀리는 문제가 많습니다. **However, But, Thus, Consequently, Simply put** 뒤 문장을 반드시 확인합니다
- 오답은 **지문의 일부만 말한 선지**(예시 하나, 이론 하나)와 **너무 넓은 선지**(The History of ~, Importance of ~)입니다
- 제목 선지는 영어, 주제 선지는 영어 또는 한국어로 나옵니다

| 학년도·번호 | 정답 | 근거 위치 | 풀이 |
|---|---|---|---|
'''
for q in tq: r+='| %s %d번%s | %s | %s | %s |\n'%(q[0],q[1],u(q[0],q[1]),opt(q),q[4],q[7])
r+='''
## 일치·불일치 ('''+str(len(mq))+'''문제)
- **선지가 한국어**입니다. 지문을 읽기 전에 선지 다섯 개를 먼저 읽으면 글의 내용을 미리 알 수 있습니다
- 선지 순서는 **대체로 지문 순서**와 같습니다. 2026학년도 31·32번, 2025학년도 27·31·38번은 모두 지문 순서였습니다
- **틀린 선지를 만드는 방식**
1. 숫자·빈도·비교를 바꿈: daily → 매주, 오늘날보다 많다 → 현재의 절반, 13세기와 15세기
2. A와 B를 바꿈: 집단 A ↔ 집단 B, 전통 사회 ↔ 현대 사회
3. 부정을 긍정으로: don't use grammar → 문법을 사용한다
4. 시간 순서를 뒤집음: 전쟁 전 → 전쟁 뒤
- 숫자, 고유명사, 비교 표현이 든 선지부터 지문과 대조합니다

| 학년도·번호 | 정답 | 근거 위치 | 풀이 |
|---|---|---|---|
'''
for q in mq: r+='| %s %d번%s | %s | %s | %s |\n'%(q[0],q[1],u(q[0],q[1]),opt(q),q[4],q[7])
r+='''
## 문장 넣기 ('''+str(len(iq))+'''문제)와 무관 문장 ('''+str(len(xq))+'''문제)
- 문장 넣기 정답: '''+', '.join('%s %d번 (%s)'%(q[0],q[1],'ABCDE'[q[3]-1]) for q in iq)+'''. 6문제 중 5문제가 (C)나 (D)였습니다
- 넣을 문장의 **This, It, these, such**가 가리키는 말이 바로 앞 문장에 있어야 합니다
- 넣을 문장이 **방향을 바꾸는 말**이면 앞은 한쪽 이야기, 뒤는 반대쪽 이야기입니다
- 무관 문장은 **같은 낱말을 쓰지만 다른 이야기**를 합니다. 그 문장을 빼고 앞뒤를 이어 읽어 These, But this, In other settings 같은 말이 자연스럽게 이어지면 정답입니다

| 학년도·번호 | 유형 | 정답 | 풀이 |
|---|---|---|---|
'''
for q in sorted(iq+xq,key=lambda q:(-int(q[0]),q[1])): r+='| %s %d번 | %s | (%s) | %s |\n'%(q[0],q[1],q[2],'ABCDE'[q[3]-1],q[7])
r+='''
## 낱말 짝 고르기 ('''+str(len(pq))+'''문제)
- (A), (B), (C) 자리마다 두 낱말 가운데 하나를 고릅니다. 두 낱말은 늘 **반대말**입니다
- 확실한 자리 하나로 선지를 2~3개로 줄인 뒤 나머지를 봅니다

| 학년도·번호 | 정답 | 풀이 |
|---|---|---|
'''
for q in pq: r+='| %s %d번 | %s | %s |\n'%(q[0],q[1],opt(q),q[7])
open(R+'reading.md','w',encoding='utf-8').write(r)
# ---------- vocab
sq=[q for q in allq if q[2]==S]
v='''# 건국대 어휘·동의어 (기출 5회분 '''+str(len(sq))+'''문제)
'''+NOTE+'''
## 문제 형식
- 문장 속 밑줄 단어와 뜻이 가장 가까운 것을 고릅니다. 2026학년도 5문항 10점
- 문항 수가 줄고 있습니다: 8문항(2023) → 6(2024) → 4(2025) → 5(2026)
- 선지는 단어 하나가 대부분이고, 2022학년도에는 뜻풀이 구가 선지로 나온 문제가 두 개 있었습니다
- **문장 안에 같은 뜻의 말이 있는 문제가 많습니다**: rudimentary와 primitive, exhilarate와 elate, remonstrated와 raising objections, convoluted와 complicated. 밑줄 단어를 몰라도 세미콜론 뒤나 다음 문장을 보면 풀립니다
- 오답에는 철자가 비슷한 단어를 섞습니다 (repugnant 문제의 선지가 모두 r로 시작, supplanted 문제에 supervised·supplied)

## 기출 30문제
| 학년도·번호 | 정답 | 밑줄 단어와 풀이 |
|---|---|---|
'''
for q in sq: v+='| %s %d번 | %s | %s |\n'%(q[0],q[1],opt(q),q[7])
open(R+'vocab.md','w',encoding='utf-8').write(v)
# ---------- numbers
tot=collections.Counter(q[3] for q in allq)
n='''# 건국대 정답 번호 정리 (5회분 200문제)
'''+NOTE+'''
## 연도별 정답
| 학년도 | 1~10 | 11~20 | 21~30 | 31~40 |
|---|---|---|---|---|
'''
for y in YS:
    k=''.join(CH[a-1] for a in KEY[y]);n+='| %s | %s | %s | %s | %s |\n'%(y,k[:10],k[10:20],k[20:30],k[30:])
n+='''
## 번호별 횟수
| 구분 | ① | ② | ③ | ④ | ⑤ |
|---|---|---|---|---|---|
| 전체 200문제 | '''+' | '.join(str(tot[i]) for i in range(1,6))+' |\n'
for name,ts in (('동의어',[S]),('빈칸',[B,C]),('어법',[G]),('문맥 낱말',[W]),('주제·제목',[T]),('일치·불일치',[M])):
    c=collections.Counter(q[3] for q in allq if q[2] in ts);n+='| %s | '%name+' | '.join(str(c[i]) for i in range(1,6))+' |\n'
for y in YS:
    c=collections.Counter(KEY[y]);n+='| %s학년도 | '%y+' | '.join(str(c[i]) for i in range(1,6))+' |\n'
run=max((sum(1 for _ in g),y) for y in YS for k,g in __import__('itertools').groupby(KEY[y]))
n+='''
## 찍어야 할 때
- 전체로는 다섯 번호가 비교적 고르게 나왔습니다. 한 번호로 밀어 찍어서 이득을 볼 만한 쏠림은 없습니다
- **문맥 낱말**: (A)가 정답인 적이 없습니다. 모르겠으면 (D)나 (E)
- **어법**: ②와 ⑤가 많았습니다
- **문장 넣기**: 6문제 중 5문제가 (C)나 (D)
- 같은 번호가 가장 길게 이어진 것은 %d번 연속입니다
- 이 표는 직접 푼 답으로 만든 것이라 학교 정답과 몇 문제 다를 수 있습니다
'''%run[0]
open(R+'numbers.md','w',encoding='utf-8').write(n)
# ---------- tips
t='''# 건국대 풀이 팁
'''+NOTE+'''
## 점수와 시간 배분 (2026학년도 형식, 60분)
| 구간 | 문항 | 점수 | 목표 시간 |
|---|---|---|---|
| 1~5번 동의어 | 5 | 10 | 3분 |
| 6~20번 빈칸 | 15 | 30 | 17분 |
| 21~24번 어법 | 4 | 12 | 5분 |
| 25~26번 문맥 낱말 | 2 | 6 | 4분 |
| 27~32번 독해 한 문제씩 | 6 | 18 | 12분 |
| 33~40번 장문 두 문제씩 | 8 | 24 | 15분 |
| 답안지 표시와 검토 | | | 4분 |

- **21번부터 한 문제에 3점**입니다. 앞 20문제에서 25분을 넘기면 6~20번에서 막힌 문제를 버리고 21번으로 넘어갑니다
- 목표 시간은 배점 비율로 잡은 제안입니다. 기출 시험지 탭에서 시간을 재고 풀어 보며 조정하세요

## 푸는 순서 제안
1. 1~5번 동의어: 모르면 10초 안에 찍고 넘어갑니다
2. 6~12번 한두 문장 빈칸: 신호어만 보고 빠르게
3. **21~24번 어법을 먼저** 풉니다. 3점이고 공식만 알면 한 문제 1분입니다
4. 13~20번 짧은 글 빈칸
5. 25번부터 끝까지

## 영역별 핵심
- **빈칸**: 빈칸 뒤를 먼저 읽습니다. 연결어 빈칸은 매년 1문제. 자세한 내용은 "문장 빈칸" 탭
- **어법**: 분사·능동수동, 주어 찾기, that과 what 세 가지가 24문제 중 17문제. 자세한 내용은 "② 문법" 탭
- **문맥 낱말**: (A)는 정답인 적이 없습니다. 뒤 낱말부터 반대말로 바꿔 읽습니다. 자세한 내용은 "③ 독해" 탭
- **일치·불일치**: 한국어 선지를 먼저 읽고, 숫자와 비교 표현이 든 선지부터 대조합니다
- **주제·제목**: 전환어(However, Thus, Simply put) 뒤 문장을 확인합니다
- **문장 넣기**: 넣을 문장의 This, It이 가리키는 말을 찾습니다. 정답은 (C)나 (D)가 많았습니다

## 5지선다에서 지우는 법
- 선지에 **반대말 짝**이 있으면 정답은 그 둘 중 하나일 가능성이 큽니다
- **뜻이 같은 선지 두 개**는 둘 다 오답입니다 (2023학년도 39번의 exhilarated와 excited)
- 지문에 없는 **극단적인 말**(only, never, 모든)이 든 선지를 의심합니다
'''
open(R+'tips.md','w',encoding='utf-8').write(t)
print('grammar pos',dict(pos),'word pos',dict(wp),'blank where',dict(wc),'total',dict(tot),'title loc',dict(tl),'run',run,len(sq))
