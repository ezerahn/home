from km_data import *
import collections
C=collections.Counter;it=list(items());D='/home/claude/home/transfer-2027/schools/kookmin/';N='①②③④'
c4=lambda xs:' | '.join(str(C(xs)[k]) for k in (1,2,3,4))
SRC='- 자료: 2020학년도 오전·오후, 2021학년도 오후1 시험지와 학교 정답표 (3회분 120문항). 2022학년도부터는 시험지가 공개되지 않아 지금도 같은 형식인지는 확인하지 못했습니다\n- 정답은 학교 정답표이고, 유형 분류·근거 위치·풀이 방법은 제 분석입니다\n'
EX=list(KEY)
# ---------- blank.md (문장완성)
B=[('2020 오전',11,'Relativism taken to its limit becomes ___: not the view that each culture has its own truth, but that each individual has his or her own truth.','상대주의를 끝까지 밀면 ___가 된다. 문화마다 진리가 있다는 견해가 아니라 개인마다 진리가 있다는 견해다.','subjectivism 주관주의','pluralism 다원주의, absolutism 절대주의, determinism 결정론','콜론(:) 뒤가 뜻풀이. each individual = 주관','뒤에서 풀이'),
('2020 오전',12,'The term placebo refers to a dummy pill passed off as a genuine pharmaceutical or, more broadly, any ___ treatment presented as a real one.','플라세보는 진짜 약인 척 건네는 가짜 약, 넓게는 진짜처럼 내놓는 모든 ___ 치료를 가리킨다.','sham 가짜의','shameful 부끄러운, shallow 얕은, shadowy 그늘진','or 앞뒤가 같은 구조. dummy pill = ___ treatment','앞 내용 다시 말하기'),
('2020 오전',13,'It shows how self-confidence beats negativity from others and proves that ~ no one can ___ you or your abilities if you have faith in yourself.','자신감이 남의 부정적 시선을 이긴다는 것, 자신을 믿으면 아무도 당신과 당신의 능력을 ___ 수 없다는 것을 보여 준다.','dismiss 무시하다','diffuse 퍼뜨리다, invoke 불러내다, enhance 높이다','앞 negativity from others + no one can → 나쁜 뜻의 동사','글의 방향'),
('2020 오전',14,'teenagers are starting to drink later than they used to. ~ this later ___ of drinking means today’s teenagers will be light drinkers','십 대가 예전보다 늦게 술을 시작한다. 이 늦은 음주 ___는 그들이 술을 적게 마시는 세대가 된다는 뜻이다.','onset 시작','side-effect 부작용, disclosure 공개, by-product 부산물','this + 명사는 앞 문장을 다시 가리킴. starting = onset','앞 내용 다시 말하기'),
('2020 오후',11,'Values are beliefs held in common by members of a group. They often come from ___. For example, ~ the settlement of the American West shaped many American values.','가치란 집단 구성원이 함께 가진 믿음이다. 흔히 ___에서 나온다. 예를 들어 서부 개척이 미국의 가치를 만들었다.','shared experiences 함께한 경험','isolated concepts 동떨어진 개념, contrived images 꾸며 낸 이미지, educated hypotheses 근거 있는 가설','앞 held in common = shared. 뒤 For example의 서부 개척 = experience','앞 내용 다시 말하기'),
('2020 오후',12,'When Noel Quinn took over as interim chief executive from John Flint, ___ by the board in August','노엘 퀸이 8월에 이사회에 의해 ___ 존 플린트에게서 임시 최고경영자 자리를 넘겨받았을 때','ousted 쫓겨난','walked, mesmerized 매혹된, caricatured 풍자된','took over from(넘겨받다) + interim(임시) → 전임자는 물러남','글의 방향'),
('2020 오후',13,'If everyone who wanted to migrate were allowed to do so, the world would be twice as rich. Yet ~ most ___ migrants are forced to stay where they are.','이주를 원하는 사람이 모두 이주할 수 있다면 세계는 두 배 부유해질 것이다. 그러나 대부분의 ___ 이주자는 제자리에 머물 수밖에 없다.','would-be ~이 되려는','attested 입증된, mustered 소집된, so-called 이른바','앞 everyone who wanted to migrate를 한 단어로 = would-be','앞 내용 다시 말하기'),
('2021 오후1',10,'Most of us aren’t much good at taking advice from anyone. We tend to put more ___ in our own opinions than the opinions of others','우리는 대부분 남의 조언을 잘 받아들이지 못한다. 남의 의견보다 자기 의견을 더 ___ 경향이 있다.','stock (put stock in 믿다)','draft, height, measure','put stock in은 묶음 표현. 앞 문장으로 뜻 확인','묶음 표현'),
('2021 오후1',11,'Wall fell, markets opened, and people rejoiced in the streets, ___ a life filled with opportunities and freedom','장벽이 무너지고 시장이 열렸고, 사람들은 기회와 자유가 가득한 삶을 ___ 거리에서 기뻐했다.','anticipating 기대하며','lavishing 낭비하며, conserving 아끼며, squandering 탕진하며','rejoiced(기뻐했다) + 뒤 opportunities and freedom → 좋은 뜻','글의 방향'),
('2021 오후1',12,'to sit around and discuss why a deadline was missed ~ and who’s responsible, rather than actually try to ___ the problem','왜 마감을 놓쳤고 누구 책임인지 둘러앉아 이야기만 하고, 실제로 문제를 ___ 하지는 않는','sort out 해결하다','put away 치우다, turn down 거절하다, get around 피해 가다','rather than(~가 아니라). 말만 하기 ↔ 실제로 해결하기','대조'),
('2021 오후1',13,'men predominantly sought relief in distractions ~ while women favored ___, turning their troubles over endlessly in their minds','남성은 주로 다른 일로 기분을 돌렸고, 여성은 ___를 택해 고민을 머릿속에서 끝없이 되씹었다.','rumination 되새김','adulation 아첨, provocation 도발, illumination 조명','쉼표 뒤 turning ~ over endlessly in their minds가 뜻풀이','뒤에서 풀이'),
('2021 오후1',14,'If you follow these four ___ — eat less, move more, eat lots of fruits and vegetables, and go easy on junk food —','이 네 가지 ___(적게 먹기, 더 움직이기, 과일과 채소 많이 먹기, 정크푸드 줄이기)를 따르면','precepts 수칙','pretensions 허세, presumptions 추정, preconceptions 선입견','대시(—) 사이의 명령문 넷이 예시 → 지켜야 할 규칙','뒤에서 풀이')]
ba=[KEY[e][n-1] for e,n,*_ in B];sig=C(x[-1] for x in B)
s='# 국민대 문장완성 (논리)\n\n'+SRC+'''
## 문제 모양
- 동의어 다음 구간에 3~5문제, 각 2.5점. **1~3문장짜리 짧은 글에 빈칸 하나**입니다
- 경기대 11~20번(한 문장 빈칸)보다 글이 길고, 그만큼 단서가 분명합니다. 단어 뜻을 몰라도 단서로 방향을 정할 수 있습니다
- 독해 지문 속 빈칸 문제는 **③ 독해** 탭에 따로 정리했습니다

## 단서가 있던 곳 (12문제)
| 단서 | 문항 수 | 읽는 법 |
|---|---|---|
| 앞 내용 다시 말하기 | %d | 빈칸은 앞에서 한 말을 한 단어로 줄인 것. this + 빈칸, or, For example 앞뒤를 봄 |
| 뒤에서 풀이 | %d | 콜론(:), 쉼표, 대시(—) 뒤가 빈칸의 뜻풀이 |
| 글의 방향 | %d | 좋은 뜻이 필요한지 나쁜 뜻이 필요한지만 정하면 선지가 갈림 |
| 대조 | %d | rather than, but, yet, while 건너편의 반대말 |
| 묶음 표현 | %d | put stock in처럼 통째로 외워야 하는 표현 |

- 12문제 중 %d문제는 **빈칸과 같은 뜻의 말이 글 안에 이미 있었습니다**(앞 내용 다시 말하기 + 뒤에서 풀이). 그 말을 찾아 밑줄 치는 것이 풀이의 전부입니다

## 12문제 전체
'''%(sig['앞 내용 다시 말하기'],sig['뒤에서 풀이'],sig['글의 방향'],sig['대조'],sig['묶음 표현'],sig['앞 내용 다시 말하기']+sig['뒤에서 풀이'])
for e,n,en,ko,a,w,clue,kind in B:
    s+='### %s %d번\n| 영어 | 해석 |\n|---|---|\n| %s | %s |\n- **정답** %s %s\n- **오답 선지** %s\n- **단서** (%s) %s\n\n'%(e,n,en,ko,N[KEY[e][n-1]-1],a,w,kind,clue)
