# 경기대 '문장 빈칸 예시' 탭 생성
import re
B='/home/claude/home/transfer-2027/schools/kyonggi/'
bl=open(B+'blank.md',encoding='utf-8').read()
i=bl.index('## 신호어별 읽는 법');j=bl.index('## 2026학년도 11~20번을 이 순서로 풀면');SIG=bl[i:j].rstrip('\n')
C='①②③④'
KO={(2026,20):'가장 효과적인 백신은 사람들을 사실상 질병에 영향받지 않게 만들어서, 감염을 걱정할 필요가 전혀 없다.',
(2025,17):'환경 운동가들은 강변 호텔 건설에 너무나 격렬하게 반대해서 공사 현장에서 연좌 시위를 벌였다.',
(2024,12):'ForReal 사진 편집 소프트웨어는 30일 환불 보증을 제공하므로, 만족하지 못하면 돈을 낼 의무가 없다.',
(2026,19):'샤크스는 어젯밤 베어스를 3대 2로 이겨 전국 하키 협회 결승의 한 자리를 확정 지을 수 있었다.',
(2026,15):'신체 활동을 장려하면 인구 집단에서 비만 같은 만성 질환이 퍼진 정도를 줄일 수 있다.',
(2024,13):'집을 짓는 것은 아주 복잡한 과정이라, 예상하지 못한 비용을 여러 번 치르게 될 가능성이 크다.',
(2026,17):'당파 간 긴장을 줄이려고 총리는 여러 정치적 타협안을 내놓아 정적들을 달랬다.',
(2026,18):'승객 안전을 유지하기 위해 민간 항공사 조종사에게는 정기 훈련이 의무다.',
(2025,12):'노동 쟁의를 끝내려는 시도로 정부는 여러 가지 양보를 하겠다고 제안했다.',
(2026,14):'방사선에 노출되면 유전자가 변이할 수 있고, 그 결과 형태와 기능 모두에 눈에 보이는 변화가 생긴다.',
(2025,20):'희곡 「페리클레스」를 전부 셰익스피어가 썼다는 주장은 거짓이다. 증거가 다른 저자가 있었음을 분명히 가리키기 때문이다.',
(2024,16):'2천 년 된 도자기 그릇이 최근 바닥에 긁힌 자국 몇 개만 있는, 거의 원래 그대로의 상태로 발견되었다.',
(2025,13):'브루스는 사라의 새 러그에 와인을 쏟은 것이 몹시 미안했다. 고의로 그런 것은 아니었지만.',
(2024,19):'결혼식 사진사는 포즈를 취한 사진이 아니라 자연스러운 사진을 찍을 수 있도록, 하객들에게 자신이 있는 것을 신경 쓰지 말라고 부탁했다.',
(2024,20):'검사는 피고의 DNA가 그 사건에서 가장 중요한 증거라고 주장한 반면, 변호인은 그것을 주변적인 것이라고 부르며 중요성을 깎아내렸다.'}
def ex(y,n,sent,opts,ans,sig,across,first,lure):
    o=' '.join('%s %s(%s)'%(C[k],w,m) for k,(w,m) in enumerate(opts))
    return '\n'.join(['### %d학년도 %d번'%(y,n),
     '- **문장** '+sent,
     '- **선지** '+o,
     '- **신호** '+sig,
     '- **건너편 내용** '+across,
     '- **먼저 정한 뜻** '+first,
     '- **정답** %s %s'%(C[ans-1],opts[ans-1][0]),
     '- **끌리는 오답** '+lure,
     '- **문장 해석** '+KO[(y,n)]])
