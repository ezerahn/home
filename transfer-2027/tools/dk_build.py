from dk_data import *
import collections,re
C=collections.Counter;it=list(items());S='/home/claude/home/transfer-2027/schools/dankook/';N='①②③④'
c4=lambda xs:' | '.join(str(C(xs)[k]) for k in (1,2,3,4))
EX=list(KEY);nm=lambda e:e.replace('_',' ')
SRC='- 자료: 2023~2026학년도 인문계열 시험지 8회분(오전·오후, A·B형) 320문항과 학교 정답표\n- 정답은 학교 정답표이고, 유형 분류는 질문 문장을 기준으로 제가 나눈 것입니다\n- 2026학년도 A형과 B형은 같은 지문·같은 문제를 순서와 선지 배열만 바꾼 시험지입니다\n'
def runs(k):
    out=[];i=0
    while i<40:
        j=i
        while j+1<40 and k[j+1]==k[i]: j+=1
        if j-i>=2: out.append('%d~%d번 %s'%(i+1,j+1,N[k[i]-1]))
        i=j+1
    return out
s='# 단국대 정답 번호 정리\n\n'+SRC+'''
## 회차별 정답 번호
| 회차 | ① | ② | ③ | ④ | 3연속 |
|---|---|---|---|---|---|
'''
for e in EX: s+='| %s | %s | %s |\n'%(nm(e),c4(KEY[e]),', '.join(runs(KEY[e])) or '없음')
s+='| **합계 320문항** | %s | |\n'%c4([x[4] for x in it])
s+='''
- 전체로는 ①②③이 80~84회, ④가 73회로 **④가 조금 적습니다**
- 같은 번호 3연속은 8회 동안 4번, 4연속은 없었습니다

## 영역별 정답 번호
| 영역 | 문항 수 | ① | ② | ③ | ④ |
|---|---|---|---|---|---|
'''
for p,l in (('S','동의어 1~10번'),('G1','어법 빈칸 11~15번'),('G2','어법 오류 16~20번'),('R','독해 21~40번')):
    xs=[a for e,n,pp,t,a in it if pp==p];s+='| %s | %d | %s |\n'%(l,len(xs),c4(xs))
for lo,hi,l in ((21,30,'독해 21~30번 (2점)'),(31,40,'독해 31~40번 (4점)')):
    xs=[a for e,n,pp,t,a in it if lo<=n<=hi];s+='| %s | %d | %s |\n'%(l,len(xs),c4(xs))
s+='''
- **동의어는 ③이 80문제 중 27문제**로 가장 많고 ②가 15문제로 가장 적습니다
- **어법 빈칸(11~15번)은 ④가 40문제 중 5문제**뿐입니다
- **어법 오류(16~20번)는 ①이 40문제 중 3문제**뿐입니다. 첫 번째 밑줄은 거의 답이 아니었습니다
- 4점짜리 31~40번은 ①이 27문제로 가장 많고 ③이 13문제로 가장 적습니다

## 독해 유형별 정답 번호
| 유형 | 문항 수 | ① | ② | ③ | ④ |
|---|---|---|---|---|---|
'''
for t,l in LAB.items():
    xs=[a for e,n,p,tt,a in it if tt==t];s+='| %s | %d | %s |\n'%(l,len(xs),c4(xs))
g=lambda t:C(a for e,n,p,tt,a in it if tt==t)
s+='''
## 눈에 띄는 쏠림
| 유형 | 쏠림 | 표본 |
|---|---|---|
| 주제·요지·제목 | ①과 ②가 %d문제, ④는 %d문제, ③은 0문제 | %d문제 |
| 일치 (true) | ①이 %d문제 | %d문제 |
| 밑줄 뜻 | ③이 %d문제, ④는 0문제 | %d문제 |
| (A)(B) 연결어 짝 | ①이 %d문제 | %d문제 |
| 불일치 (NOT true) | 네 번호가 고름 (5, 5, 6, 7) | 23문제 |

- **주제·요지 32문제 중 ③이 정답인 적이 한 번도 없었습니다.** ①과 ②가 27문제였습니다
- 빈칸 1개(단어·구) 22문제는 7, 5, 4, 6으로 고르게 나와 쏠림이 없습니다
- 불일치는 쏠림이 없어서 번호로 고를 근거가 없습니다
- 유형별 표본은 5~33문제입니다. 근거를 찾을 수 있는 문제는 지문으로 확인하고, 정말 못 고를 때만 쓰세요

## 회차별 전체 정답
| 번호 | %s |
|---|%s
'''%(g('MAIN')[1]+g('MAIN')[2],g('MAIN')[4],sum(g('MAIN').values()),g('TRUE')[1],sum(g('TRUE').values()),g('SYN')[3],sum(g('SYN').values()),g('CONNP')[1],sum(g('CONNP').values()),' | '.join(nm(e) for e in EX),'---|'*len(EX))
for i in range(40): s+='| %d | %s |\n'%(i+1,' | '.join(N[KEY[e][i]-1] for e in EX))
open(S+'numbers.md','w',encoding='utf-8').write(s)
# ----- reading.md 추가 블록
def opts(x):
    p=re.split(r'[①②③④]',x);return [re.split(r'\s{2}|※|\s-\s\d',y.strip())[0] for y in p[1:5]]
