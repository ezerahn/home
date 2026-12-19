from km_data import *
import collections
C=collections.Counter;it=list(items());D='/home/claude/home/transfer-2027/schools/kookmin/';N='①②③④'
c4=lambda xs:' | '.join(str(C(xs)[k]) for k in (1,2,3,4))
SRC='- 자료: 2020학년도 오전·오후, 2021학년도 오후1 시험지와 학교 정답표 (3회분 120문항). 2022학년도부터는 시험지가 공개되지 않아 지금도 같은 형식인지는 확인하지 못했습니다\n- 정답은 학교 정답표이고, 유형 분류·근거 위치·풀이 방법은 제 분석입니다\n'
EX=list(KEY)
T={'MAIN':'주제·제목','TRUE':'일치','NOT':'불일치','BLANK':'빈칸','BLANKP':'빈칸 짝','BNOT':'빈칸에 안 맞는 것','CONN':'연결어','SYN':'동의어','REF':'지시 대상','ORDER':'순서','INSERT':'문장 삽입','ETC':'기타'}
REC={'2020 오전':[
(15,'쌍둥이 연습 실험','마지막 문장 "나중의 적은 연습이 이른 많은 연습만큼 효과가 있다". ①은 반대 방향의 속담'),
(16,'개 산책 도우미의 추락','came to, woke up, came round는 모두 "정신이 들다". saw to는 "처리하다"'),
(17,'같은 글','soaked = wet, unleashed = untied'),
(18,'같은 글','둘째 문단: 등산화를 고무장화로 갈아 신음 → 미끄러운 나무에서 미끄러짐. ②는 "금이 갔나 생각했다"일 뿐 ③달아난 개는 남의 개 Bubba'),
(19,'이력서','빈칸 바로 뒤 undesirable candidates → 걸러 내다(screen out)'),
(20,'같은 글','목적(첫 문장), 내용(둘째 문단), 원칙(두 쪽 이내, 읽기 쉽게)은 있음. 형식의 종류는 없음'),
(21,'가십','ⓐ 앞 "나빠 보이지 않을 수 있다" ↔ 뒤 "정보 이상이다" = However. ⓑ 앞 "거짓이 덧붙음" → 뒤 "당사자가 상처" = As a result'),
(22,'같은 글','빈칸 뒤 from A to B → range from A to B'),
(23,'경제학이 하는 일','precedence = priority'),
(24,'같은 글','설명, 정책 제안, 예측은 지문에 있음. "투자로 돈 버는 법"은 없음'),
(25,'젊은 층의 빚','사례 3개 뒤, 마지막 문단 첫 문장 "today’s 18-to-29-year-olds have grown up with a culture of debt"'),
(26,'같은 글','대시 뒤 나열 "easy credit, a booming economy and expensive lifestyles". 해고는 한 사람의 사례'),
(27,'의식 연구','Ⓑ, Ⓒ, Ⓓ는 의식 자체. Ⓐ는 "의식으로 의식을 연구한다는 생각"'),
(28,'같은 글','끝부분 "ready to confront some tricky questions" = 이제 다루기 시작. ④는 "이미 풀렸다"'),
(29,'거미줄','meticulously = thoroughly'),
(30,'같은 글','Ⓐ, Ⓒ, Ⓔ는 거미. Ⓓ the spider’s creation은 거미줄 (정답 선지 ③이 Ⓓ)'),
(31,'같은 글','빈칸 앞 But + 빈칸 뒤 "another castle" → 놀랍게도'),
(32,'남의 의견에 대한 존중','앞 "unnecessary tyranny" + 끝 문장 "a source of happiness" → 행복을 방해하다'),
(33,'같은 글','enjoin = demand'),
(34,'유아의 말과 성별 차이','[III] For example(앞 문장의 예) → [II] Given these differences → [I] And, when conflict arises + Sheldon 소개 → 뒤 문장 She observed'),
(35,'같은 글','"남자아이는 단순 명령문을 쓴다" → 명령문으로 된 선지'),
(36,'적극적 듣기','빈칸 앞 "If your mind wanders" → 얼른 돌아오다(snap back)'),
(37,'같은 글','같은 문장 "an active listener and a ___ listener" + 앞 "signals can be fudged" → 가짜(phony)'),
(38,'화가 들라크루아','artist, 책 삽화, writer는 있음. journalist는 없음(Journals는 책 이름)'),
(39,'같은 글','첫 문장: 프랑스 낭만주의의 중요한 화가. ①입헌 군주제를 세움 ③귀족은 반대편 ④스케치를 바탕으로 그림'),
(40,'같은 글','"combines realism and allegory" → "주로 사실주의"는 틀림')],
'2020 오후':[
(14,'메뚜기와 새','빈칸 뒤 "다른 불운한 생물이 새의 점심이 되었다" → 내 메뚜기는 살았다'),
(15,'수면과 수분','삽입문 끝 "a hormone called vasopressin" → (B) 뒤 It’s released가 그 호르몬'),
(16,'같은 글','첫 문장: 6시간 자는 사람은 수분 부족 위험이 큼'),
(17,'문학과 국가 정체성','첫 문장 "the quest for national identity" = what it was to be English, American, or French'),
(18,'같은 글','빈칸 뒤 "that is, the specificity of the vernacular of particular cultures" → 장소감(place)'),
(19,'같은 글','첫 문장 "philosophy was replaced by literature" + 중간 "Literature was best suited to this task"'),
(20,'읽기와 뇌','빈칸 뒤 인용 "when you read, you have more time to think"'),
(21,'같은 글','앞 "읽기에는 멈춤 버튼이 있다" ↔ 뒤 "말은 멈추지 않는다" = However'),
(22,'잠재의식 광고 실험','see = perceive'),
(23,'같은 글','앞 "too short a time for anyone to actually see" → subliminal(잠재의식의). sublingual(혀 밑의)은 모양 함정'),
(24,'개 비디와 상어','surfaced = appeared'),
(25,'같은 글','마지막 문장 "Biddy must have sensed danger"'),
(26,'페니실린 발견','앞에서 계속 말한 penicillin, fungus를 다시 가리키는 말 → substance(물질)'),
(27,'같은 글','중간 "휴가에서 돌아오니 이상한 일이 생겨 있었다" = 우연한 발견'),
(28,'서부 개척자 시먼스','ⓐ 앞 "they were optimistic" + 뒤 "This did not stop him" = determined. ⓑ 뒤 "However ~ he did not listen" = discouraged(말렸다)'),
(29,'같은 글','첫 문장 "understood that they faced a difficult journey"'),
(30,'뇌와 신경계','ⓐ 뒤 "environmental sensory information" = external. ⓑ 뒤 "visceral ~ heart, stomach" = internal'),
(31,'같은 글','첫 문장 "the brain as the organ controlling the nervous system" + 끝 In short'),
(32,'식물의 색과 향','[III] in turn(상대편 이야기) → [I] This occurs → [II] our own biases → 뒤 문장(인간의 색각)'),
(33,'같은 글','둘째 문장(식물이 동물을 끌어들임) + [III](동물도 이득) = 함께 진화'),
(34,'대학의 교육과 훈련','글의 흐름은 "대학이 취업 준비에 끌려간다". Ⓓ 자리에는 취업 시장이 아닌 다른 것이 와야 맞음 (정답 선지 ④가 Ⓓ)'),
(35,'같은 글','앞 "교육 프로그램을 실행하지 못한다" → 뒤 "excellence를 외친다" = Instead'),
(36,'복제양 돌리','ⓐ 뒤 주절이 had already been → before. ⓒ 뒤 주절이 had been → by the time'),
(37,'같은 글','같은 문장 "from an adult sheep cell, not an ___ one" → adult의 반대 = embryonic(배아의)'),
(38,'같은 글','"cloned Dolly in the laboratory" ↔ 실험실 밖에서 만들어졌다'),
(39,'게릴라 마케팅','ⓐ 앞 이마 문신 사례 = extreme. ⓑ 뒤 벤치를 초콜릿처럼 칠한 예 = unexpected'),
(40,'같은 글','첫 문단 끝의 정의 "uses surprising ways to advertise ~ and get people’s attention". ③always ④마지막 문장과 반대')],
'2021 오후1':[
(15,'정직을 가르치는 동화','첫 문장 "the virtue of honesty" + 빈칸이 있는 마지막 문장이 결론'),
(16,'마라도나','빈칸 뒤 "to the hand of God" → divine(신의)'),
(17,'같은 글','No. 10, Golden Boy, bewitching style은 있음. 대표팀 감독 시절은 "ill-fated(불운한)" → Great leader 아님'),
(18,'같은 글','셋째 문단 "reputation was tarnished by his addictions". ②Golden Boy는 마라도나만 ③conflicting accounts ④three days'),
(19,'과학 기술과 인류','such는 바로 앞 문장 끝 "exterminating the human species and all life on this planet"'),
(20,'같은 글','삽입문 If so = "그들이 우리의 운명을 알고 회의를 연다면". 마지막 문장 뒤 [D] (시험지 선지는 ③이 B로 잘못 인쇄됨)'),
(21,'게임 이론과 주파수 경매','"pay for their licences what they think they are worth" → 값어치가 있는 것은 면허 (정답 선지 ③이 Ⓒ)'),
(22,'같은 글','통신 회사는 큰돈을 냄 → "양쪽 모두에 이익"은 틀림'),
(23,'같은 글','첫 문단 "changed their minds more or less overnight after the American government decided to auction"'),
(24,'촉매와 효소','효소는 반응을 일으키고 조절함. spectators(구경꾼)만 반대 뜻'),
(25,'같은 글','"enzymes, which are the indispensable ~ of chemical reactions in the body" ↔ 몸에는 촉매가 필요 없다'),
(26,'재판 생중계','빈칸 뒤 a motion → file a motion(신청서를 내다)'),
(27,'같은 글','subject A to B = expose'),
(28,'같은 글','첫 문단 "because of national and international interest in the case"'),
(29,'hard-wired라는 말','컴퓨터 → 눈과 뇌 → 타고난 성향으로 뜻이 넓어짐 = By extension'),
(30,'같은 글','첫 문장 "gift from computing ~ dates from the late 1960s" ↔ 어디서 처음 쓰였는지 모른다'),
(31,'로제의 유의어 사전','글 전체가 로제 사전이 만들어진 과정. ③인기는 끝부분만'),
(32,'같은 글','"Amarakosha, arguably the first" → 로제가 최초는 아님'),
(33,'제2형 당뇨','[C] 환자 수 → [A] But there is hope, the numbers → [B] these numbers can be reduced'),
(34,'같은 글','"줄이고, 예방하고, 일부는 완화" ↔ cure(완치)'),
(35,'원숭이의 공정성','같은 문장 "animals may have ~ previously thought was the ___ domain of humans" → 인간만의(sole)'),
(36,'같은 글','중간 "animals may have an appreciation for fairness". ①always ③지문은 "one of the first" ④지문은 "a lot of results"'),
(37,'대기의 순환','watched with equipment(도구), looks like(~처럼 보이다)'),
(38,'같은 글','둘째 문장 "If observed for long enough clear patterns emerge"'),
(39,'은둔자','deliberately = intentionally'),
(40,'같은 글','"aiming deliberately to be strangers" = 스스로 택함 ↔ 타고난 성향')]}
for e in EX: assert [r[0] for r in REC[e]]==sorted(R[e]),e
s='# 국민대 독해 (14·15~40번)\n\n'+SRC+'''
## 전체 모양
- 한 회에 **독해 26~27문제, 지문 12~13개**, 100점 중 약 70점
- 지문 하나에 1~3문제. **한 지문에 서로 다른 유형을 묶습니다**(빈칸 + 일치, 동의어 + 제목, 순서 + 주제)
- 지문 길이는 짧은 것 5~8줄, 긴 것 15~20줄. 60분에 12~13개를 읽어야 해서 지문당 3분 30초가 기준입니다
- 유형이 12가지입니다. 경기대처럼 주제·일치·추론만 나오지 않고 **빈칸, 연결어, 동의어, 지시어, 순서, 삽입**이 지문마다 붙습니다

## 유형별 문항 수와 정답 번호
| 유형 | 2020 오전 | 2020 오후 | 2021 오후1 | 합계 | ① | ② | ③ | ④ |
|---|---|---|---|---|---|---|---|---|
'''
for t,l in LAB.items():
    xs=[(e,a) for e,n,p,tt,a in it if tt==t]
    s+='| %s | %s | %d | %s |\n'%(l,' | '.join(str(sum(1 for e,a in xs if e==ex)) for ex in EX),len(xs),c4([a for e,a in xs]))
