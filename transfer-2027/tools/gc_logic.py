import sys,collections;sys.path.insert(0,'/home/claude/gen')
from gc_data import KEY
C=collections.Counter;S='/home/claude/home/transfer-2027/schools/gachon/';N='①②③④'
# (회차, 번호, 빈칸 문장, 정답 뜻, 단서, 위치, 신호, 오답)
L=[('2026',15,"But this very argument provides ___ for those who claim that most of Douglass’ ideas are now obsolete.",'공격 재료','But + 뒤의 those who claim ~ obsolete(반대편 사람들). 그 주장이 오히려 반대편에 도움이 됨','뒤','대조','impediment 장애, aphorism 경구, dogma 교리'),
('2026',16,"Despite the commercial and cultural giant it would become, MTV’s launch was ___.",'조짐이 좋지 않은','Despite(나중의 성공과 반대) + 뒤 문장의 sceptical, uphill battle','앞뒤','대조','ostentatious 과시하는, fortuitous 우연한, lucrative 돈이 되는'),
('2026',17,"unlike many other mechanized industries where machines ___ workers, the new printing machines required trained compositors",'밀어냈다','unlike. 인쇄기는 숙련공 수요를 늘림 ↔ 다른 산업의 기계는 노동자를 밀어냄','뒤','대조','isolated 고립시켰다, reversed 뒤집었다, stanched 막았다'),
('2026',18,"The invention of television led to predictions about the ___ of radio. The making of movies was to be the death knell of live theater; recorded music, the end of concerts.",'종말','뒤에 같은 틀의 문장이 두 번 나옴: the death knell, the end','뒤','나열','stasis 정체, resurrection 부활, metamorphosis 변신'),
('2026',19,"That is one measure of ___─the right to be mediocre and rewarded for it, rather than the demand to be exceptional just to be seen.",'평등','대시(─) 뒤가 뜻풀이 + 앞 문장의 just as Hollywood ~ about white people','뒤','뒤에서 풀이','artistic constraint 예술적 제약, poetic justice 인과응보, independence 독립'),
('2026',20,"But the impacts of technological change are always shaped by ___. If we believe and behave as though A.I. dominance is a forgone conclusion, we risk making it so.",'사람의 행동','다음 문장의 believe and behave, support, fighting','뒤','뒤에서 풀이','industrial revolution, financial demand, societal necessity'),
('2026',21,"tickets will have to be purchased by American-based fans in the midst of a(n) ___.",'생활비를 감당하기 어려운 위기','다음 문장: 수천 달러 축구 표 ↔ 가족 의료비, 식비','뒤','뒤에서 풀이','security clearance 보안 허가, economic prosperity 경제 번영(반대), political upheaval 정치 격변'),
('2026',22,"we’re increasingly aware of the ___ we can be drawn into online.",'조종 수법','다음 문장의 hijacking and influencing our emotions','뒤','뒤에서 풀이','media addictions 미디어 중독, performative gestures 보여 주기식 행동, cautionary tales 경고성 이야기'),
('2025',15,"This ___ of influences contributed to the uniqueness of the Byzantine Empire.",'융합','This + 명사는 앞 내용을 받음: 로마의 틀 + 그리스 문화','앞','앞 내용 다시 말하기','innovation 혁신, resuscitation 소생, dispersion 분산'),
('2025',16,"Yet even these produced no apparent ill-effects, since the lizards, having eaten, proceeded on their way ___ enough.",'태연하게','같은 문장 앞쪽 no apparent ill-effects(아무 탈이 없었다)','앞','앞 내용 다시 말하기','capriciously 변덕스럽게, irksomely 짜증스럽게, diffidently 자신 없게'),
('2025',17,"the fact that many intellectuals feel compelled to rationalize their own penchant for action movies reveals their continued ___ the old hierarchy of high and low culture.",'~에 대한 집착','Yet ~ overstated(태도 변화는 과장됨) + feel compelled to rationalize(변명해야 한다고 느낌) → 아직 위계를 믿음','앞','대조','controversy over 논란, aversion to 반감(반대), misconception of 오해'),
('2025',18,"After the meritocrats took over in the 1960s, we got ___ in Vietnam and Afghanistan, needless carnage in Iraq, the 2008 financial crisis",'수렁','뒤에 나쁜 일이 나열됨(carnage, crisis, dysfunction). 앞 문장의 좋은 업적과 반대','뒤','나열','attainments 성취(반대), bayous 늪지 강, assemblages 집합'),
('2025',19,"some individuals have no difficulty keeping languages apart. But most individuals do not have such control and are not so ___.",'칸을 나누어 구분하는','앞 문장의 keeping languages apart. But + not이라 같은 뜻이 들어감','앞','앞 내용 다시 말하기','beguiled 현혹된, imperceptible 알아챌 수 없는, disproportionate 불균형한'),
('2025',20,"Kate Scott is now much admired for her ___ spirit, especially her willingness to reject prevailing feminine roles and to travel to foreign lands.",'용감한','especially 뒤가 뜻풀이','뒤','뒤에서 풀이','forlorn 쓸쓸한, desolate 황량한, modest 겸손한'),
('2025',21,"When she recommended that people dispose of books that did not spark joy, the ___ was so intense that Kondo was compelled to affirm publicly that she didn’t hate books.",'반발','so ~ that의 결과: 책을 싫어하지 않는다고 해명해야 했음','뒤','원인·결과','exoneration 면죄, acclaim 찬사(반대), absolution 사면'),
('2025',22,"As a green card holder, I had only a(n) ___ right of residency in America. As a citizen, I would be able to leave the country and have the right to return at any time.",'임시의, 조건부의','only + 다음 문장(시민은 언제든 돌아올 권리)과 대비','뒤','대조','inalienable 빼앗을 수 없는(반대), equal, instantaneous 즉각적인'),
('2024 A형',15,"It is widely assumed that the British form a relatively homogeneous society, but it is an assumption that requires considerable ___. For example, ~",'단서를 달아 제한함','but + 뒤 For example의 반례. qualification은 "자격"이 아니라 "제한, 단서"','뒤','대조','proficiency 능숙함, commiseration 동정, munificence 후함'),
('2024 A형',16,"the happy sequel has been due solely to the ___ of the few. They could not leave him alone; they would not. They kept on savouring him",'끈질긴 고집','다음 문장들: 가만두지 않았다, 계속 읽고 말하고 샀다','뒤','뒤에서 풀이','capricious appreciation 변덕스러운 감상(반대), objective conjecture 객관적 추측, intermittent interest 간헐적 관심(반대)'),
('2024 A형',17,"The habit was passed on successively to their playmates, their mothers, and the dominant males. The process of the ___ took about three years.",'문화 습득·전파','The process of the + 명사는 앞 문장을 받음: 습관이 차례로 전해짐','앞','앞 내용 다시 말하기','transplant 이식, evolution 진화, inheritance 유전 (배운 것이지 물려받은 것이 아님)'),
('2024 A형',18,"try to consume it with a meal, or in one sitting rather than ___ it all day: “I would rather you’re a gulper not a sipper.”",'끼고 있으면서 (조금씩 마시기)','rather than. in one sitting(한 번에) ↔ all day + 뒤 gulper not a sipper','앞뒤','대조','postponing 미루기, devouring 게걸스레 먹기(반대), contemplating 숙고하기'),
('2024 A형',19,"the mere presence of a smartphone in our field of vision is a(n) ___ on our focus.",'소모시키는 것','다음 문장: 잠긴 전화기도 주의력을 달라고 소리침. a drain on은 묶음','뒤','뒤에서 풀이','spot, image, gambit 수'),
('2024 A형',20,"domesticated plants and animals that helped them form large settlements. ~ to transform dry mountain terrain into land suitable for ___ life.",'한곳에 정착한','앞 문장의 form large settlements','앞','앞 내용 다시 말하기','apathetic 무관심한, unwonted 드문, pioneer 개척의'),
('2024 A형',21,"they did not appear to be particularly effective. This makes recasts a somewhat ___ concept to deal with, and research often produces mixed results.",'잡아내기 어려운','This makes(앞 문장이 이유) + 뒤 mixed results','앞뒤','앞 내용 다시 말하기','luculent 명쾌한(반대), locative 위치의, myopic 근시안적인'),
('2024 A형',22,"existed in a delicate balance ~. However, this ___ was knocked out of whack by the COVID pandemic",'균형','this + 명사는 앞 문장의 a delicate balance','앞','앞 내용 다시 말하기','vagary 변덕, conundrum 난제, upheaval 격변 (뒤 내용에 끌리는 오답)'),
('2024 B형',15,"They further ___ the black prophetic tradition by urging listeners to awaken to new levels of political and spiritual consciousness",'활용하다, 이어받다','앞 explicitly progressive + 뒤 by urging ~ (좋은 방향)','뒤','묶음 표현','recant 철회하다, map out 계획하다, disparage 깎아내리다(반대)'),
('2024 B형',16,"The hand-crafted nostalgia that we market so desperately ___ contemporary design of its rebellious energy.",'빼앗다','divest A of B 구조 + 앞의 the price the British pay for their nostalgia','앞','묶음 표현','ascertain 확인하다, enmesh 얽어매다, refine 다듬다'),
('2024 B형',17,"few American writers have ___ their generation to the same degree as F. Scott Fitzgerald, whose novels captured the spirit of the Jazz Age",'전형적으로 보여 주다','뒤 whose novels ~ captured the spirit','뒤','뒤에서 풀이','provoked 자극했다, assuaged 달랬다, snubbed 무시했다'),
('2024 B형',18,"In other words, minorities, who aren’t very prevalent in the novel at all, are used as ___ for a white character’s development.",'소품','In other words. 앞 문장: 주인공의 고결함이 소수자를 편드는 것으로 증명됨','앞','앞 내용 다시 말하기','obstacles 장애물, collapses 붕괴, masks 가면'),
('2024 B형',19,"It is the first time the prominent body has publicly ___ on the effects of aspartame",'의견을 내다','앞 문장: 아스파탐을 발암 가능 물질로 분류했다','앞','앞 내용 다시 말하기','handed over 넘겨주다, bowed out 물러나다, come by 얻다'),
('2024 B형',20,"While most externally mandated testing is summative, Black and Wiliam focused on ___ assessment.",'형성 (과정 중의)','While. summative(끝에 하는) ↔ 앞 문장의 during the learning process','앞','대조','diagnostic 진단, placement 배치, aptitude 적성 (모두 평가 종류)'),
('2024 B형',21,"The minister’s ___ did not have any significant impact on the freshmen students who were disobedient.",'맹렬한 꾸짖음','다음 문장: 그가 말하는 동안에도 담배를 피움','뒤','뒤에서 풀이','progeny 자손, recess 휴회, denomination 교파 (minister에 끌리는 오답)'),
('2024 B형',22,"since he was of a calm, ___, even contemplative, temperament",'침착한','calm, ___, even contemplative 나열 + 앞의 mellow, non-obsessive','앞뒤','나열','frenetic 광적인(반대), eclectic 절충적인, esoteric 난해한 (넷 다 -ic)'),
('2023 A형',18,"it would seem that plants are just ___ companions that beautify gardens. Surprisingly, plants actually move a great deal.",'움직이지 않는','Surprisingly + move a great deal의 반대','뒤','대조','carnivorous 육식의, volatile 변덕스러운, amenable 순한'),
('2023 A형',19,"advertising exists not to satisfy desires but to create them faster than any man’s budget can satisfy them. For that matter, our whole economy is based on a dedicated ___.",'만족을 모름','앞 문장: 욕망을 채우지 않고 계속 만들어 냄','앞','앞 내용 다시 말하기','commitment 헌신, promotion 판촉, immolation 희생'),
('2023 A형',20,"For him, the world was defined by ___: full of chaos, moral decisions and ambiguous moral boundaries, and inevitable pain.",'갈등, 다툼','콜론(:) 뒤가 뜻풀이 + 앞 문장의 struggles','뒤','뒤에서 풀이','flux 끊임없는 변화 (chaos에 끌리는 오답), bout 한바탕, rigor 엄격함'),
('2023 A형',21,"not only higher taxes for the rich but also fewer ___ for corporations. ~ companies should not be allowed to repatriate profits tax-free.",'빠져나갈 구멍','다음 문장: 세금 없이 이익을 들여오지 못하게 해야 한다','뒤','뒤에서 풀이','amendments 개정, prerequisites 전제 조건, revenues 수입'),
('2023 A형',22,"the empyrean is already ruled by an angel just as ___ and power-crazed as that would-be usurper. ~ “He named himself the Creator, the Father, the Almighty.”",'오만한','and power-crazed와 나란히 + 뒤 인용: 스스로를 창조주라 부름','뒤','나열','vile 비열한, vulgar 저속한, decorous 점잖은(반대)'),
('2023 B형',18,"being cast out from your group meant certain death. This can easily explain why our sense of well-being includes others’ ___.",'인정, 승인','This can explain why. 앞: 무리에서 쫓겨나면 죽음','앞','원인·결과','aggravation 악화, allocation 배분, attainment 성취 (넷 다 a로 시작)'),
('2023 B형',19,"probably would have risen rapidly through the ranks had it not been for his ___ towards brawling; he was demoted twice",'성향','세미콜론 뒤: 두 번 강등, 장교 폭행. propensity towards는 묶음','뒤','뒤에서 풀이','compliance 순응(반대), solicitation 간청, appropriation 전용'),
('2023 B형',20,"differing social groups have used it to ___ new social identities in a changing Britain, or to reinforce older ones.",'자기 것으로 내세우다','or to reinforce older ones와 나란히 + 앞 marker of difference','뒤','나열','rule out 배제하다, pay up 다 갚다, cover up 숨기다'),
('2023 B형',21,"The sad part is that so little has changed. ~ Since 9/11, Islamophobia and attacks against Sikhs and Hindus have been ___.",'멈추지 않는','앞 so little has changed + 뒤 more waves of hatred','앞','앞 내용 다시 말하기','contingent 우발적인, laudatory 칭찬하는, transitory 일시적인(반대)'),
('2023 B형',22,"Even when the path is ___ open─when there is nothing to prevent a woman from being a doctor─there are many phantoms and obstacles looming in her way.",'명목상으로는','Even when ~, there are obstacles. 열려 있다 ↔ 장애물이 있다','뒤','대조','scarcely 거의 ~않다, haplessly 불운하게, vainly 헛되이')]
ANS={('2026',15):'ammunition',('2026',16):'inauspicious',('2026',17):'marginalized',('2026',18):'demise',('2026',19):'equality',('2026',20):'human action',('2026',21):'affordability crisis',('2026',22):'manipulation tactics',
('2025',15):'amalgamation',('2025',16):'nonchalantly',('2025',17):'investment in',('2025',18):'quagmires',('2025',19):'compartmentalized',('2025',20):'doughty',('2025',21):'backlash',('2025',22):'provisional',
('2024 A형',15):'qualification',('2024 A형',16):'obstinate perseverance',('2024 A형',17):'acculturation',('2024 A형',18):'nestling',('2024 A형',19):'drain',('2024 A형',20):'sedentary',('2024 A형',21):'elusive',('2024 A형',22):'equilibrium',
('2024 B형',15):'tap into',('2024 B형',16):'divest',('2024 B형',17):'epitomized',('2024 B형',18):'props',('2024 B형',19):'weighed in',('2024 B형',20):'formative',('2024 B형',21):'fulmination',('2024 B형',22):'phlegmatic',
('2023 A형',18):'stationary',('2023 A형',19):'insatiability',('2023 A형',20):'strife',('2023 A형',21):'loopholes',('2023 A형',22):'hubristic',
('2023 B형',18):'approbation',('2023 B형',19):'propensity',('2023 B형',20):'stake out',('2023 B형',21):'inexorable',('2023 B형',22):'nominally'}
assert len(L)==42 and len(ANS)==42
pos=C(x[5] for x in L);sig=C(x[6] for x in L);an=[KEY[e][n-1] for e,n,*_ in L]
c4=lambda xs:' | '.join(str(C(xs)[k]) for k in (1,2,3,4))
exs=['2026','2025','2024 A형','2024 B형','2023 A형','2023 B형']
s='''# 가천대 논리 빈칸 (기출 분석)

- 자료: 2023 A·B형, 2024 A·B형, 2025, 2026 시험지의 논리 빈칸 %d문제와 학교 정답표. 예상문제는 쓰지 않았습니다
- 2024~2026학년도는 15~22번(8문제), 2023학년도는 18~22번(5문제)이 논리 빈칸입니다. 2023학년도 15~17번은 연결어·어순 문제라 **② 문법** 탭 범위입니다
- 정답은 학교 정답표이고, 단서 위치와 신호 분류, 선지 뜻은 제 분석입니다

## 문제 모양
- 1~5문장짜리 짧은 글에 빈칸 하나, 선지는 단어나 짧은 구 4개
- 배점: 15~21번 2.4점, **22번은 3.1점**
- 소재는 최근 기사와 칼럼(AI와 창작, rage bait, 월드컵 표값, 스마트폰과 집중력)부터 역사·문학 평론까지 섞여 나옵니다
- 정답 단어가 어렵습니다(inauspicious, quagmires, doughty, phlegmatic, fulmination). 단어를 몰라도 **단서로 "좋은 뜻인지 나쁜 뜻인지, 같은 말인지 반대말인지"를 정하면 선지 두 개는 지울 수 있게** 만들어져 있습니다

## 단서가 있던 곳
| 단서 위치 | 문항 수 |
|---|---|
| 빈칸 뒤 | %d |
| 빈칸 앞 | %d |
| 앞과 뒤 모두 | %d |

| 회차 | 빈칸 뒤 | 빈칸 앞 | 앞뒤 |
|---|---|---|---|
'''%(len(L),pos['뒤'],pos['앞'],pos['앞뒤'])
for e in exs:
    g=lambda p:', '.join(str(n) for ee,n,*r in L if ee==e and r[3]==p) or '-'
    s+='| %s | %s | %s | %s |\n'%(e,g('뒤'),g('앞'),g('앞뒤'))
