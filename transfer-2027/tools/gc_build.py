from gc_data import *
C=collections.Counter;S='/home/claude/home/transfer-2027/schools/gachon/';N='①②③④'
c4=lambda xs:' | '.join(str(C(xs)[k]) for k in (1,2,3,4))
EX=list(KEY);QX=list(QF)
it=[(e,n,part(n),KEY[e][n-1]) for e in EX for n in range(1,41)]
rt=[(e,n,cls(stems(e)[n]),KEY[e][n-1]) for e in QX for n in range(23,41)]
SRC='- 자료: 2023~2026학년도 학교 정답표 6회분(2023 A·B형, 2024 A·B형, 2025, 2026) 240문항. 독해 유형 분류는 시험지가 있는 5회분(2023 A·B형, 2024, 2025, 2026) 90문항\n- 정답은 학교 정답표이고, 유형 분류는 질문 문장을 기준으로 제가 나눈 것입니다\n'
def runs(k):
    out=[];i=0
    while i<40:
        j=i
        while j+1<40 and k[j+1]==k[i]: j+=1
        if j-i>=2: out.append('%d~%d번 %s%s'%(i+1,j+1,N[k[i]-1],' (%d연속)'%(j-i+1) if j-i>=3 else ''))
        i=j+1
    return out
s='# 가천대 정답 번호 정리\n\n'+SRC+'''
## 회차별 정답 번호
| 회차 | ① | ② | ③ | ④ | 같은 번호 3연속 이상 |
|---|---|---|---|---|---|
'''
for e in EX: s+='| %s | %s | %s |\n'%(e,c4(KEY[e]),', '.join(runs(KEY[e])) or '없음')
al=[x[3] for x in it];s+='| **합계 240문항** | %s | |\n'%c4(al)
s+='''
- 회차마다 쏠림이 다릅니다. 2023 A형은 ④가 15문제, 2025는 ④가 6문제였습니다
- **최근 2년(2025, 2026)은 ④가 6~7문제로 적었습니다.** ①②가 많았습니다

## 영역별 정답 번호
| 영역 | 배점 | 문항 수 | ① | ② | ③ | ④ |
|---|---|---|---|---|---|---|
'''
for p,l,pt in (('S','동의어 1~8번','1.2'),('G1','어법 오류 9~11번','2.1'),('G2','어법·연결어 빈칸 12~14번','2.1~2.4'),('C','논리 빈칸 15~22번','2.4~3.1'),('R','독해 23~40번','3.1~3.3')):
    xs=[a for e,n,pp,a in it if pp==p];s+='| %s | %s | %d | %s |\n'%(l,pt,len(xs),c4(xs))
s+='''
## 독해 유형별 정답 번호 (5회분 90문항)
| 유형 | 문항 수 | ① | ② | ③ | ④ |
|---|---|---|---|---|---|
'''
for t,l in LAB.items():
    xs=[a for e,n,tt,a in rt if tt==t]
    if xs: s+='| %s | %d | %s |\n'%(l,len(xs),c4(xs))
