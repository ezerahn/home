import sys,collections,csv,re,io
sys.path.insert(0,'/home/claude/gen')
from rec3 import load,root
DK='''exacerbate 악화시키다|aggravate 악화시키다|lavish 호화로운, 아끼지 않는|gruesome 섬뜩한|reticent 과묵한, 말을 삼가는|prodigal 낭비하는|contentious 논쟁을 일으키는|sterile 불모의, 살균한|resonate 울려 퍼지다, 공감을 얻다|irritate 짜증나게 하다|palliate 완화하다|gregarious 사교적인|deliberate 고의적인, 신중한|tactic 전술|obvious 명백한|facetious 익살맞은, 경박한|meticulous 꼼꼼한|scrupulous 꼼꼼한, 양심적인|blithe 쾌활한, 태평한|exonerate 무죄임을 밝히다|dilettante 취미 삼아 하는 사람|conviction 확신, 유죄 판결|abate 줄어들다|provoke 유발하다|mitigate 완화하다|reciprocal 상호 간의|remarkable 주목할 만한|rudimentary 기초적인|respite 일시적 중단, 휴식|obstruct 방해하다|avaricious 탐욕스러운|perpetuate 영속시키다|venerate 존경하다|lethargic 무기력한|eradicate 근절하다|dwindle 줄어들다|agitate 동요시키다|recurrent 되풀이되는|denial 부인, 거부|retard 늦추다|accommodate 수용하다, 맞추다|stimulate 자극하다'''
GC='''pernicious 해로운|indelible 지울 수 없는|sweltering 찌는 듯이 더운|tether 묶다, 매어 두다|burgeoning 급성장하는|fortitude 불굴의 용기|pivotal 중추적인|disdain 경멸|demeaning 품위를 떨어뜨리는|exalt 높이다, 찬양하다|tolerance 관용, 내성|skirmish 소규모 충돌|inherit 물려받다|arrogant 거만한|elusive 파악하기 어려운|approbation 승인, 찬성|marginalize 소외시키다|affordability 감당할 수 있는 가격 수준|encroach 침해하다|reprimand 질책하다|dissenter 반대자|diffuse 퍼뜨리다|divergent 서로 다른|obsolete 구식의|immaculate 티 없는|arcane 난해한|eclectic 절충적인|feasible 실현 가능한|emulate 본받다, 모방하다|allegiance 충성|paltry 보잘것없는|entrench 확고히 자리 잡게 하다|aversion 혐오|stanch 멎게 하다|drastically 급격히|embedded 깊이 박힌|contrition 뉘우침|transient 일시적인|dispersal 분산, 해산|scrutinize 면밀히 조사하다|repugnance 혐오|complacent 자기만족에 빠진|quell 진압하다|progeny 자손|clash 충돌|degrading 품위를 떨어뜨리는|urgency 긴급함|defer 미루다|uniformity 획일성|impeachment 탄핵|demise 종말, 사망|propensity 성향|litigious 소송을 좋아하는|reverence 존경|compliment 칭찬|intermittent 간헐적인|conventional 관습적인|modest 겸손한, 적당한|conceal 숨기다|impudent 뻔뻔한|coalesce 합쳐지다|impartial 공정한|adamant 단호한|superficiality 피상성|perplexed 당혹스러운|inclusive 포괄적인|empirical 경험에 근거한|deteriorate 악화되다|resentment 분개|rigorous 엄격한|evasive 회피하는|exquisite 정교한|dazzle 눈부시게 하다|denigrate 폄하하다|ominous 불길한|munificent 아낌없이 주는|acclaim 찬사|magnanimous 관대한|capricious 변덕스러운|upheaval 격변|attainment 성취|scarcity 부족|mutation 변이'''
out={}
for school,L,dirn in (('dk',DK,'dankook'),('gc',GC,'gachon')):
    occ=load(school);g=collections.defaultdict(list)
    for o in occ: g[root(o[4])].append(o)
    if school=='gc': g[root('elusive')]+= [o for o in occ if o[4].startswith('e1usive')]
    rows=[]
    for e in L.split('|'):
        w,m=e.split(' ',1);v=g.get(root(w),[])
        seq=[]
        for o in sorted(v):
            k=(o[0][2:],o[3])
            if k not in seq: seq.append(k)
        yrs=sorted({y for y,_ in seq});star=any(k[:2] in('밑줄','정답') for _,k in seq)
        rec=' → '.join('%s %s'%(y,k) for y,k in seq)
        rows.append((w,m,rec,len(yrs),star))
        if len(yrs)<2: print('!!',school,w,rec)
    out[school]=rows
    print(school,len(rows),sum(r[4] for r in rows))
    for r in rows: print('  ',r[0],'|',r[2])
import json;json.dump(out,open('/home/claude/gen/rec5.json','w'),ensure_ascii=False)