s+='''## 읽는 순서
- **1.** 빈칸이 있는 문장에서 빈칸의 품사와 역할(주어, 동사, 꾸미는 말)을 확인
- **2.** 빈칸 바로 뒤에 콜론, 쉼표, 대시가 있으면 그 뒤를 먼저 읽음
- **3.** this, these, such가 빈칸 앞에 있으면 앞 문장으로 돌아가 같은 뜻의 말을 찾음
- **4.** rather than, but, yet, while이 있으면 건너편의 반대말을 넣음
- **5.** 단서가 안 보이면 글 전체가 좋은 이야기인지 나쁜 이야기인지로 선지를 반으로 줄임

## 선지의 특징
- **12문제 중 4문제는 선지 넷의 모양이 같았습니다**: -ism 넷(2020 오전 11), sha- 넷(2020 오전 12), -ation 넷(2021 13), pre- 넷(2021 14). 모양으로는 못 고르게 만든 문제라 뜻을 알아야 합니다
- 정답의 품사: 명사 6, 동사·분사 4, 형용사 2
- 구동사 선지가 나옵니다(sort out, put away, turn down, get around). 기본 구동사 뜻을 정리해 두어야 합니다

## 정답 번호
| | ① | ② | ③ | ④ |
|---|---|---|---|---|
| 12문제 | %s |

- ②는 3회 동안 한 번도 정답이 아니었고, ①과 ④가 10문제였습니다. 12문제뿐이라 우연일 수 있습니다
'''%c4(ba)
open(D+'blank.md','w',encoding='utf-8').write(s)
# ---------- numbers.md
def runs(k):
    out=[];i=0
    while i<40:
        j=i
        while j+1<40 and k[j+1]==k[i]: j+=1
        if j-i>=2: out.append('%d~%d번 %s'%(i+1,j+1,N[k[i]-1]))
        i=j+1
    return out