s+='\n## 회차별 전체 정답\n| 번호 | 배점 | %s |\n|---|---|%s\n'%(' | '.join(EX),'---|'*len(EX))
for i in range(40): s+='| %d | %s | %s |\n'%(i+1,PT['2026'][i],' | '.join(N[KEY[e][i]-1] for e in EX))
open(S+'numbers.md','w',encoding='utf-8').write(s)
print('all',c4(al))
for p in 'S G1 G2 C R'.split(): print(p,c4([a for e,n,pp,a in it if pp==p]))
for t in LAB: print(t,c4([a for e,n,tt,a in rt if tt==t]),sum(1 for x in rt if x[2]==t),[sum(1 for e,n,tt,a in rt if tt==t and e==ex) for ex in QX])
for e in EX: print(e,runs(KEY[e]))
import json;json.dump({'rt':rt},open('/home/claude/gc/rt.json','w'))
# ---- 쏠림 설명과 독해 블록
p=S+'numbers.md';s=open(p,encoding='utf-8').read()
g=lambda t:C(a for e,n,tt,a in rt if tt==t);R6=C(a for e,n,pp,a in it if pp=='R');S6=C(a for e,n,pp,a in it if pp=='S')
add='''## 눈에 띄는 쏠림
| 구간·유형 | 쏠림 | 표본 |
|---|---|---|
| 독해 23~40번 전체 | ①이 %d문제로 가장 적음 (②%d, ③%d, ④%d) | 108문제 |
| 불일치·추론할 수 없는 것 | ①은 0문제, ④가 %d문제 | %d문제 |
| 빈칸 2개 짝 | ④는 %d문제뿐 | %d문제 |
| 빈칸 1개 | ②와 ④가 %d문제 | %d문제 |
| 동의어 1~8번 | ②가 %d문제로 가장 적음 | 48문제 |
| 논리 빈칸 15~22번 | 네 번호가 고름 (12, 13, 11, 12) | 48문제 |

- **독해에서 ①은 다섯 번에 한 번이 안 됩니다**(108문제 중 %d). 독해에서 못 고를 때 ①은 피하는 편이 낫습니다
- "NOT true", "CANNOT be inferred" 문제는 10문제 중 ①이 한 번도 없었고 뒤쪽 번호(③④)가 8문제였습니다
- 같은 번호 4연속이 한 번 있었습니다(2023 A형 22~25번 ②). 3연속은 6회 동안 10번이라 드물지 않습니다
- 유형별 표본이 작습니다(3~29문제). 근거를 찾을 수 있으면 지문으로 확인하세요

'''%(R6[1],R6[2],R6[3],R6[4],g('NOT')[4],sum(g('NOT').values()),g('BLANKP')[4],sum(g('BLANKP').values()),g('BLANK')[2]+g('BLANK')[4],sum(g('BLANK').values()),S6[2],R6[1])
s=s.replace('## 회차별 전체 정답',add+'## 회차별 전체 정답');open(p,'w',encoding='utf-8').write(s)
blk='\n## 5회분으로 본 유형별 정리 (2023~2026)\n'+SRC+'''
### 유형별 문항 수 (독해 23~40번, 회당 18문제)
| 유형 | %s | 합계 |
|---|%s---|
'''%(' | '.join(QX),'---|'*len(QX))
for t,l in LAB.items():
    xs=[sum(1 for e,n,tt,a in rt if tt==t and e==ex) for ex in QX]
    if sum(xs): blk+='| %s | %s | %d |\n'%(l,' | '.join(map(str,xs)),sum(xs))
blk+='''
- **빈칸(1개 + 짝)이 90문제 중 47문제(52%)**입니다. 가천대 독해는 절반이 빈칸입니다
- **2026학년도에 밑줄 동의어가 6문제로 늘고 빈칸이 6문제로 줄었습니다.** 추론도 3문제로 늘었습니다
- "일치(true)"를 직접 묻는 문제는 5회 동안 없었고, NOT true와 CANNOT be inferred로만 나왔습니다. 2026학년도에는 이 유형도 없었습니다
- 쓰임이 틀린 낱말 고르기((A)~(D) 중 문맥에 안 맞는 것)는 2023~2025에 1~2문제씩 나왔고 2026에는 없었습니다
- 제목·요지는 회당 0~2문제로 적습니다

### 배점
| 구간 | 문항 | 문항당 | 합계 |
|---|---|---|---|
| 동의어 1~8번 | 8 | 1.2점 | 9.6점 |
| 어법 오류 9~11번, 어법·연결어 빈칸 12~13번 | 5 | 2.1점 | 10.5점 |
| 14~21번 | 8 | 2.4점 | 19.2점 |
| 22~31번 | 10 | 3.1점 | 31점 |
| 32~40번 | 9 | 3.3점 | 29.7점 |

- **22~40번 19문제가 60.7점**입니다. 1~8번 동의어는 다 맞아도 9.6점입니다
- 시간이 모자라면 1.2점짜리에서 버리고 3점대 문제를 지킵니다
- 유형별 정답 번호는 **정답 번호 정리** 탭에 있습니다
'''
p=S+'reading.md';r=open(p,encoding='utf-8').read();r=r.split('\n## 5회분으로 본 유형별 정리')[0].rstrip('\n')+'\n'
open(p,'w',encoding='utf-8').write(r+blk)
print(PT['2026'],sum(PT['2026']))