xs=[a for e,n,p,tt,a in it if p=='R'];s+='| **합계** | 26 | 27 | 26 | %d | %s |\n'%(len(xs),c4(xs))
s+='''
- **빈칸 계열(빈칸 1개, 짝, 안 맞는 것, 연결어)이 27문제**로 가장 많고, 일치·불일치가 22문제, 주제·제목이 10문제입니다
- 추론(infer) 문제는 3회 동안 한 번도 따로 나오지 않았습니다
- 2020 오후는 주제·제목이 6문제, 2021은 불일치가 7문제였습니다. 회차마다 비중이 달라 어느 유형이 많을지는 예측할 수 없습니다

## 1. 주제·제목 (10문제)
| 근거가 있던 곳 | 문항 수 | 문항 |
|---|---|---|
| 첫 1~2문장 | 5 | 2020 오후 16, 19, 31, 33 / 2021 38 |
| 마지막 문장·마지막 문단 | 3 | 2020 오전 15, 25 / 2020 오후 25 |
| 글 전체 (이야기, 과정) | 2 | 2020 오후 27 / 2021 31 |

- **첫 문장으로 안 풀리면 마지막 문장**을 봅니다. 사례나 이야기로 시작하는 글(빚진 세 사람, 개 비디, 쌍둥이 실험)은 결론이 맨 끝에 있었습니다
- 선지는 짧은 명사구입니다(The Origin of English Thesaurus, the role of literature)
- 오답의 모양: 지문 일부만 가리키는 것(2021 31 ③ 인기, 2021 38 ① 열대 저기압), 지문에 없는 것(2020 오전 25 ① 검소의 미덕), 방향이 반대인 것(2020 오전 15 ① Practice makes perfect)
- 정답 번호: ① 3, ② 1, ③ 2, ④ 4

## 2. 일치 (8문제)와 불일치 (14문제)
### 선지 순서와 지문 순서
- 선지의 근거 위치를 지문에서 찾을 수 있었던 16문제를 대조했습니다. **선지 순서가 지문 순서와 같았던 것은 4문제**(2020 오전 18, 2020 오후 40, 2021 22, 2021 36)이고 **12문제는 섞여 있었습니다**
- ①이 지문 끝, ④가 지문 앞에 있는 식으로 뒤집힌 문제도 있었습니다(2021 18, 2021 25)
- 그래서 "①은 첫 문단, ④는 끝 문단"으로 짐작하면 안 됩니다. **선지의 고유명사, 숫자, 핵심 명사를 지문에서 찾아가는 방식**으로 풀어야 합니다

### 일치 문제의 정답이 있던 곳
| 근거 위치 | 문항 수 | 문항 |
|---|---|---|
| 첫 문단 (첫 문장 포함) | 5 | 2020 오전 39, 2020 오후 29·40, 2021 23·28 |
| 중간 | 2 | 2020 오전 18, 2021 36 |
| 끝 문단 | 1 | 2021 18 |

- 일치 문제의 정답은 **지문 앞쪽을 다른 말로 바꾼 것**이 많았습니다(tarnished → tainted, changed their minds overnight → turned the tide)
- 정답 번호: ② 5, ① 2, ③ 1, ④ 0

### 일치 문제의 오답에 들어간 말
| 말 | 문항 | 지문 |
|---|---|---|
| always | 2021 36 ①, 2020 오후 40 ③ | usually, Not all |
| the first | 2021 36 ③ | one of the first |
| consistently | 2021 18 ③ | conflicting accounts |
| indefinite | 2021 18 ④ | three days |
| permanently | 2020 오전 39 ① | 입헌 군주제 수립 |
| still | 2021 23 ① | 하룻밤 사이에 생각을 바꿈 |

- **always, first, only, never, all, still처럼 딱 잘라 말하는 선지는 오답**이었습니다. 지문은 usually, one of, some, may로 말합니다

### 불일치 문제의 정답이 만들어진 방식
| 방식 | 문항 수 | 예 |
|---|---|---|
| 지문에 없는 항목 | 5 | 이력서 형식의 종류, 투자로 돈 버는 법, 대량 해고, journalist, Great leader |
| 정도를 키우거나 한정어를 바꿈 | 5 | ready to confront → already solved, combines → predominantly, arguably the first → the first, reduced → cure, 한쪽 이익 → both sides |
| 반대로 바꿈 | 4 | in the laboratory → outside, indispensable → do not need, from computing → remains in the dark, deliberately → naturally |

- 정답 번호: ② 6, ③ 5, ④ 2, ① 1. **①이 정답인 경우는 14문제 중 1문제**뿐이었습니다
- 나머지 세 선지는 지문을 다른 말로 옮긴 것이라, 세 개를 확인해 지우는 것보다 **이상한 한 개를 먼저 찾는 것**이 빠릅니다

## 3. 빈칸 (빈칸 1개 16문제)
### 근거가 있던 곳
| 근거 위치 | 문항 수 | 문항 |
|---|---|---|
| 빈칸과 같은 문장 | 8 | 2020 오전 19, 22, 37 / 2020 오후 18, 37 / 2021 16, 26, 35 |
| 바로 앞 문장이나 바로 뒤 문장 | 5 | 2020 오전 31, 36 / 2020 오후 14, 20, 23 |
| 글 전체의 흐름 | 3 | 2020 오전 32 / 2020 오후 26 / 2021 15 |

| 방향 | 문항 수 |
|---|---|
| 빈칸 뒤에 근거 | 8 |
| 빈칸 앞에 근거 | 8 |

- **16문제 중 13문제는 빈칸이 있는 문장과 그 앞뒤 한 문장 안에 근거**가 있었습니다. 지문을 처음부터 다 읽지 않고 빈칸 주변 세 문장을 먼저 봅니다
- 근거의 모양: that is 뒤 풀이(2020 오후 18), not A but B·A and B의 건너편(2020 오후 37, 2020 오전 37), 뒤따르는 예나 인용(2020 오후 20), 빈칸 뒤의 짝 단어(range from A to B, file a motion, to the hand of God)
- 빈칸이 글의 마지막 문장에 있으면 결론 자리입니다(2020 오전 31, 37 / 2020 오후 14, 18 / 2021 15)
- 정답 번호: ① 10, ② 2, ③ 1, ④ 3. 유형별 쏠림 중 가장 뚜렷합니다

### 빈칸 2개 짝 (4문제)
- 두 빈칸의 근거가 각각 따로 있습니다. **쉬운 빈칸 하나로 선지를 둘로 줄이고** 나머지 빈칸으로 결정합니다
- 2020 오후 28: ⓑ 뒤 "However, he did not listen"으로 discouraged를 먼저 정하면 ①②만 남음
- 2021 37은 뜻이 아니라 전치사 문제였습니다(with 도구, like ~처럼)

### 빈칸에 안 맞는 것 (2문제)
- 선지 넷 중 셋이 같은 뜻이고 하나만 다릅니다. **같은 뜻 셋을 묶으면** 지문을 안 봐도 답이 보입니다(came to, woke up, came round ↔ saw to / agents, mediators, regulators ↔ spectators)

## 4. 연결어 (5문제)
| 문항 | 정답 | 앞뒤 관계 |
|---|---|---|
| 2020 오전 21 | However / As a result | 예상과 다름 / 원인 → 결과 |
| 2020 오후 21 | However | 읽기 ↔ 듣기 |
| 2020 오후 35 | Instead | 못 함 → 그 대신 |
| 2020 오후 36 | before / by the time | 주절이 had p.p.인 시간 접속사 |
| 2021 29 | By extension | 뜻이 넓어짐 |

- 빈칸 앞 문장과 뒤 문장을 한 줄씩 요약해 **같은 방향(그래서, 게다가)인지 반대 방향(그러나, 대신)인지**만 정하면 됩니다
- 5문제 중 3문제가 반대 방향이었습니다(However 2, Instead 1)

## 5. 지시 대상 (5문제)
- "가리키는 것이 다른 하나"(2020 오전 27, 30): 넷 중 셋이 같은 대상입니다. 거미 / 거미줄처럼 **대상과 그 대상이 만든 것**을 구별합니다
- "밑줄이 가리키는 것"(2020 오후 17, 2021 19, 21): **바로 앞 문장의 끝부분**을 가리켰습니다. such, this, it은 앞 문장으로 돌아가 대입합니다
- 정답 번호: ① 2, ③ 3

## 6. 순서 배열 (3문제)과 문장 삽입 (2문제)
| 문항 | 정답 | 첫 조각을 정한 신호 | 끝 조각을 정한 신호 |
|---|---|---|---|
| 2020 오전 34 | [III]-[II]-[I] | [III] For example (주어진 글의 예) | [I]의 Sheldon → 뒤 문장 She |
| 2020 오후 32 | [III]-[I]-[II] | [III] in turn (주어진 글의 상대편) | [II]의 our own biases → 뒤 문장 we humans |
| 2021 33 | [C]-[A]-[B] | [C] 환자 수치 (주어진 글의 위험에 이어짐) | [B] → 뒤 문장 Here are some actions |

- **3문제 모두 마지막 기호([III], [C])가 맨 앞**이었고, 주어진 순서 그대로([I]-[II]-[III])는 한 번도 정답이 아니었습니다
- 각 조각의 첫 단어를 봅니다: For example, in turn, But, This, these + 명사, She, And
- 조각 뒤에 이어지는 문장이 있으면 그 문장의 대명사(She, these)와 맞는 조각이 마지막입니다
- 문장 삽입: 삽입문 끝의 새 명사(vasopressin)를 받는 대명사(It) 앞, 또는 삽입문 첫머리 If so가 받는 내용 뒤

## 7. 지문 속 동의어 (8문제)
- 표와 특징은 **① 어휘·동의어** 탭에 있습니다
- 지문 속 동의어는 **쉬운 단어의 문맥 속 뜻**을 묻는 경우가 많았습니다(see, subject, surfaced)

## 지문 소재
| 소재 | 2020 오전 | 2020 오후 | 2021 오후1 |
|---|---|---|---|
| 1인칭 이야기·일화 | 개 산책 도우미, 거미줄 | 메뚜기, 개 비디 | 없음 |
| 인물·역사 | 들라크루아 | 플레밍, 시먼스 | 마라도나, 로제 |
| 과학·의학 | 쌍둥이 실험, 의식 | 수면, 뇌, 식물, 복제양 | 촉매, 당뇨, 원숭이, 대기 |
| 사회·경제·언어 | 이력서, 가십, 경제학, 빚, 듣기, 유아 언어 | 문학, 읽기, 광고, 대학, 마케팅 | 동화, 과학 기술, 게임 이론, 재판, hard-wired, 은둔자 |

- 2020학년도 두 회에는 이야기 글이 2개씩 있었고 제목·빈칸이 붙었습니다. 이야기 글의 제목은 마지막 문장에서 나왔습니다

## 회차별 문항 기록
'''
for e in EX:
    s+='### %s\n| 번호 | 소재 | 유형 | 정답 | 근거와 오답이 틀린 이유 |\n|---|---|---|---|---|\n'%e
    for n,topic,why in REC[e]: s+='| %d | %s | %s | %s | %s |\n'%(n,topic,T[R[e][n]],N[KEY[e][n-1]-1],why)
    s+='\n'