G=[
('원인·결과 (so, so ~ that, because, due to)','결과를 보고 원인 자리를 채우거나, 원인을 보고 결과 자리를 채웁니다. 40문항 중 13문항',[
 (2026,20,'The most effective vaccines render people virtually ______ to diseases, so they never need to worry about infection.',
  [('innocuous','무해한'),('omnipotent','전능한'),('impervious','영향받지 않는'),('anodyne','무난한')],3,
  'so (앞이 원인, 뒤가 결과)','감염을 걱정할 필요가 전혀 없다','병에 걸리지 않는, 영향받지 않는',
  '① innocuous. 백신·질병 글에 어울려 보이지만 "사람을 무해하게 만든다"는 말이 안 되고, 빈칸 뒤 to와도 붙지 않습니다'),
 (2025,17,'The environmentalists were so ______ opposed to the construction of a hotel on the riverside that they staged sit-in protests at the building site.',
  [('apathetically','무관심하게'),('blithely','태평하게'),('presciently','앞을 내다보고'),('vehemently','격렬하게')],4,
  'so ~ that (너무 ~해서 …했다)','공사 현장에서 연좌 시위까지 벌였다','아주 강하게',
  '③ presciently. 뜻을 모르면 어려워 보이는 단어를 고르기 쉽습니다. ①②는 약한 태도라 시위와 반대이므로 먼저 지웁니다'),
 (2024,12,'ForReal photo-editing software offers a 30-day money back guarantee, so there is no ______ to pay if you are unsatisfied!',
  [('extension','연장'),('allegation','혐의 제기'),('obligation','의무'),('intrusion','침해')],3,
  'so (앞이 원인, 뒤가 결과)','30일 환불 보증을 해 준다','꼭 내야 하는 것, 의무',
  '② allegation. 정답 obligation과 철자가 닮았습니다(-gation). 네 선지가 모두 -sion·-tion으로 끝납니다')]),
('짝 표현 (신호어 없음)','접속사가 없으면 빈칸 바로 뒤 명사가 유일한 단서입니다. 40문항 중 9문항',[
 (2026,19,'The Sharks were able to ______ a spot in the National Hockey Association finals last night with a 3-2 win over the Bears.',
  [('clinch','확정 짓다'),('fortify','강화하다'),('evince','드러내다'),('append','덧붙이다')],1,
  '신호어 없음. 빈칸 뒤 a spot in the finals','3대 2로 이겼다','(결승 자리를) 따내다',
  '② fortify. "자리를 굳히다"로 읽혀 그럴듯하지만 결승 진출권은 강화하는 것이 아니라 따내는 것입니다'),
 (2026,15,'Promoting physical activity can reduce the ______ of chronic diseases such as obesity in the population.',
  [('compliance','준수'),('prevalence','널리 퍼짐, 유병률'),('stability','안정'),('incitement','선동')],2,
  '신호어 없음. reduce the ~ of diseases','운동을 장려하면 줄어든다','병이 퍼진 정도',
  '① compliance. 의료·규정 글에서 자주 보는 단어라 끌리지만 "질병의 준수"는 말이 안 됩니다'),
 (2024,13,'Building a house is a very complicated process, and you are likely to ______ several unexpected expenses.',
  [('incur','(비용을) 치르다'),('enhance','높이다'),('enact','제정하다'),('induce','유발하다')],1,
  '신호어 없음. 빈칸 뒤 expenses','집 짓기는 복잡하다','예상 못 한 비용이 들다',
  '④ induce. incur와 모양이 닮았고(in-) "비용을 유발하다"로 읽히지만, induce는 사람의 행동이나 상태를 일으킬 때 씁니다. 비용에는 incur')]),
('목적 (To ~, In an attempt to ~)','콤마 앞이 목적, 빈칸은 그 목적을 이루는 수단입니다. 40문항 중 7문항, 최근 2년은 3문제씩',[
 (2026,17,'To lessen partisan tensions, the prime minister ______ his political opponents by offering several political compromises.',
  [('obscured','가렸다'),('traversed','가로질렀다'),('appeased','달랬다'),('mediated','중재했다')],3,
  'To ~ (목적) + by -ing (방법)','긴장을 줄이려고, 타협안을 내놓아서','(상대를) 달랬다',
  '④ mediated. 정치·갈등 글에 어울리지만 중재는 제3자가 양쪽 사이에서 하는 일입니다. 총리가 "자기 정적"을 상대로 한 일은 달래기'),
 (2026,18,'To maintain passenger safety, regular training is ______ for commercial airline pilots.',
  [('equivocal','모호한'),('mandatory','의무적인'),('impulsive','충동적인'),('deterministic','결정론적인')],2,
  'To ~ (목적)','승객 안전을 유지하려고','꼭 해야 하는',
  '④ deterministic. determine(결정하다)이 보여 "정해진"으로 읽기 쉽지만 철학 용어입니다'),
 (2025,12,'In an attempt to end the labor dispute, the government offered to make several ______.',
  [('repercussions','여파'),('concessions','양보'),('expeditions','원정'),('premonitions','예감')],2,
  'In an attempt to ~ (목적)','노동 쟁의를 끝내려고','양보, 물러섬',
  '① repercussions. 분쟁 글에 어울리고 정답과 모양도 닮았습니다(-ssions). 하지만 여파는 "만드는(make)" 것이 아닙니다')]),
('뒤에서 풀이 (콤마 + with·as·-ing, that절)','콤마나 that 뒤가 빈칸의 뜻을 풀어 줍니다. 40문항 중 7문항',[
 (2026,14,'Exposure to radiation can cause genes to ______, leading to observable changes in both form and function.',
  [('mutate','변이하다'),('detract','깎아내리다'),('pander','영합하다'),('abstain','삼가다')],1,
  '콤마 + leading to (그래서 ~로 이어진다)','형태와 기능에 눈에 보이는 변화가 생긴다','변하다',
  '② detract. 방사선의 나쁜 영향을 떠올려 고르기 쉽지만 뒤 내용은 "손상"이 아니라 "변화"입니다'),
 (2025,20,'Claims that the play Pericles, Prince of Tyre was written entirely by Shakespeare are ______, as evidence points clearly to there being another author.',
  [('imperious','오만한'),('clandestine','은밀한'),('hypothetical','가설의'),('spurious','거짓인')],4,
  '콤마 + as (~이기 때문에)','증거가 분명히 다른 저자를 가리킨다','틀린, 거짓인',
  '③ hypothetical. 학술적인 글에 어울려 보이지만 증거가 "분명히" 반대이므로 가설이 아니라 거짓입니다. ① imperious는 -rious 모양만 같습니다'),
 (2024,16,'A 2,000-year-old ceramic bowl was recently discovered in nearly ______ condition, with only a few scratches on its underside.',
  [('pristine','원래 그대로인'),('sparse','드문드문한'),('archaic','아주 오래된'),('tranquil','고요한')],1,
  '콤마 + with (~이 있는 채로)','바닥에 긁힌 자국 몇 개뿐이다','거의 새것 같은',
  '③ archaic. 2천 년 된 그릇이라 끌리지만 condition(상태)을 설명하는 자리이고 뒤 내용은 "흠이 거의 없다"입니다')]),
('대조·양보 (though, rather than, while)','신호어가 붙은 쪽의 반대말이 들어갑니다. 40문항 중 4문항, 2026학년도에는 없었음',[
 (2025,13,"Bruce felt awful about spilling wine on Sara's new rug, though he had done so ______.",
  [('inadvertently','고의가 아니게'),('illustriously','눈부시게'),('inattentively','부주의하게'),('indiscreetly','경솔하게')],1,
  'though (~이긴 하지만)','몹시 미안해했다','일부러 그런 것은 아니게',
  '③ inattentively, ④ indiscreetly. 와인을 쏟은 이유처럼 읽히지만 though는 "미안해할 일이 아닐 수도 있는 사정"을 요구합니다. 네 선지가 모두 in-·il-로 시작하는 부사입니다'),
 (2024,19,'The wedding photographer asked guests to ignore her presence so that she could capture ______ rather than posed photos.',
  [('dormant','잠든'),('cordial','다정한'),('nimble','민첩한'),('candid','꾸밈없는')],4,
  'rather than (B가 아니라 A)','포즈를 취한 사진이 아니라','꾸미지 않은, 자연스러운',
  '② cordial. 결혼식 분위기와 어울리지만 posed의 반대말이 아닙니다'),
 (2024,20,"While the prosecutor argued that the defendant's DNA was the most important evidence in the case, the defense lawyer minimized its importance, calling it ______.",
  [('recondite','난해한'),('obdurate','완고한'),('peripheral','주변적인'),('obtrusive','눈에 거슬리는')],3,
  'While (A인 반면 B)','검사는 가장 중요한 증거라고 했다','중요하지 않은',
  '② obdurate, ④ obtrusive. 변호인의 태도를 말하는 것처럼 보이지만 it은 DNA 증거입니다. ob-로 시작하는 선지가 둘입니다')]),
]
out='''# 경기대 문장 빈칸 예시

- 문장 빈칸(11~20번)의 신호 5가지를 기출 문장 3개씩으로 보여 줍니다. 문장과 선지는 2024~2026학년도 기출 그대로이고 정답은 학교 정답표입니다
- 신호 분류, 선지 뜻, "끌리는 오답", 문장 해석(빈칸에 정답을 넣은 뜻)은 제가 붙인 것입니다
- 보는 법: 문장에서 신호를 찾고 → 건너편 내용을 읽고 → 뜻을 먼저 정한 뒤 → 선지를 봅니다

'''+SIG+'\n\n'
for title,desc,items in G:
    out+='## '+title+'\n- '+desc+'\n\n'+'\n\n'.join(ex(*x) for x in items)+'\n\n'
