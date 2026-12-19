from km_data import *
import collections
C=collections.Counter;it=list(items());D='/home/claude/home/transfer-2027/schools/kookmin/'
c4=lambda xs:' | '.join(str(C(xs)[k]) for k in (1,2,3,4))
SRC='- 자료: 2020학년도 오전·오후, 2021학년도 오후1 시험지와 학교 정답표 (3회분 120문항). 2022학년도부터는 시험지가 공개되지 않아 지금도 같은 형식인지는 확인하지 못했습니다\n- 정답은 학교 정답표이고, 유형 분류·근거 위치·풀이 방법은 제 분석입니다\n'
# ---------- overview
open(D+'overview.md','w',encoding='utf-8').write('''# 국민대 시험 개요

## 시험 형식
- 전형 방법: 1단계 영어고사 → 2단계(서류 합산)
- 필기고사: 2026.12.20(일). 시간과 고사장은 수험표와 입학처 공지로 확인
- 기출 3회 모두 **40문항 60분, 100점 만점**, 4지선다
- 배점은 문항마다 2점, 2.5점, 3점. 문법·동의어는 2점, 문장완성은 2.5점, 독해는 2.5점이나 3점

## 영역별 구성 (기출 3회)
| 영역 | 2020 오전 | 2020 오후 | 2021 오후1 | 문제 모양 |
|---|---|---|---|---|
| 문법 | 1~4번 (4) | 1~4번 (4) | 1~4번 (4) | 밑줄 4개 중 틀린 것 고르기 |
| 동의어 | 5~10번 (6) | 5~10번 (6) | 5~9번 (5) | 문장 속 밑줄 단어와 뜻이 가까운 것 |
| 문장완성 | 11~14번 (4) | 11~13번 (3) | 10~14번 (5) | 1~3문장짜리 글의 빈칸 |
| 독해 | 15~40번 (26) | 14~40번 (27) | 15~40번 (26) | 지문 12~13개, 지문당 1~3문제 |

## 영역별 점수
| 영역 | 2020 오전 | 2020 오후 | 2021 오후1 |
|---|---|---|---|
| 문법 | 8점 | 8점 | 8점 |
| 동의어 | 12점 | 12점 | 10점 |
| 문장완성 | 10점 | 7.5점 | 12.5점 |
| 독해 | 70점 | 72.5점 | 69.5점 |

- **독해가 100점 중 약 70점**입니다. 문법은 4문제 8점뿐입니다
- 1~14번(30점)을 10분 안에 끝내고 독해에 45분 이상을 쓰는 시험입니다

## 경기대와 다른 점
| | 경기대 | 국민대 |
|---|---|---|
| 문법 | 빈칸에 알맞은 것 10문제 | 틀린 밑줄 찾기 4문제 |
| 어휘 | 대화문·문장 빈칸 20문제 | 동의어 5~6문제 + 문장완성 3~5문제 |
| 독해 | 10문제, 주제·일치·추론 | 26~27문제, 유형 12가지 |
| 독해 속 문제 | 빈칸·동의어 없음 | 빈칸, 연결어, 동의어, 지시어, 순서, 삽입이 지문마다 섞임 |

## 각 탭에 넣은 내용
- **① 어휘·동의어**: 동의어 25문제(1~14번 구간 17 + 독해 속 8) 전체 표, 구성, 단어 반복 여부
- **문장 빈칸**: 문장완성 12문제 전체 표와 단서 찾는 법
- **② 문법**: 12문제 전체 표, 나온 항목, 공부할 순서
- **③ 독해**: 유형 12가지별 문항 수, 근거 위치, 선지 순서, 오답 방식, 회차별 문항 기록
- **정답 번호 정리**: 영역별·유형별 정답 번호 분포
- **풀이 팁**: 시험 직전 정리

## 출처
- 국민대 모집요강 p.5
'''+SRC)
# ---------- grammar
G=[('2020 오전',1,'④','lead to','leading to','분사구문','can be beaten 뒤에 접속사 없이 동사가 또 올 수 없음'),
('2020 오전',2,'③','anyone whoever comes','anyone who comes','관계사','앞에 anyone(선행사)이 있으면 whoever를 못 씀'),
('2020 오전',3,'②','a process which human beings express','a process in which (by which)','전치사 + 관계대명사','which 뒤가 빠진 것 없는 완전한 문장'),
('2020 오전',4,'②','He usually accompanies with a child','is accompanied by a child','동사의 쓰임 (타동사·수동)','accompany는 전치사 없이 목적어를 받는 동사'),
('2020 오후',1,'①','was reluctant let','was reluctant to let','to부정사','be reluctant to 동사원형'),
('2020 오후',2,'②','a sailor to going out','a sailor going out','분사','명사 뒤에서 꾸미는 현재분사. 뒤의 and having과 짝'),
('2020 오후',3,'④','With that influx, come a need','comes a need','수일치 (도치)','주어가 뒤에 있는 a need(단수)'),
('2020 오후',4,'②','He mentioned me that','mentioned to me that','동사의 쓰임 (전치사)','mention은 사람을 바로 목적어로 못 받음. told me, reminded me, informed me는 가능'),
('2021 오후1',1,'②','come to knowing','come to know','to부정사','have + 목적어 + 동사원형(come), come to 동사원형(~하게 되다)'),
('2021 오후1',2,'①','an assertion which ~ has given his assent','to which','전치사 + 관계대명사','give assent to. 뒤가 완전한 문장'),
('2021 오후1',3,'③','dooms them being enslaved','dooms them to being enslaved','동사의 쓰임 (전치사)','doom A to B'),
('2021 오후1',4,'②','a satisfied sense of direction','a satisfying sense','감정 분사','사물(sense)이 만족을 주는 쪽이므로 -ing')]
ga=[KEY[e][n-1] for e,n,*_ in G]
s='# 국민대 문법 (1~4번)\n\n'+SRC+'''
## 문제 모양
- 3회 모두 1~4번, 4문제, 각 2점. **밑줄 4개 중 틀린 것 하나 고르기**만 나왔고 빈칸형은 없었습니다
- 문장이 2~4줄로 깁니다. 내용을 다 해석하지 않고 밑줄 앞뒤만 확인해도 풀리는 문제였습니다

## 12문제 전체
| 회차 | 번호 | 정답 | 틀린 부분 | 고치면 | 항목 | 이유 |
|---|---|---|---|---|---|---|
'''
for e,n,a,w,f,cat,why in G: s+='| %s | %d | %s | %s | %s | %s | %s |\n'%(e,n,a,w,f,cat,why)
s+='''
## 나온 항목
| 항목 | 문항 수 | 문항 |
|---|---|---|
| 준동사 (to부정사, 분사, 분사구문) | 4 | 2020 오전 1, 2020 오후 1·2, 2021 1 |
| 동사의 쓰임 (전치사가 필요한가, 수동인가) | 3 | 2020 오전 4, 2020 오후 4, 2021 3 |
| 전치사 + 관계대명사 | 2 | 2020 오전 3, 2021 2 |
| 관계사 who / whoever | 1 | 2020 오전 2 |
| 수일치 (도치) | 1 | 2020 오후 3 |
| 감정 분사 (-ed / -ing) | 1 | 2021 4 |

- **12문제 중 5문제가 "전치사 하나가 빠졌거나 남은 것"**이었습니다(in which, to which, mention to, doom to, accompany with). 국민대 문법에서 가장 눈에 띄는 특징입니다
- 시제, 가정법, 조동사, 비교급 문제는 3회 동안 한 번도 나오지 않았습니다

## 공부할 순서
- **1. 동사 뒤 모양**: 동사마다 뒤에 to부정사가 오는지, -ing가 오는지, 동사원형이 오는지 (be reluctant to, come to, have + 목적어 + 동사원형)
- **2. 전치사가 필요한 동사와 필요 없는 동사**
- **3. 관계대명사 뒤 문장이 완전한지**: 완전하면 전치사 + which 또는 where가 필요
- **4. 한 문장에 동사가 둘이면** 접속사가 있는지, 없으면 하나는 분사여야 함
- **5. 주어와 동사의 수**: 주어가 뒤로 간 문장(도치)과 주어가 긴 문장

### 전치사가 필요 없는 동사 (타동사)
| 동사 | 틀린 모양 | 맞는 모양 |
|---|---|---|
| accompany | accompany with him | accompany him |
| discuss | discuss about it | discuss it |
| marry | marry with her | marry her |
| reach | reach to the city | reach the city |
| resemble | resemble with him | resemble him |
| enter | enter into the room | enter the room |
| attend | attend to the meeting (참석) | attend the meeting |
| approach | approach to him | approach him |
| mention | mention about it | mention it |

### 사람을 바로 목적어로 못 받는 동사 (to가 필요)
| 동사 | 맞는 모양 |
|---|---|
| mention, explain, say, suggest, announce, propose | 동사 + to 사람 + that ~ |
| tell, remind, inform, notify, assure, convince | 동사 + 사람 + that ~ (inform, notify, remind는 of도 가능) |

### 전치사와 짝인 동사
| 동사 | 모양 |
|---|---|
| doom | doom A to B |
| attribute, ascribe, owe | A to B |
| prevent, keep, stop, prohibit | A from -ing |
| deprive, rob, relieve | A of B |
| provide, supply, present | A with B |
| regard, think of, look upon | A as B |
| give assent, object, be opposed, be used, look forward | to + 명사·-ing |

## 푸는 순서
- **1.** 밑줄이 동사면: 주어와 수가 맞는지, 능동·수동이 맞는지, 뒤에 전치사가 필요한지 확인
- **2.** 밑줄이 to부정사·-ing면: 앞 동사·형용사가 어떤 모양을 받는지 확인
- **3.** 밑줄이 which, that, who면: 뒤 문장에 빠진 자리가 있는지 확인
- **4.** 밑줄이 형용사·분사면: 꾸미는 명사가 감정을 느끼는 쪽(-ed)인지 주는 쪽(-ing)인지 확인
- **5.** 남은 밑줄은 뜻이 아니라 품사만 확인 (형용사 자리에 부사가 왔는지 등)

## 정답 번호
| | ① | ② | ③ | ④ |
|---|---|---|---|---|
| 12문제 | %s |

- ②가 12문제 중 %d문제였습니다. 다만 12문제뿐이라 찍는 기준으로 삼기에는 표본이 작습니다
- 첫 밑줄(①)과 마지막 밑줄(④)보다 **문장 중간의 동사·관계사 밑줄**이 답인 경우가 많았습니다
'''%(c4(ga),C(ga)[2])
open(D+'grammar.md','w',encoding='utf-8').write(s)
# ---------- vocab
S=[('2020 오전',5,'congenial','마음이 맞는','kindred','비슷한, 마음이 통하는','virtuous 덕 있는, romantic, immortal 불멸의'),
('2020 오전',6,'delusion','착각','misconception','오해','belief 믿음, confidence 자신감, abstraction 추상'),
('2020 오전',7,'proverbial','속담에 나올 만큼 잘 알려진','well-known','잘 알려진','provable 증명할 수 있는(모양 비슷), illuminating, controversial'),
('2020 오전',8,'susceptibility','걸리기 쉬움','vulnerability','취약함','defence 방어, immunity 면역(반대), insensitivity 둔감'),
('2020 오전',9,'has decried','비난했다','has criticized','비판했다','pleaded 간청했다, triggered 촉발했다, emphasized'),
('2020 오전',10,'convictions','신념','principles','원칙, 신조','boosts, aptitudes 적성, conventions 관습(모양 비슷)'),
('2020 오후',5,'featured','눈에 띄게 내세웠다','highlighted','부각했다','created, liquidated 청산했다, distributed'),
('2020 오후',6,'drown out','(소리를) 덮어서 안 들리게 하다','overwhelm','압도하다','dualize, amplify 키우다(반대), worsen'),
('2020 오후',7,'intact','손상되지 않은','untouched','손대지 않은','inactive 활동하지 않는(모양 비슷), obsolete 낡은, struggling'),
('2020 오후',8,'surefire','확실한','foolproof','실패할 리 없는','bold, supple 유연한, popular'),
('2020 오후',9,'replenished','다시 채워졌다','restored','회복되었다','recycled, removed, revolved (넷 다 re-)'),
('2020 오후',10,'go the full distance','끝까지 가다','pursue to the end','끝까지 추구하다','travel the farthest(글자 그대로 뜻), keep to themselves, jeopardize their lives'),
('2021 오후1',5,'retard','늦추다','slow down','늦추다','level off 안정되다, speed up(반대), smooth out'),
('2021 오후1',6,'lot','처지, 형편','condition','상태, 형편','debt 빚, bargain 거래, adversity 역경'),
('2021 오후1',7,'untoward','뜻밖의, 부적절한','unusual','보통이 아닌','unfaithful, arbitrary 제멋대로인, never-ending'),
('2021 오후1',8,'obliquely','비스듬히','diagonally','대각선으로','spirally 나선형으로, squarely 똑바로, vertically 수직으로'),
('2021 오후1',9,'The sting in the tail','이야기 끝의 뜻밖의 씁쓸한 대목','The unpleasant pain','불쾌한 고통','The unexpected twist, The inevitable conclusion, The most important lesson')]
S2=[('2020 오전',17,'soaked / unleashed','흠뻑 젖은 / 목줄이 풀린','wet / untied','젖은 / 풀린'),
('2020 오전',23,'precedence','우선','priority','우선순위'),
('2020 오전',29,'meticulously','꼼꼼하게','thoroughly','철저하게'),
('2020 오전',33,'enjoin','명하다, 요구하다','demand','요구하다'),
('2020 오후',22,'see','(실제로) 알아보다','perceive','지각하다'),
('2020 오후',24,'surfaced','수면 위로 나타났다','appeared','나타났다'),
('2021 오후1',27,'subject (동사)','~을 겪게 하다','expose','노출시키다'),
('2021 오후1',39,'deliberately','일부러','intentionally','의도적으로')]
sa=[KEY[e][n-1] for e,n,*_ in S];sb=[KEY[e][n-1] for e,n,*_ in S2];N='①②③④'
s='# 국민대 동의어\n\n'+SRC+'''
## 구성
- **1~14번 구간에 5~6문제**(각 2점), **독해 지문 속에 2~4문제**(2.5점이나 3점)가 더 나옵니다. 한 회에 동의어가 7~10문제입니다
- 단어만 주지 않고 **1~3문장짜리 글 속에 밑줄**을 긋습니다. 앞뒤 문맥으로 뜻을 짐작할 수 있는 문제가 많습니다
- 선지는 단어 4개. 구(phrase) 밑줄이면 선지도 구

## 5~10번 구간 17문제
| 회차 | 번호 | 밑줄 | 뜻 | 정답 | 정답 뜻 | 오답 선지 |
|---|---|---|---|---|---|---|
'''
for e,n,u,um,a,am,w in S: s+='| %s | %d | %s | %s | %s %s | %s | %s |\n'%(e,n,u,um,N[KEY[e][n-1]-1],a,am,w)
s+='''
- 2021 9번은 학교 정답표가 ①입니다. 이 표현의 사전 뜻(끝에 가서 드러나는 뜻밖의 불쾌한 부분)으로는 ②도 그럴듯해서, 학교 정답과 사전 뜻이 깔끔하게 맞지 않는 문항입니다

## 독해 지문 속 동의어 8문제
| 회차 | 번호 | 밑줄 | 뜻 | 정답 | 정답 뜻 |
|---|---|---|---|---|---|
'''
for e,n,u,um,a,am in S2: s+='| %s | %d | %s | %s | %s %s | %s |\n'%(e,n,u,um,N[KEY[e][n-1]-1],a,am)
s+='''
## 밑줄 단어의 종류 (25문제)
| 종류 | 문항 수 | 예 |
|---|---|---|
| 어려운 단어 한 개 | 16 | congenial, susceptibility, replenished, untoward, obliquely, meticulously, enjoin |
| 쉬운 단어의 덜 쓰는 뜻 | 6 | lot(처지), featured(내세웠다), see(알아보다), subject(겪게 하다), convictions(신념), surfaced(나타났다) |
| 구·관용 표현 | 3 | drown out, go the full distance, the sting in the tail |

- **쉬운 단어가 밑줄이면 아는 뜻으로 고르지 말고 문장에 넣어 봅니다.** lot을 "많음"으로, subject를 "주제"로, convictions를 "유죄 판결"로 읽으면 틀립니다
- **정답은 밑줄보다 쉬운 말**인 경우가 많았습니다(slow down, well-known, unusual, condition, wet, appeared, expose)

## 오답이 만들어진 방식
| 방식 | 예 |
|---|---|
| 모양이 비슷한 단어 | proverbial ↔ provable, intact ↔ inactive, convictions ↔ conventions, replenished ↔ recycled·removed·revolved |
| 반대말 | drown out ↔ amplify, retard ↔ speed up, susceptibility ↔ immunity, surfaced ↔ submerged, obliquely ↔ vertically |
| 글자 그대로의 뜻 | go the full distance ↔ travel the farthest |
| 문맥에는 들어가지만 뜻이 다른 말 | delusion ↔ belief, convictions ↔ aptitudes |

- 선지에 **반대말이 있으면 정답은 그 반대쪽 뜻**일 가능성이 높습니다. 반대말끼리는 한 쌍으로 들어갑니다
- 모양이 비슷한 선지는 대부분 오답이었습니다

## 푸는 법
- **1.** 밑줄 단어를 알면 바로 고르고 넘어갑니다. 한 문제 20초
- **2.** 모르면 밑줄을 가리고 문장을 읽어 좋은 뜻인지 나쁜 뜻인지, 늘어나는지 줄어드는지 방향만 정합니다
- **3.** 방향이 반대인 선지와 모양만 비슷한 선지를 지웁니다
- 문맥으로 풀린 예: retard는 뒤의 "암으로 이어지는 몸의 손상"을 막는 힘이므로 늦추다. replenished는 "여름마다 새 눈이 덮인다"가 뒤에 있어 다시 채워지다. drown out은 "밖의 소음 때문에 못 자는 개"가 앞에 있어 소음을 덮다

## 단어가 반복되었나
- **3회 동안 밑줄 단어 25개와 문장완성 정답 12개 중 겹치는 단어는 없었습니다.** 선지끼리도 겹치는 단어를 찾지 못했습니다
- 지문 속 단어가 다음 시험의 문제로 나온 경우는 한 건 있었습니다: **deliberately**는 2020 오전 32~33번 지문에 나왔고 2021 39번에서 밑줄 문제가 되었습니다
- fudge(얼버무리다)는 2020 오전과 2020 오후 지문에 각각 나왔습니다(문제는 아님)
- 시험지가 3회분뿐이라 "반복해서 나오는 단어 목록"을 만들 근거는 없습니다. 국민대 단어 대비는 목록 암기보다 **문맥으로 방향을 정하고 선지를 지우는 연습**이 맞습니다

## 정답 번호
| | ① | ② | ③ | ④ |
|---|---|---|---|---|
| 5~10번 구간 17문제 | %s |
| 독해 속 8문제 | %s |
| 합계 25문제 | %s |
'''%(c4(sa),c4(sb),c4(sa+sb))
open(D+'vocab.md','w',encoding='utf-8').write(s)
print(c4(sa),c4(sb),c4(ga))