open(D+'reading.md','w',encoding='utf-8').write(s)
# ---------- tips
open(D+'tips.md','w',encoding='utf-8').write('''# 국민대 풀이 팁 (시험 직전 정리)

'''+SRC+'''
## 한눈에
- 40문항 60분 100점. **독해가 약 70점**, 문법·동의어·문장완성이 약 30점
- 1~14번을 10분 안에 끝내고 독해에 46분을 씁니다
- 독해는 유형이 12가지라 **지문을 읽기 전에 문제부터 보고** 무엇을 찾을지 정합니다

## 시간 배분
| 구간 | 문항 | 시간 | 문제당 |
|---|---|---|---|
| 문법 1~4번 | 4 | 3분 | 45초 |
| 동의어 | 5~6 | 3분 | 30초 |
| 문장완성 | 3~5 | 4분 | 1분 |
| 독해 | 26~27 (지문 12~13개) | 46분 | 지문당 3분 30초 |
| 마킹·확인 | | 4분 | |

- 독해에서 한 지문에 5분을 넘기면 표시하고 넘어갑니다. 뒤쪽 지문에 빈칸·동의어처럼 빨리 풀리는 문제가 있습니다

## 영역별 한 줄
| 영역 | 필요한 스킬 |
|---|---|
| 문법 | 밑줄 앞뒤만 확인. 동사 뒤 모양(to, -ing), 전치사가 빠졌는지, which 뒤가 완전한 문장인지 |
| 동의어 | 문장에 넣어 방향(좋다·나쁘다, 는다·준다)을 정함. 쉬운 단어는 아는 뜻으로 고르지 않음 |
| 문장완성 | 빈칸과 같은 뜻의 말을 글 안에서 찾음. 콜론·쉼표·대시 뒤, this 앞 문장 |
| 독해 주제·제목 | 첫 문장 → 안 되면 마지막 문장 |
| 독해 일치 | 선지 핵심어로 지문을 찾아감. always, first, only가 든 선지는 의심 |
| 독해 불일치 | 지문에 없는 것, 정도를 키운 것, 반대로 바꾼 것을 먼저 찾음 |
| 독해 빈칸 | 빈칸 문장과 앞뒤 한 문장 |
| 독해 연결어 | 앞뒤 문장이 같은 방향인지 반대인지 |
| 독해 지시어 | 바로 앞 문장 끝 |
| 독해 순서 | 조각 첫 단어(For example, in turn, But, This)와 뒤 문장의 대명사 |

## 독해 푸는 순서 (한 지문)
- **1.** 지문 아래 문제를 먼저 읽고 유형을 확인
- **2.** 동의어, 빈칸, 연결어, 지시어 문제는 지문을 읽어 내려가다 그 자리에서 바로 풂
- **3.** 일치·불일치는 선지 넷의 핵심어에 밑줄을 긋고 지문을 읽음
- **4.** 주제·제목은 다 읽은 뒤 첫 문장과 마지막 문장으로 확인

## 정말 모를 때 고르는 기준
- 표본이 3회분이라 강한 근거는 아닙니다. 두 개가 남아 못 고를 때만 쓰세요

| 유형 | 3회 동안 많이 나온 번호 |
|---|---|
| 독해 빈칸 1개 | ① (16문제 중 10) |
| 독해 일치 | ② (8문제 중 5) |
| 독해 불일치 | ② 또는 ③ (14문제 중 11). ①은 1번뿐 |
| 독해 주제·제목 | ① 또는 ④ (10문제 중 7) |
| 순서 배열 | 마지막 조각으로 시작하는 선지 (3문제 모두) |
| 문법 | ② (12문제 중 6) |
| 문장완성 | ① 또는 ④ (12문제 중 10). ②는 0번 |
| 동의어 | ③ 또는 ④ (17문제 중 12) |

- 전체 120문항으로 보면 네 번호가 28~32회로 고릅니다. 한 번호로 밀어 찍는 것은 이득이 없습니다

## 이 자료의 한계
- 시험지가 2020·2021학년도 3회분뿐입니다. 그 뒤 시험은 공개되지 않아 문항 수, 배점, 유형이 지금도 같은지 확인하지 못했습니다
- 단어가 반복되는지는 3회로 판단할 수 없었습니다. 겹친 단어는 deliberately 한 개였습니다
- 형식이 달라져 있으면 영역별 스킬(근거 위치, 오답 방식)만 가져다 쓰세요
''')
print('ok')
