import csv,json
R='/home/claude/home/transfer-2027/schools/hongik/'
def w(name,txt):open(R+name,'w',encoding='utf-8').write(txt.strip()+'\n')
def wcsv(p,h,rows):
    with open(R+p,'w',encoding='utf-8-sig',newline='') as f:
        c=csv.writer(f);c.writerow(h);c.writerows(rows)
Y={
'2021':'dapper 말쑥한=neat|lassitude 무기력=lethargy|quandary 곤경=dilemma|impecunious 돈 없는=penurious|enervating 기운 빠지게 하는=weakening|insolent 무례한=impertinent|prosaic 평범한=mundane|predilection 편애=penchant|feat 위업=accomplishment|inexorable 멈출 수 없는=relentless',
'2022':'promulgate 공포하다=proclaim|aegis 보호=protection|conspicuous 눈에 띄는=distinct|improvise 즉흥으로 하다=extemporize|dispassionate 냉정한=detached|hidebound 완고한=intolerant|ebullient 활기 넘치는=vivacious|cow 겁주다=intimidate|embrace 받아들이다=espouse|disingenuous 솔직하지 않은=deceitful',
'2023':'unreadable 읽을 수 없는=illegible|coquettish 교태 부리는=flirtatious|convivial 사교적인=gregarious|pugnacious 싸우기 좋아하는=truculent|importune 졸라 대다=beseech|desuetude 폐지 상태=abolition|connive 공모하다=conspire|compunction 양심의 가책=scruple|coterie 동아리=circle|imbibe 흡수하다=absorb',
'2024':'effrontery 뻔뻔함=insolence|fulminate 맹비난하다=inveigh|magnanimously 너그럽게=chivalrously|prattle 지껄이다=blather|perfidy 배신=treachery|sedulous 꼼꼼한=punctilious|putrefying 썩어 가는=gangrening|opprobrium 비난=vilification|insouciantly 태평하게=equanimously|jejune 유치한=puerile',
'2025':'equanimity 침착=aplomb|florid 화려한=aureate|asinine 어리석은=fatuous|perfunctory 건성의=desultory|tetchy 성마른=peevish|perforce 부득이=ineluctably|backlash 반발=revulsion|renounce 버리다=abjure|refute 반박하다=disprove',
'2026':'preordained 미리 정해진=determined|buoyant 쾌활한=sanguine|contumacy 완강한 불복종=waywardness|beckon 손짓해 부르다=beguile|interstice 틈=aperture|lugubrious 침울한=sepulchral|smarmy 번드르르한=unctuous|upstart 벼락출세한 사람=parvenu|fealty 충성=vassalage|salubrious 쾌적한=pleasant'}
G={};rows_md=[]
for y,s in Y.items():
    cells=[]
    for it in s.split('|'):
        a,b=it.split('=');wd,ko=a.split(' ',1);G[wd]=ko;G.setdefault(b,ko);cells.append(f'{wd} → {b}')
    rows_md.append(f'| {y} | '+', '.join(cells)+' |')
wcsv('glossary.csv',['단어','뜻'],sorted(G.items()))
P=[]
def add(pr,why,items):
    for it in items.split(', '):
        wd,ko=it.split(' ',1);P.append([wd,ko,why,pr])