p22=[(e,x[5]) for x in L for e in [x[0]] if x[1]==22]
s+='''
- **빈칸 뒤에 단서가 있는 문제가 %d문제 중 %d문제**입니다. 빈칸에서 멈추지 말고 그 문장 끝과 다음 문장까지 읽은 뒤에 선지를 봅니다
- **2026학년도는 8문제 중 7문제가 빈칸 뒤**였습니다. 2025학년도는 앞 4, 뒤 4로 반반입니다
- **22번(3.1점)** 6문제: 빈칸 뒤 %d, 앞 %d, 앞뒤 %d
- 빈칸이 글의 마지막 문장에 있으면 단서는 앞에 있습니다(This + 빈칸, The process of the + 빈칸)

## 신호의 종류
| 신호 | 문항 수 | 읽는 법 | 기출에 나온 말 |
|---|---|---|---|
| 뒤에서 풀이 | %d | 다음 문장, 대시(─), 콜론(:), especially 뒤가 빈칸의 뜻 | ─, :, especially, 다음 문장 |
| 앞 내용 다시 말하기 | %d | 빈칸이 앞 문장을 한 단어로 줄인 것 | This + 명사, The process of the, In other words, This makes |
| 대조 | %d | 건너편의 반대말을 넣음 | But, Despite, unlike, Yet, rather than, While, Surprisingly, Even when |
| 나열 | %d | and, or, 쉼표로 나란히 놓인 말과 같은 방향 | A, ___, even B / to ___ or to reinforce |
| 원인·결과 | %d | 결과를 보고 원인을, 원인을 보고 결과를 넣음 | so ~ that, This can explain why |
| 묶음 표현 | %d | 구조로 결정 | divest A of B, tap into |

- **대조 신호가 있으면 가장 먼저 표시**합니다. 정답은 건너편 내용의 반대말이고, 선지에 건너편과 같은 뜻의 말이 오답으로 들어 있습니다
- this, such, the + 명사가 빈칸을 꾸미면 바로 앞 문장으로 돌아갑니다

## 문항별 기록
'''%(len(L),pos['뒤'],sum(1 for e,p in p22 if p=='뒤'),sum(1 for e,p in p22 if p=='앞'),sum(1 for e,p in p22 if p=='앞뒤'),sig['뒤에서 풀이'],sig['앞 내용 다시 말하기'],sig['대조'],sig['나열'],sig['원인·결과'],sig['묶음 표현'])
for e in exs:
    s+='### %s\n| 번호 | 빈칸 문장 | 정답 | 뜻 | 단서 | 위치 | 신호 | 오답 선지 |\n|---|---|---|---|---|---|---|---|\n'%e
    for ee,n,q,m,clue,p,sg,w in L:
        if ee==e: s+='| %d | %s | %s %s | %s | %s | %s | %s | %s |\n'%(n,q.replace('___','_____'),N[KEY[e][n-1]-1],ANS[(e,n)],m,clue,p,sg,w)
    s+='\n'
