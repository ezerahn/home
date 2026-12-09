import csv,json,os
R='/home/claude/home/transfer-2027/schools/cau/';os.makedirs(R,exist_ok=True)
def w(name,txt):open(R+name,'w',encoding='utf-8').write(txt.strip()+'\n')
def wcsv(p,h,rows):
    with open(R+p,'w',encoding='utf-8-sig',newline='') as f:
        c=csv.writer(f);c.writerow(h);c.writerows(rows)
Y={'2026':'obdurate 완고한=intransigent|munificent 후한=generous|undulate 물결치듯 움직이다=wave|diatribe 통렬한 비난=tirade|stricture 제약=proscription|fatuous 어리석은=inane|exacerbate 악화시키다=embitter',
'2025':'waylay 길목에서 붙잡다=detain|diaphanous 속이 비치는=filmy|overweening 오만한=presumptuous|wheedle 구슬려 얻어 내다=inveigle',
'2024':'lurch 비틀거리다=stagger|crockery 도자기 그릇=dish|reprehend 꾸짖다=fulminate|vitiate 무효로 만들다=invalidate|victual 음식=food',
'2023':'pedestrian 평범한=uninteresting|chasten 누그러뜨리다=moderate|irascible 화를 잘 내는=choleric|ribald 음란한=salacious|alacrity 민첩함·열의=eagerness'}
G={};rows=[]
for y,s in Y.items():
    cs=[]
    for it in s.split('|'):
        a,b=it.split('=');wd,ko=a.split(' ',1);G[wd]=ko;G.setdefault(b,ko);cs.append(f'{wd} → {b}')
    rows.append(f'| {y} | '+', '.join(cs)+' |')
wcsv('glossary.csv',['단어','뜻'],sorted(G.items()))
P=[]
def add(pr,why,items):
    for it in items.split(', '):
        wd,rest=it.split(' ',1);ko,_,yr=rest.partition(' (');P.append([wd,ko,why+(' ('+yr if yr else ''),pr])