blk='\n## 8회분으로 본 유형별 정리 (2023~2026 인문계열)\n'+SRC+'''
### 유형별 문항 수
| 유형 | %s | 합계 |
|---|%s---|
'''%(' | '.join(nm(e) for e in EX),'---|'*len(EX))
for t,l in LAB.items(): blk+='| %s | %s | %d |\n'%(l,' | '.join(str(sum(1 for e,n,p,tt,a in it if tt==t and e==ex)) for ex in EX),sum(1 for x in it if x[3]==t))
mq=C()
for e,n,p,t,a in it:
    if t=='MAIN':
        h=stems(e)[n].split('①')[0].lower()
        mq['topic' if 'topic' in h else 'main idea' if 'main idea' in h else 'title' if 'title' in h else 'purpose' if 'purpose' in h else 'summary' if 'summary' in h else '기타']+=1
blk+='''
- **일치 + 불일치가 56문제(35%%)**로 가장 많고, 주제·요지가 32문제(20%%), 빈칸 계열(단어·연결어·짝)이 41문제(26%%)입니다
- **단어 빈칸은 줄고 있습니다**: 2023 오전 6문제 → 2026 0문제. 2026학년도는 빈칸이 (A)(B) 연결어 짝 2문제뿐이었습니다
- **주제·요지는 늘었습니다**: 2023 2문제 → 2026 6문제. 8개 지문 중 6개에 주제 문제가 붙었습니다
- 추론(infer) 문제는 8회 동안 나오지 않았습니다

### 주제·요지 문제의 질문 모양 (32문제)
| 질문 | 문항 수 |
|---|---|
'''
for k,v in mq.most_common(): blk+='| %s | %d |\n'%(k,v)
blk+='''
- topic 문제의 선지는 명사구, main idea 문제의 선지는 문장입니다. main idea는 글쓴이의 결론(해야 한다, ~이다)이 들어간 선지를 고릅니다
- 정답 번호: ① %d, ② %d, ③ %d, ④ %d

### 연결어 정답 목록
| 회차 | 번호 | 정답 |
|---|---|---|
'''%tuple(g('MAIN')[k] for k in (1,2,3,4))
for e,n,p,t,a in it:
    if t in('CONNP','CONN'): blk+='| %s | %d | %s %s |\n'%(nm(e),n,N[a-1],opts(stems(e)[n])[a-1])
blk+='''
- **However(however)가 들어간 짝이 가장 많았습니다.** (A)(B) 짝 문제는 둘 중 하나가 역접인 경우가 대부분입니다
- 나머지는 예시(For example), 다시 말하기(In other words), 양보(Although), 조건(unless, otherwise)입니다
- 푸는 법: 쉬운 쪽 빈칸 하나로 선지를 둘로 줄입니다. 앞뒤 문장이 반대면 역접, 뒤가 사례면 예시, 같은 말이면 다시 말하기

### 순서 배열 정답 목록
| 회차 | 번호 | 정답 |
|---|---|---|
'''
for e,n,p,t,a in it:
    if t=='ORDER': blk+='| %s | %d | %s %s |\n'%(nm(e),n,N[a-1],opts(stems(e)[n])[a-1].replace('--','-'))
blk+='''
- 서로 다른 지문 4개 중 **3개가 (A) - (C) - (B)**였습니다. 주어진 순서 그대로 (A) - (B) - (C)는 정답이 아니었습니다
- 2026 A형 33번과 B형 39번은 같은 지문입니다

### 밑줄 뜻 문제 정답 목록
| 회차 | 번호 | 정답 |
|---|---|---|
'''
for e,n,p,t,a in it:
    if t=='SYN':
        h=stems(e)[n].split('①')[0];m=re.search(r'[“"]([^”"]+)[”"]',h)
        blk+='| %s | %d | %s%s %s |\n'%(nm(e),n,(m.group(1)+' = ' if m else ''),N[a-1],opts(stems(e)[n])[a-1])
blk+='''
- 2026학년도는 "가장 맞지 않는 것"을 물었습니다(on a par with와 뜻이 다른 것 = in contrast to). 질문의 least를 놓치지 않아야 합니다
- 쉬운 단어의 다른 뜻(game = 사냥감)과 라틴어 표현(ad infinitum = 끝없이)이 나왔습니다

### 지문 길이
- 한 회에 지문 8개, 지문당 130~380단어, 지문당 2~3문제
- 21~30번(2점) 지문 4개와 31~40번(4점) 지문 4개의 길이 차이는 크지 않습니다. 4점 구간에 (A)(B) 빈칸과 순서 배열이 몰립니다
- 유형별 정답 번호는 **정답 번호 정리** 탭에 있습니다
'''
p=S+'reading.md';r=open(p,encoding='utf-8').read();r=r.split('\n## 8회분으로 본 유형별 정리')[0].rstrip('\n')+'\n'
open(p,'w',encoding='utf-8').write(r+blk)
print(mq,g('MAIN'),g('TRUE'),g('SYN'),g('CONNP'),g('BLANK'),{t:sum(g(t).values()) for t in LAB})