out+='''## 오답이 만들어지는 방식 (예시)

### 1. 모양이 비슷한 단어를 넣는다
| 언제 어디서 | 선지 | 닮은 점 | 정답 |
|---|---|---|---|
| 2025학년도 13번 | inadvertently, illustriously, inattentively, indiscreetly | 네 개 모두 in-·il-로 시작하는 -ly 부사 | inadvertently |
| 2025학년도 12번 | repercussions, concessions, expeditions, premonitions | 네 개 모두 -sions·-tions 복수 명사 | concessions |
| 2025학년도 18번 | secretion, emanation, conflagration, exoneration | 네 개 모두 -tion 명사 | conflagration |
| 2024학년도 12번 | extension, allegation, obligation, intrusion | 모두 -sion·-tion, 특히 allegation과 obligation | obligation |
| 2024학년도 13번 | incur, enhance, enact, induce | in-으로 시작하는 둘, en-으로 시작하는 둘 | incur |
| 2024학년도 20번 | recondite, obdurate, peripheral, obtrusive | ob-로 시작하는 둘 | peripheral |
| 2026학년도 11번 | unqualified, dismissed, exhausted, unoccupied | 모두 -ed, un-으로 시작하는 둘 | unoccupied |
| 2026학년도 20번 | innocuous, omnipotent, impervious, anodyne | in-·im-으로 시작해 -ous로 끝나는 둘 | impervious |
| 2023학년도 8번 | reinforce, replenish, revamp, reconcile | 네 개 모두 re- | reconcile |

- 지금 형식 3년 동안 11~20번 30문항 중 8문항에서 보였습니다. 2025학년도가 3문항으로 가장 많았습니다
- 대처: 접두사·어미가 같으면 **가운데 어근**을 봅니다. in**advert**ently(주의를 돌리다 → 무심코), in**attent**ively(주의 → 부주의하게), un**occupi**ed(차지하다 → 비어 있는), un**qualifi**ed(자격 → 자격 없는)

### 2. 글의 소재와 어울리는 단어를 넣는다
| 언제 어디서 | 소재 | 끌리는 오답 | 왜 오답인가 | 정답 |
|---|---|---|---|---|
| 2024학년도 16번 | 2천 년 된 도자기 | archaic (아주 오래된) | 빈칸은 "상태"를 말하고 뒤는 흠이 거의 없다는 내용 | pristine |
| 2024학년도 18번 | 판사, 재판 절차 | amnesty (사면) | 절차를 어겨 비난받는 내용이라 좋은 뜻이 올 수 없음 | travesty |
| 2026학년도 17번 | 총리, 정적, 타협 | mediated (중재했다) | 중재는 제3자가 하는 일 | appeased |
| 2025학년도 20번 | 셰익스피어 저자 논쟁 | hypothetical (가설의) | 증거가 분명히 반대라 가설이 아니라 거짓 | spurious |
| 2026학년도 20번 | 백신, 질병 | innocuous (무해한) | 사람을 무해하게 만든다는 말이 안 됨 | impervious |

- 대처: 소재가 아니라 **신호어가 요구하는 뜻**으로 고릅니다

### 3. 뜻은 그럴듯한데 짝이 안 맞는 단어를 넣는다
| 언제 어디서 | 빈칸 옆 | 끌리는 오답 | 정답 |
|---|---|---|---|
| 2024학년도 13번 | ~ several unexpected expenses | induce (유발하다) | incur expenses |
| 2026학년도 19번 | ~ a spot in the finals | fortify (강화하다) | clinch a spot |
| 2026학년도 20번 | ~ to diseases | innocuous (to와 안 붙음) | impervious to |
| 2025학년도 16번 | ~ a tense situation | obscure (가리다) | defuse a situation |

- 대처: 2개가 남으면 빈칸 옆 명사·전치사와 **같이 써 본 적 있는 쪽**을 고릅니다

### 4. 문장과 무관한 어려운 단어로 나머지를 채운다
| 언제 어디서 | 무관한 선지 |
|---|---|
| 2026학년도 19번 | evince (드러내다), append (덧붙이다) |
| 2026학년도 14번 | pander (영합하다), abstain (삼가다) |
| 2025학년도 17번 | presciently (앞을 내다보고) |
| 2024학년도 20번 | recondite (난해한) |

- 대처: 몰라도 됩니다. 아는 단어가 먼저 정한 뜻과 맞으면 그것을 고릅니다. 모르는 단어가 더 어려워 보인다고 고르지 않습니다
'''
open(B+'blankex.md','w',encoding='utf-8').write(out);print(len(out))