add('상','선지로 3개 연도에 나온 단어','inane 어리석은 (16·24·26, 26은 정답), embellish 꾸미다 (20·23·24), parity 동등함 (14·16·21)')
add('상','선지로 2개 연도에 나온 단어','fatuous 어리석은 (16·18, 26 밑줄), jejune 유치한 (15·21), insipid 맛없는·재미없는 (15·16), lugubrious 침울한 (22·24), mercurial 변덕스러운 (17·26), harbinger 전조 (18·26), evanescent 덧없는 (14·24), deleterious 해로운 (21·24), innocuous 무해한 (16·23), nonchalant 태연한 (16·21), redoubtable 가공할 (17·24), upbraid 꾸짖다 (21·23), vociferous 소리 높여 외치는 (15·22), congenial 마음이 맞는 (20·24), congenital 선천적인 (20·24), flippant 경솔한 (15·25), blithe 태평한 (15·20), desiccated 바싹 마른 (18·20), decrepit 노쇠한 (20·21), benison 축복 (15·18), precipitate 촉발하다·성급한 (14·21), dexterous 솜씨 좋은 (14·23), jubilate 환호하다 (22·25), rudimentary 기초적인 (23·24)')
add('중','2026 선지와 빈칸에 나온 단어 가운데 뜻을 알아 둘 만한 것','circumspect 신중한, conciliatory 회유적인, paean 찬가, panegyric 찬사, valedictory 고별의, accretion 축적, circumlocution 에두른 말, sententious 훈계조의, mollify 달래다, prevaricate 얼버무리다, constitutive 구성하는, circumscribed 제한된, redolent ~을 떠올리게 하는, apocryphal 출처가 의심스러운, scarify 흙을 긁어 일구다, machination 음모, scurrility 상스러운 욕설, probity 정직, rectify 바로잡다, redact 편집하다·가리다, predilection 편애')
wcsv('predicted.csv',['단어','뜻','예상근거','우선순위'],P)
I='face the music 잘못의 결과를 받아들이다|on cloud nine 몹시 행복한|spill the beans 비밀을 털어놓다|see eye to eye 의견이 같다|scrape the bottom of the barrel 남은 것 중 가장 못한 것까지 쓰다|feel one\'s oats 기운이 넘치다·자신만만하다|let the cat out of the bag 비밀을 누설하다|skate on thin ice 위험한 짓을 하다|sit on the fence 어느 편도 들지 않다|force one\'s hand 억지로 하게 만들다|put all one\'s eggs in one basket 한 곳에 모든 것을 걸다|in deep water 곤경에 빠진|push the envelope 한계를 넓히다|bite off more than one can chew 감당 못 할 일을 벌이다|smooth things over 문제를 수습하다|talk out of both sides of one\'s mouth 말을 이랬다저랬다 하다|put someone on the spot 난처하게 만들다|air one\'s dirty laundry 집안 허물을 드러내다|wade through 힘들게 읽어 나가다|skim the surface 겉만 훑다|pull up one\'s socks 분발하다|go the extra mile 한층 더 애쓰다|every dog has its day 누구에게나 좋은 때가 온다|hit the jackpot 대박을 터뜨리다|count one\'s chickens before they hatch 김칫국부터 마시다|head over heels 홀딱 반한|out of the blue 난데없이|on a shoestring 아주 적은 돈으로|a feather in one\'s cap 자랑거리|rack one\'s brain 머리를 쥐어짜다|keep one\'s head above water 간신히 버티다|hard up 돈에 쪼들리는'
old=open(R+'overview.md',encoding='utf-8').read() if os.path.exists(R+'overview.md') else ''
lines=[l for l in old.split('\n') if l.startswith('- 전형 방법') or l.startswith('- 필기고사')]
src=old.split('## 출처')[1].strip() if '## 출처' in old else ''
NOTE='\n\n출처: 중앙대 편입 필기고사 영어 문제지 14개(2014~2026학년도, 2019는 오전·오후)를 이 작업에서 직접 읽고 분석 (2026.12.9). 학교 정답은 공개되지 않아, 정답은 분석하면서 푼 것이며 공식 정답이 아님.\n'
w('overview.md',f'''# 중앙대 시험 개요

## 전형
{chr(10).join(lines)}

## 한눈에
- 영어 **40문항, 60분**, 4지선다, 100점 만점. 문항당 평균 1분 30초
- 문항별 배점이 문제지에 적혀 있음: 앞쪽 20문항은 각 2점, 긴 빈칸과 독해는 2.5~3.5점
- **질문은 한국어**, 지문과 선지는 영어
- 다른 학교에 없는 유형 두 가지: **대화 흐름(관용 표현) 2문항**, **"No error" 선지가 있는 문법 3문항**
- 어휘 수준이 높음 (obdurate, munificent, diatribe, scurrility, machinations)

## 구성 (2020~2026학년도 기준)
| 번호 | 유형 | 문항 | 배점 |
|---|---|---|---|
| 1–7 | 밑줄 단어와 뜻이 가장 가까운 것 (동의어) | 6–7 | 각 2점 |
| 8–9 | 대화 4개 중 흐름이 어색한 것 (관용 표현) | 2 | 각 2점 |
| 10–12 | 밑줄 ①②③ 중 문법상 틀린 것, 모두 맞으면 ④ No error | 3 | 각 2점 |
| 13–20 | 문장 빈칸에 알맞은 단어 | 7–8 | 각 2점 |
| 21–26 | 문단 빈칸에 알맞은 단어·어구 (빈칸 2–3개를 한 묶음으로) | 6–7 | 각 2.5–3점 |
| 27–40 | 독해. 지문 7–8개, 지문당 1–2문항 | 14 | 각 2.5–3.5점 |

## 바뀐 것
| 시기 | 변화 |
|---|---|
| 2014–2018 | 대화 문제가 없고 동의어 6, 문법 3–4, 빈칸 8, 긴 빈칸 5–6, 독해 17 안팎 |
| 2019 | 대화 흐름 2문항이 처음 들어옴. 오전·오후 두 번 시험 |
| 2020– | 동의어 7, 대화 2, 문법 3, 빈칸 8, 긴 빈칸 6, 독해 14로 정착 |
| 2026 | 27·28번이 지문 하나에 한 문항씩으로 나뉘고, 독해 배점이 2.5~3.5점으로 다양해짐 |

## 분석 범위와 한계
- 문제지 14개(2014~2026학년도)를 읽음. 구성과 선지 단어는 14개 전부, 문항 단위 분석은 2023~2026학년도 중심
- 추출된 글자에서 밑줄 위치가 사라져, 동의어의 밑줄 단어는 선지와 문맥으로 판단함
- **학교 정답이 없음.** 정답은 분석하면서 푼 것이며 공식 정답이 아님

## 출처
{src}
- 중앙대 편입 필기고사 영어 문제지 (2014~2026학년도)
''')
w('vocab.md','''
## 1–7번 동의어
문장에서 밑줄 친 단어와 뜻이 가장 가까운 선지를 고릅니다.

### 최근 4년 밑줄 → 정답 (확인한 문항)
| 연도 | 밑줄 → 정답 |
|---|---|
'''+'\n'.join(rows)+'''

### 선지로 다시 나온 단어 (14개 시험의 1–20번 선지 917개 단어 집계)
| 횟수 | 단어 (나온 학년도) |
|---|---|
| 3개 연도 | inane (16·24·26), embellished (20·23·24), parity (14·16·21) |
| 2개 연도 | fatuous (16·18), jejune (15·21), insipid (15·16), lugubrious (22·24), mercurial (17·26), harbinger (18·26), evanescent (14·24), deleterious (21·24), innocuous (16·23), nonchalant (16·21), redoubtable (17·24), upbraid (21·23), vociferous (15·22), congenial (20·24), congenital (20·24), flippant (15·25), blithe (15·20), desiccated (18·20), decrepit (20·21), benison (15·18), precipitate (14·21), dexterous (14·23), jubilate (22·25), rudimentary (23·24) |

- 917개 가운데 2개 연도 이상 나온 단어는 35개(약 4%)뿐입니다. **같은 단어의 반복은 적고, 같은 뜻 묶음의 반복이 많습니다**
- fatuous는 2016·2018학년도 선지에 있다가 2026학년도에 밑줄로, inane은 2016·2024학년도 선지에 있다가 2026학년도에 그 정답으로 나왔습니다. **선지로 깔아 둔 단어가 나중에 문제가 된 예**입니다
- congenial / congenital처럼 철자가 비슷한 단어를 한 문제 안에 함께 넣습니다

### 자주 나오는 뜻 묶음
| 뜻 | 기출 단어 |
|---|---|
| 어리석음·유치함 | fatuous, inane, jejune, insipid, pedestrian |
| 완고함 | obdurate, intransigent |
| 비난·꾸짖음 | diatribe, tirade, reprehend, fulminate, upbraid |
| 찬사 (비난의 반대 선지) | paean, panegyric, eulogize |
| 화·성마름 | irascible, choleric |
| 후함·너그러움 | munificent, generous |
| 덧없음·가벼움 | evanescent, diaphanous, filmy, blithe, flippant |
| 구슬림·속임 | wheedle, inveigle, prevaricate |

### 출제 방식의 특징
- **문장이 짧아 문맥 단서가 적다.** 단어를 알아야 풀리는 문항이 대부분
- **쉬운 생활 단어도 나온다.** crockery(그릇), victual(음식), lurch(비틀거리다)처럼 시험용 단어장에 없는 일상·문학 어휘
- **오답에 반대말을 넣는다.** diatribe(비난)의 선지에 paean, panegyric(찬사), obdurate(완고한)의 선지에 conciliatory(회유적인)

## 8–9번 대화 흐름 (관용 표현)
A–B 대화 네 개 가운데 B의 대답이 A의 말과 어긋나는 것을 고릅니다. 관용 표현의 뜻을 알아야 풉니다.

### 최근 4년 기출 표현
| 표현 | 뜻 |
|---|---|
'''+'\n'.join('| '+x.split(' ',99)[0]+' '+' '.join(x.split(' ')[1:]) +' |' if False else '| '+x.rsplit(' ',0)[0]+' |' for x in [])+'\n'.join('| '+it[:max(i for i,c in enumerate(it) if c.isascii() and c.isalpha())+1]+' | '+it[max(i for i,c in enumerate(it) if c.isascii() and c.isalpha())+1:].strip()+' |' for it in I.split('|'))+'''

### 오답 대화가 만들어지는 방식
- **B가 표현의 뜻을 반대로 받는다.** "scraping the bottom of the barrel(쓸 만한 사람이 없어 아무나 뽑는다)"에 "최고의 후보만 고르고 있군요"라고 답함 (2026)
- **B가 앞뒤가 안 맞는 평가를 한다.** "skating on thin ice(위험한 발언을 한다)"에 "판단이 한결같다"고 답함 (2026)
- **B의 두 문장이 서로 모순된다.** "회의를 앞당길까요?"에 "좋아요. 나중에 만나고 싶어요" (2023)

## 13–20번 단어 빈칸
- 한두 문장의 빈칸에 단어 하나. 문맥으로 풀 수 있지만 선지가 어렵습니다 (constitutive, circumscribed, redolent, scarified, machinations, scurrility)
- 2026학년도 13번처럼 **철학·예술·과학 내용의 문장**이 많고, 빈칸 뒤 rather than, while, so가 단서
- 철자가 비슷한 선지 묶음이 나옴: machicolations / machinations, epitaphs / epicenes, rectified / redacted

## 21–26번 문단 빈칸
- 100–150단어 문단에 빈칸 2–3개, 선지는 "단어 — 단어 (— 단어)" 묶음
- 첫 빈칸으로 선지 둘을 지우고 둘째 빈칸으로 결정하는 방식이 가장 빠름
- 2026학년도 내용: 취향과 교양, 구조주의 언어학, 뒤르켐의 사회적 사실. 홍익대 독해와 비슷한 학술 소재

## 2027 예상 단어에 대해
우선순위 '상'은 여러 연도의 선지에 반복해 나온 단어, '중'은 2026학년도 선지와 빈칸에 나온 단어 가운데 뜻을 알아 둘 만한 것입니다.
'''+NOTE)
w('grammar.md','''
## 10–12번 문법 (3문항, 각 2점)
문장의 밑줄 ①②③ 가운데 문법상 틀린 것을 고르고, **모두 맞으면 ④ No error**를 고릅니다.

### 2026학년도 문항으로 본 포인트
| 번호 | 틀린 부분 → 고친 형태 | 포인트 |
|---|---|---|
| 10 | enabling them to dispense with ~ and buying off → (to) buy off | 병렬 구조 (to dispense와 짝) |
| 11 | the forces they had been unleashed → had unleashed | 능동·수동 (뒤에 목적어가 빠진 관계절) |
| 12 | certain words, whose meanings appear fixed, shifts → shift | 수일치 (관계절이 낀 주어) |

2026학년도 세 문항만 풀어 본 것입니다.

### 특징
- **"No error"가 있어 확신이 필요하다.** 틀린 곳을 못 찾았을 때 ④로 도망가기 쉬움. 세 밑줄을 각각 확인한 뒤에만 ④를 고르기
- **문장이 길고 삽입절이 많다.** 주어와 동사가 멀리 떨어져 있어 수일치와 태가 자주 문제 됨
- 세종대 Part IV, 홍익대 II와 포인트가 겹침 (병렬, 태, 수일치, 분사). 그쪽 연습문제로 함께 대비 가능

### 푸는 순서
- 동사 밑줄: 주어를 찾아 수와 태(능동·수동)를 확인
- and / or 뒤 밑줄: 앞에서 짝이 되는 형태를 찾기
- 관계사·접속사 밑줄: 뒤 문장이 완전한지 확인
- 셋 다 이상이 없으면 ④
''')
w('reading.md','''
## 27–40번 독해 (14문항, 각 2.5–3.5점)
배점이 가장 높은 부분입니다. 지문 7–8개에 문항이 1–2개씩 붙고, **질문은 한국어**입니다.

### 최근 3년 질문 유형 (추출된 질문 기준)
| 유형 | 2024 | 2025 | 2026 |
|---|---|---|---|
| 빈칸에 들어갈 것 | 3 | 1 | 2 |
| 제목·주제·요지 | 2 | 3 | 5 |
| 내용과 일치하지 않는 것 / 일치하는 것 | 2 | 2 | 1 |
| 추론할 수 없는 것 | 1 | 2 | 1 |
| 흐름상 적합하지 않은 문장 | 1 | 1 | 2 |
| 문장이 들어갈 곳 | – | – | 1 |
| 순서 배열 | 이전 연도(2014, 2021)에 출제 | | |

질문 줄이 깨져 빠진 문항이 연도마다 4–5개 있어 합계가 14가 되지 않습니다.

### 특징
- **제목·주제·요지가 가장 많다.** 2026학년도에는 14문항 가운데 5문항 이상
- **"흐름상 적합하지 않은 문장"이 매년 나온다.** 지문 속 (A)~(D) 문장 가운데 주제에서 벗어난 것을 고름. 다른 학교에는 드문 유형
- **"추론할 수 없는 것", "일치하지 않는 것"처럼 부정형 질문이 많다.** 선지 넷을 모두 지문과 대조해야 해서 시간이 걸림
- **지문 소재가 넓다.** 2026학년도: 화가 호크니, 깁슨의 사이버펑크와 정체성, 먹는 비만 치료제(과학 기사). 예술·문학 비평·과학 기사가 섞임
- 지문 하나가 150–250단어로 홍익대보다 짧고, 대신 지문 수가 많음

### 읽는 법
- 한국어 질문을 먼저 읽고 유형을 확인한다
- 제목·주제: 첫 문장과 마지막 문장. 선지가 지문 일부만 담았는지, 범위가 너무 넓은지 본다
- 흐름상 어색한 문장: 주제어가 같아도 **방향(긍정·부정, 시점)이 다른 문장**을 찾는다
- 부정형 질문: 선지마다 지문의 해당 문장을 찾아 표시한다. 고유명사와 수치가 바뀐 선지가 답인 경우가 많다

유형 집계는 2024~2026학년도 질문 줄을 기준으로 한 것이고, 문항별 정답과 근거 위치는 분석하지 않았습니다.
''')
w('tips.md','''
# 중앙대 풀이 팁

## 시간 배분 (40문항 60분)
| 번호 | 유형 | 문항 | 권장 시간 |
|---|---|---|---|
| 1–7 | 동의어 | 7 | 3분 |
| 8–9 | 대화 흐름 | 2 | 2분 |
| 10–12 | 문법 | 3 | 3분 |
| 13–20 | 단어 빈칸 | 8 | 7분 |
| 21–26 | 문단 빈칸 | 6 | 10분 |
| 27–40 | 독해 | 14 | 33분 |

앞쪽 20문항(40점)을 15분 안에 끝내야 독해 14문항(40점 이상)에 시간이 남습니다.

## 배점으로 본 우선순위
- 독해와 문단 빈칸(21–40번)이 100점 가운데 약 60점
- 동의어·대화·문법·단어 빈칸(1–20번)은 각 2점으로 40점. 아는 것은 바로, 모르는 것은 표시하고 넘어가기

## 유형별 팁
- **동의어**: 문장이 짧아 문맥으로 추측하기 어렵다. 반대말 선지(비난 ↔ 찬사)를 먼저 지운다
- **대화 흐름**: A의 관용 표현을 뜻으로 바꾼 뒤 B의 대답이 같은 방향인지 본다. B가 "맞아"라고 하고 반대 내용을 말하면 그것이 답
- **문법**: 틀린 곳이 안 보여도 바로 ④를 고르지 않는다. 동사 밑줄의 주어를 찾아 수·태를 확인한 뒤에 결정
- **문단 빈칸**: 선지가 묶음이므로 확실한 빈칸 하나로 선지를 줄인다
- **독해**: 부정형 질문(일치하지 않는 것, 추론할 수 없는 것)은 시간이 걸리니 제목·주제 문제를 먼저 푼다

## 다른 학교 자료와 함께 쓰기
- 어휘: 홍익대 뜻 묶음과 많이 겹친다 (fatuous, jejune, lugubrious, diatribe, predilection)
- 문법: 세종대 Part IV, 홍익대 II 연습문제
- 독해의 학술 소재: 홍익대 연습문제 / 기사문: 세종대·경기대 연습문제
''')
print(len(G),len(P))