s+='''## 오답이 만들어진 방식
| 방식 | 예 |
|---|---|
| 반대말 | affordability crisis ↔ economic prosperity, backlash ↔ acclaim, provisional ↔ inalienable, quagmires ↔ attainments, elusive ↔ luculent, phlegmatic ↔ frenetic, inexorable ↔ transitory, propensity ↔ compliance |
| 지문 단어에 끌리는 말 | 2024 A형 22번 upheaval(뒤의 "깨졌다"에 끌림), 2024 B형 21번 denomination(minister에 끌림), 2023 A형 20번 flux(chaos에 끌림), 2024 A형 17번 evolution·inheritance(원숭이 이야기에 끌림) |
| 모양이 비슷한 선지 | 2024 B형 22번(-ic 넷), 2023 B형 18번(a로 시작하는 명사 넷), 2025 21번(exoneration, absolution) |
| 같은 분야의 다른 용어 | 2024 B형 20번(평가의 종류 넷) |

- **선지에 반대말 한 쌍이 있으면 둘 중 하나가 정답**인 경우가 많았습니다. 단서로 방향만 정하면 됩니다
- 지문에 나온 단어와 어울려 보이는 선지는 의심합니다. 정답은 지문 단어를 **다른 말로 바꾼 것**입니다(a delicate balance → equilibrium, keeping apart → compartmentalized, passed on → acculturation)

## 정답 단어의 종류
| 품사 | 문항 수 | 예 |
|---|---|---|
| 명사·명사구 | 22 | ammunition, demise, backlash, quagmires, equilibrium, loopholes, propensity |
| 형용사 | 11 | inauspicious, provisional, sedentary, elusive, phlegmatic, hubristic, inexorable |
| 동사·구동사 | 7 | marginalized, divest, epitomized, tap into, weighed in, stake out |
| 부사 | 2 | nonchalantly, nominally |

- 쉬운 단어의 덜 쓰는 뜻이 정답인 문제가 있습니다: qualification(제한, 단서), investment(집착), drain(소모), props(소품)
- 구동사 선지가 6회 중 3회 나왔습니다(tap into, weighed in, stake out)

## 푸는 순서
- **1.** 빈칸이 있는 문장을 끝까지 읽고, 다음 문장이 있으면 그것까지 읽음
- **2.** But, Despite, unlike, Yet, rather than, While, Even when이 있으면 표시 → 건너편의 반대말
- **3.** 빈칸 앞에 this, such, the가 있으면 앞 문장에서 같은 뜻의 말을 찾음
- **4.** 대시, 콜론, especially, so ~ that이 빈칸 뒤에 있으면 그 뒤가 뜻풀이
- **5.** 넣을 뜻을 우리말로 먼저 정한 뒤 선지를 봄. 모르는 단어가 있어도 방향이 반대인 선지부터 지움

## 정답 번호
| | ① | ② | ③ | ④ |
|---|---|---|---|---|
| 논리 빈칸 %d문제 | %s |
| 22번 6문제 | %s |

- 네 번호가 고르게 나와 번호로 고를 근거는 없습니다
'''%(len(L),c4(an),c4([KEY[e][21] for e in exs]))
open(S+'blank.md','w',encoding='utf-8').write(s)
# tips.md: 예상문제 기준 절 삭제
t=open(S+'tips.md',encoding='utf-8').read();a='## 논리 빈칸(15–22번)의 단서 위치 (예상문제 해설집 기준)'
if a in t:
    head,rest=t.split(a,1);nxt=rest.find('\n## ');tail=rest[nxt:] if nxt>=0 else ''
    t=head+'## 논리 빈칸(15–22번)\n- 기출 42문제(2023~2026)의 단서 위치와 신호 분석은 **문장 빈칸** 탭에 있습니다\n- 빈칸 뒤에 단서가 있는 문제가 %d문제, 앞이 %d문제, 앞뒤 모두가 %d문제였습니다\n- 연습문제를 풀면 문항마다 해석·근거(단서 위치)·함정과 지문 해석이 표시됩니다\n'%(pos['뒤'],pos['앞'],pos['앞뒤'])+tail
    open(S+'tips.md','w',encoding='utf-8').write(t)
print(pos,sig,c4(an),[(e,p) for e,p in p22])