s='# 국민대 정답 번호 정리\n\n'+SRC+'''- 3회분 120문항이라 표본이 작습니다. 번호 분포는 "정말 모를 때 고르는 기준" 정도로만 쓰세요

## 회차별 정답 번호
| 회차 | ① | ② | ③ | ④ | 가장 많은 번호 |
|---|---|---|---|---|---|
'''
for e in EX:
    c=C(KEY[e]);m=max(c.values());s+='| %s | %s | %s |\n'%(e,c4(KEY[e]),', '.join(N[k-1] for k in (1,2,3,4) if c[k]==m))
allk=[a for *_,a in it];s+='| **합계 120문항** | %s | |\n'%c4(allk)
s+='''
- 전체로는 네 번호가 거의 고르게 나왔습니다(28~32회). 번호 하나로 밀어서 찍는 것은 이득이 없습니다

## 같은 번호가 연달아 나온 경우
| 회차 | 3연속 | 2연속 이상 붙은 곳 |
|---|---|---|
'''
for e in EX: s+='| %s | %s | %d곳 |\n'%(e,', '.join(runs(KEY[e])) or '없음',sum(1 for a,b in zip(KEY[e],KEY[e][1:]) if a==b))
s+='''
- 3연속은 3회 동안 6번 있었고, 4연속은 없었습니다
- 같은 번호를 세 번 연달아 골랐다면 틀렸다고 볼 이유는 없지만, 네 번째도 같은 번호라면 다시 확인하세요

## 영역별 정답 번호
| 영역 | 문항 수 | ① | ② | ③ | ④ |
|---|---|---|---|---|---|
'''
for p,l in (('G','문법 (틀린 밑줄)'),('S','동의어'),('C','문장완성'),('R','독해')):
    xs=[a for e,n,pp,t,a in it if pp==p];s+='| %s | %d | %s |\n'%(l,len(xs),c4(xs))
s+='''
## 독해 유형별 정답 번호
| 유형 | 문항 수 | ① | ② | ③ | ④ |
|---|---|---|---|---|---|
'''
for t,l in LAB.items():
    xs=[a for e,n,p,tt,a in it if tt==t];s+='| %s | %d | %s |\n'%(l,len(xs),c4(xs))
s+='''
## 눈에 띄는 쏠림
| 유형 | 쏠림 | 표본 |
|---|---|---|
| 독해 빈칸 1개 | ①이 10문제 | 16문제 |
| 독해 일치 (true) | ②가 5문제 | 8문제 |
| 독해 불일치 (NOT) | ②와 ③이 11문제, ①은 1문제 | 14문제 |
| 독해 주제·제목 | ①과 ④가 7문제 | 10문제 |
| 문법 | ②가 6문제 | 12문제 |
| 문장완성 | ②가 0문제, ①과 ④가 10문제 | 12문제 |
| 동의어 (5~10번 구간) | ③과 ④가 12문제 | 17문제 |
| 순서 배열 | 3문제 모두 마지막 조각([III], [C])으로 시작하는 선지 | 3문제 |

- 일치 문제의 ②, 불일치 문제의 ②③ 쏠림은 "정답을 가운데에 두는" 출제 습관으로 볼 수 있지만, 근거를 찾을 수 있는 문제에서는 반드시 지문으로 확인하세요
- 빈칸 1개형의 ① 쏠림(16문제 중 10)은 가장 뚜렷합니다. 두 개가 남아 못 고를 때만 쓰세요

## 회차별 전체 정답
| 번호 | 2020 오전 | 2020 오후 | 2021 오후1 |
|---|---|---|---|
'''
for i in range(40): s+='| %d | %s |\n'%(i+1,' | '.join(N[KEY[e][i]-1] for e in EX))
open(D+'numbers.md','w',encoding='utf-8').write(s)
print(sig,c4(ba))