add('상','여러 해에 걸쳐 밑줄·정답·선지로 다시 나온 단어','ebullient 활기 넘치는 (22 밑줄·23 선지), peevish 성마른 (23 선지·25 정답), penchant 강한 기호 (21 정답·25 선지), aplomb 침착 (25 정답·26 선지), insolent 무례한 (21 밑줄·24 정답 insolence), equanimity 침착 (24 정답 equanimously·25 밑줄), convivial 사교적인 (23 밑줄·26 빈칸 정답), scrupulous 양심적인·꼼꼼한 (23 정답 scruple·26 빈칸 정답), proclivity 성향 (23 선지), truculent 호전적인 (23 정답), bellicose 호전적인 (22 선지), conviction 확신 (21 선지 2회)')
add('중','2025·2026 선지와 빈칸에 나온 단어 가운데 뜻을 알아 둘 만한 것','morose 시무룩한, sullen 뚱한, succor 구조·도움, spurn 퇴짜 놓다, enfeeble 약하게 하다, emasculate 무력하게 하다, rollicking 떠들썩하게 즐거운, farcical 익살스러운·터무니없는, diaphanous 속이 비치는, tenebrous 어두운, baneful 해로운, sallow 누르스름한, desecrate 모독하다, transmute 변화시키다, guile 교활함, grandiloquence 과장된 말투, venerate 숭배하다, admonish 훈계하다, spartan 검소한, inept 서투른, sagacious 현명한, abstemious 절제하는, despondently 낙담하여, relinquish 포기하다, perpetuate 영속시키다, osmosis 삼투·서서히 스며듦, inculcate 주입하다, halcyon 평온한, besmirch 더럽히다, prevarication 얼버무림, captious 트집 잡는, connoisseur 감식가, demagogue 선동가, shifty 믿음이 안 가는')
add('하','기출 밑줄 단어와 같은 뜻 묶음에 있지만 아직 나오지 않은 단어','impudent 뻔뻔한 (insolent 묶음), torpor 무기력 (lassitude 묶음), indigent 궁핍한 (impecunious 묶음), mendacious 거짓말하는 (disingenuous 묶음), doleful 슬픈 (lugubrious 묶음), obsequious 아첨하는 (unctuous 묶음), vapid 맥 빠진 (jejune 묶음), assiduous 근면한 (sedulous 묶음), obloquy 비난 (opprobrium 묶음), nonchalant 태연한 (insouciant 묶음), recalcitrant 고집 센 (contumacy 묶음), clique 파벌 (coterie 묶음), garrulous 수다스러운 (prattle 묶음), duplicity 이중성 (perfidy 묶음)')
wcsv('predicted.csv',['단어','뜻','예상근거','우선순위'],[[a,b.split(' (')[0],c+(' ('+b.split(' (')[1] if ' (' in b else ''),d] for a,b,c,d in P])
old=open(R+'overview.md',encoding='utf-8').read()
lines=[l for l in old.split('\n') if l.startswith('- 전형 방법') or l.startswith('- 필기고사')]
src=old.split('## 출처')[1].strip() if '## 출처' in old else ''
NOTE='\n\n출처: 홍익대 편입 필기고사 문제지 11개(2021~2026학년도)를 이 작업에서 직접 읽고 분석 (2026.12.9). 학교 정답은 공개되지 않아, 어휘 정답은 분석하면서 푼 것이며 공식 정답이 아님.\n'
w('overview.md',f'''# 홍익대 시험 개요

## 전형
{chr(10).join(lines)}

## 한눈에
- 인문계는 영어 **40문항, 70분**, 4지선다. 2021~2026학년도 6년 동안 구성이 같음
- A형과 B형은 같은 문제를 순서만 바꾼 것
- **어휘가 매우 어려움.** 정답과 선지 모두 일반 편입 단어장을 벗어난 단어가 많음 (elutriating, recalescing, usufruct, anacoluthon)
- 독해 지문은 철학·사회학·문학 비평 같은 **학술 인문 글**이 중심. 문제는 추론이 가장 많음
- 자연계는 영어 25문항 + 수학 15문항으로, 영어 부분은 인문계와 같은 유형을 줄인 것

## 구성
| 부분 | 번호 | 유형 | 문항 |
|---|---|---|---|
| I | 1–10 | 밑줄 단어와 뜻이 가장 가까운 것 (동의어) | 10 |
| II | 11–18 | 밑줄 네 곳 중 문법·용법이 틀린 것 | 8 |
| III | 19–28 | 문장 빈칸 (대부분 어휘) | 10 |
| IV–VII | 29–40 | 독해 지문 4개, 지문당 3문항 | 12 |

- 문항당 평균 1분 45초. 어휘 20문항(I·III)을 빨리 끝내고 독해에 시간을 남겨야 함
- 문항별 배점은 문제지에 적혀 있지 않음

## 바뀐 것
| 시기 | 변화 |
|---|---|
| 2021–2022 | II 지시문이 "grammatically most inappropriate" |
| 2023–2024 | II 지시문이 "ungrammatical or unacceptable"로 바뀜 (유형은 같음). 어휘 난도가 크게 오름 |
| 2025–2026 | II 지시문이 원래대로 돌아감. I의 정답 선지까지 매우 드문 단어 (aureate, sepulchral, parvenus, vassalage) |

## 분석 범위와 한계
- 인문계 문제지 6개 연도(2021, 2022, 2023, 2024, 2025, 2026)와 자연계 2개(2022, 2023)를 읽음
- 2025·2026학년도는 스캔본이라 글자 인식으로 읽었고, 밑줄 위치와 일부 글자가 깨져 있음. 2025학년도 어휘 2번은 밑줄 단어를 확인하지 못함
- **학교 정답이 없음.** 어휘 60문항의 정답은 분석하면서 푼 것. 문법은 2023·2024·2026학년도 일부 문항만 풀어 포인트를 뽑았고, 독해는 질문 유형을 집계함

## 출처
{src}
- 홍익대 편입 필기고사 문제지 (2021~2026학년도)
''')
w('vocab.md','''
## I. 동의어 (1–10번)
한 문장에서 밑줄 친 단어와 뜻이 가장 가까운 선지를 고릅니다. 문맥으로 풀기 어렵고 단어를 알아야 풀립니다.

### 연도별 밑줄 단어 → 정답
| 연도 | 밑줄 → 정답 |
|---|---|
'''+'\n'.join(rows_md)+'''

2025학년도 2번은 스캔 상태 때문에 밑줄 단어를 확인하지 못했습니다(정답은 implied로 보임).

### 다시 나온 단어
| 단어 | 나온 곳 |
|---|---|
| ebullient | 2022 밑줄, 2023 선지 |
| peevish | 2023 선지, 2025 정답 |
| penchant | 2021 정답, 2025 선지 |
| aplomb | 2025 정답, 2026 선지 |
| insolent / insolence | 2021 밑줄, 2024 정답 |
| equanimity / equanimously | 2024 정답, 2025 밑줄 |
| convivial | 2023 밑줄, 2026 빈칸(III) 정답 |
| scruple / scrupulous | 2023 정답, 2026 빈칸(III) 정답 |
| perfunctory, desultory | 2025 밑줄과 정답 (경기대·세종대 예상 단어에도 있음) |
| conviction | 2021 선지에 두 번 |

한 번 정답이나 선지로 쓴 단어를 **품사만 바꿔** 다시 내는 경우가 많습니다(insolent → insolence, equanimously → equanimity).

### 자주 나오는 뜻 묶음
| 뜻 | 기출에 나온 단어 |
|---|---|
| 무례·뻔뻔함 | insolent, impertinent, effrontery, insolence |
| 침착·태평 | equanimity, aplomb, insouciantly, dispassionate, detached |
| 성마름·호전 | pugnacious, truculent, bellicose, peevish, tetchy |
| 활기·사교 | ebullient, vivacious, convivial, gregarious, buoyant, sanguine |
| 기호·성향 | predilection, penchant, proclivity |
| 무기력·건성 | lassitude, lethargy, enervating, perfunctory, desultory |
| 비난 | fulminate, inveigh, opprobrium, vilification |
| 배신·거짓 | perfidy, treachery, disingenuous, deceitful, connive |
| 침울 | lugubrious, sepulchral, morose |
| 어리석음·유치함 | asinine, fatuous, jejune, puerile |

같은 묶음 안에서 밑줄과 정답을 바꿔 가며 냅니다. 묶음째 외우는 것이 가장 효율적입니다.

### 출제 방식의 특징
- **정답 선지도 어렵다.** 2021·2022학년도는 정답이 쉬운 말(neat, dilemma, protection)이었지만 2024학년도부터 정답도 드문 단어(gangrening, aureate, parvenus)
- **오답에 사전에서나 볼 단어를 섞는다.** elutriating, recalescing, cardiant, usufructs, anacoluthons. 이런 선지는 대부분 오답이었으므로 몰라도 지우고, 아는 선지끼리 비교
- **품사로 지울 수 있는 선지가 있다.** 2026학년도 2번은 형용사 밑줄(buoyant)에 부사(sullenly)와 과거분사(dissolved)가 섞여 있었음
- **문장은 학술서·비평에서 가져온 긴 문장.** 문장 전체를 해석하려 하지 말고 밑줄 단어만 보고 바로 선지로

## III. 빈칸 (19–28번)
- 10문항 대부분이 **어휘 빈칸**. 문법 지식이 아니라 문맥에 맞는 단어를 고름
- I과 달리 문맥으로 풀 수 있음. 2026학년도 27번(후원한 무명 예술가들이 나중에 인정받음 → connoisseur), 28번(다른 변호사에게 이용당하고서야 그가 좋은 변호사였음을 앎 → scrupulous)
- 선지 수준은 I과 같음 (osmosis, inculcated, halcyon, besmirched, prevarication, convivial)
- I에 나왔던 단어가 III의 정답으로 다시 나옴 (convivial, scrupulous)

## 2027 예상 단어에 대해
아래 표의 우선순위 '상'은 여러 해에 걸쳐 다시 나온 단어, '중'은 2025·2026학년도 선지와 빈칸에 나온 단어 가운데 뜻을 알아 둘 만한 것, '하'는 기출 밑줄 단어와 같은 뜻 묶음에 있지만 아직 나오지 않은 단어입니다. '하'는 기출에 나온 단어가 아닙니다.
'''+NOTE)
w('grammar.md','''
## II. 틀린 것 고르기 (11–18번)
밑줄 네 곳 가운데 문법이나 용법이 틀린 것을 고릅니다. 8문항으로 세종대(15문항)보다 적지만 문장이 길고 학술적입니다.

2023·2024·2026학년도에서 풀어 본 문항으로 뽑은 포인트입니다. 전 문항을 분류한 것은 아닙니다.

| 포인트 | 기출 예 (틀린 표현 → 고친 표현) |
|---|---|
| 동사의 쓰임 (전치사 유무, 문형) | appreciate for them → appreciate them / announced them that → announced to them that / suggested Dr. Sullivan to come → suggested that Dr. Sullivan come |
| 분사·준동사 | be tempting to assume → be tempted to assume / a longitudinal study measured everyone → measuring / requires to be employed by a wider lens → requires employing |
| 품사 | as efficient as possible (동사 travel 수식) → as efficiently as possible |
| 관사·한정사 | the former Federal Reserve researcher → a former / half Americans → half of Americans |
| 관계사절 안의 동사 | collectors who are saved them → who saved them |
| 수일치 | The kind of songs that reside ~ are → kinds |

### 특징
- **"unacceptable"까지 묻는다.** 문법 규칙뿐 아니라 동사가 어떤 문형으로 쓰이는지(announce to 사람, suggest that ~, appreciate + 목적어)를 묻는 문항이 많음
- **문장이 길어 주어와 동사가 멀다.** 수식어를 걷어 내고 뼈대(주어 + 동사 + 목적어)만 남겨야 보임
- **관사 문제가 나온다.** 다른 학교에서는 드문 유형 (the → a, half of)
- 세종대 Part IV와 겹치는 포인트(분사, 품사, 수일치)는 세종대 연습문제로 함께 대비 가능

### 푸는 순서
- 밑줄 가운데 동사와 준동사(-ing, -ed, to V)부터 본다
- 동사라면 뒤에 오는 형태(목적어, 전치사, that절)가 그 동사에 맞는지 확인한다
- 관사·수량 표현(the, a, half, most, kind of)은 마지막에 본다
''')
w('reading.md','''
## IV–VII. 독해 (29–40번)
지문 4개, 지문당 3문항으로 6년 동안 같았습니다.

### 질문 유형 (6개 연도에서 읽힌 질문 기준)
| 유형 | 질문 표현 | 빈도 |
|---|---|---|
| 추론 | can be inferred / most likely to be inferred / cannot be inferred | 가장 많음. 해마다 3–5문항 |
| 제목·주제·목적 | best title / topic / main purpose | 해마다 2–3문항 |
| 일치·불일치 | which of the following is true / NOT | 해마다 2–3문항 |
| 문장·단어 삽입 | most appropriate place for the sentence (또는 the word "not", "never") | 해마다 1–2문항 |
| 이어질 내용 | most likely to follow the passage | 2021, 2023, 2026 |
| 이유·의도 | why does the author mention ~ / the most likely reason for [A] | 2022, 2023, 2024, 2025 |
| 빈칸·구절 완성 | according to the passage, ~ because ____ | 2023, 2024, 2025 |

### 지문의 성격
- **학술 인문 글이 중심.** 2026학년도 첫 지문은 헤겔의 형이상학, 2024학년도는 하이데거의 예술론과 수학의 조밀성 공리, 2022학년도는 소쉬르의 랑그와 파롤
- 시사 글도 섞임 (2021 AI 상담 서비스, 2023 노마드 노동, 2022 미군 관련)
- 한 지문 250–350단어, 문장이 길고 추상 명사가 많음

### 홍익대만의 문제
- **단어 삽입**: "not"이나 "never"가 들어갈 자리를 [A]~[D]에서 고름 (2021, 2026). 2026학년도 헤겔 지문은 [A] refuses to adopt it, [C] provides a simple definition처럼 **부정어가 들어가야 앞뒤가 맞는 자리**를 찾는 문제
- **이어질 내용**: 마지막 문장이 던진 화제를 그대로 받는 선지가 답. 글 전체의 주제를 다시 말한 선지는 오답
- **cannot be inferred / unlikely**: 선지 세 개는 지문에서 추론 가능, 하나만 지문과 어긋남. 불일치 문제처럼 풂

### 읽는 법
- 고유명사(철학자, 이론 이름)에 겁먹지 않는다. 질문은 "누가 무엇을 주장했는가" 수준
- 문단마다 주장을 한 줄로 적어 둔다. 추론 문제의 답은 그 한 줄을 바꿔 말한 것
- however, nevertheless, although 뒤가 필자의 진짜 주장
- 추론 문제에서 always, only, never, all이 들어간 선지는 지문과 대조해 먼저 의심

질문 유형은 6개 연도의 문제지에서 읽힌 질문을 센 것이고, 스캔본(2025·2026)은 일부 질문이 깨져 빠졌을 수 있습니다. 문항별 정답과 근거 위치는 아직 분석하지 않았습니다.
''')
w('tips.md','''
# 홍익대 풀이 팁

## 시간 배분 (40문항 70분)
| 부분 | 문항 | 권장 시간 | 이유 |
|---|---|---|---|
| I 동의어 | 10 | 5분 | 알면 10초, 모르면 생각해도 안 나옴. 문장을 다 읽지 않기 |
| II 틀린 것 | 8 | 10분 | 문장이 길어 한 문항 1분 남짓 |
| III 빈칸 | 10 | 12분 | 문맥으로 풀 수 있어 I보다 시간을 쓸 가치가 있음 |
| IV–VII 독해 | 12 | 40분 | 지문당 10분. 여기서 점수가 갈림 |

## 부분별 팁
- **I 동의어**: 밑줄 단어만 보고 선지로 간다. 모르는 선지가 둘 이상이면 아는 선지가 맞는지만 판단하고, 아니면 표시해 두고 넘어간다
- **I·III 공통**: 사전에서나 볼 법한 선지(recalescing, usufructs)는 대부분 오답이었다. 정답은 "어렵지만 책에서 본 적은 있는" 수준
- **II 틀린 것**: 동사가 요구하는 문형을 본다. announce, suggest, explain은 사람 목적어를 바로 취하지 않는다
- **III 빈칸**: 빈칸 뒤의 because, so, while절이 단서. 긍정·부정 방향부터 정한다
- **독해**: 질문 세 개를 먼저 읽는다. 삽입 문제가 있으면 읽으면서 바로 푼다

## 준비 순서
- 어휘가 20문항(I·III)으로 절반. 기출 밑줄·정답 60쌍과 뜻 묶음부터 외운다
- 독해는 인문·사회 학술 글에 익숙해지는 것이 먼저. 경기대·세종대 연습문제보다 지문이 추상적이다
- 문법은 세종대 Part IV 연습문제로 기본 포인트를 잡고, 홍익대는 동사 문형과 관사를 추가로 본다
''')
print(len(G),len(P))
