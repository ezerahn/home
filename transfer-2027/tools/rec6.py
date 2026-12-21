import json,csv,re,io
R=json.load(open('/home/claude/gen/rec5.json'))
OV={'dk':{'resonate':('24 오답 → 26 밑줄',True),'dilettante':('20 밑줄 → 22 오답',True),'rudimentary':('23 선지(동의어 밖 문제) → 24 밑줄',True),'respite':('18 밑줄 → 23 선지(동의어 밖 문제)',True),'obstruct':('21 정답 → 25 선지(동의어 밖 문제)',True)},
'gc':{'diffuse':('18 오답(논리) → 21 정답(논리)',True),'elusive':('16 밑줄 → 17 오답(논리) → 24 정답(논리)',True),'demise':('23 시험지에 등장(동의어·논리 밖) → 26 정답(논리)',True),'propensity':('19 시험지에 등장(동의어·논리 밖) → 23 정답(논리)',True),'litigious':('16 정답(논리) → 21 시험지에 등장(동의어·논리 밖)',True)}}
INTRO={'dk':'''## 두 해 이상 나온 단어 전체 (2026.12.21 다시 확인)
- 확인 범위: 인문계열 동의어 1~10번, 2017~2026학년도 16회분의 밑줄 단어와 선지 전부
- 숫자는 학년도입니다. "23 밑줄 → 24 밑줄"은 2023학년도와 2024학년도에 모두 밑줄 단어였다는 뜻입니다
- **한 번 밑줄이나 정답이었던 단어도 다시 나옵니다.** 아래 %d개 중 %d개가 밑줄이나 정답 기록이 있는 단어입니다
- 예전 16회분 단어를 전부 알고 들어갔다고 가정하면, 10문제 가운데 밑줄 단어 0~1개, 정답 단어 0~1개, 오답 선지 3~6개를 이미 본 단어로 만납니다 (2024·2025·2026학년도로 확인)
- 그래서 이 표는 점수를 크게 올리는 표가 아니라, 시험 전에 한 번 읽어 두면 1문제쯤 도움이 될 수 있는 표입니다
''','gc':'''## 두 해 이상 나온 단어 전체 (2026.12.21 다시 확인)
- 확인 범위: 동의어 문제와 논리 빈칸 문제의 밑줄 단어와 선지 전부, 2012~2026학년도 25회분 (2022학년도는 자료가 없어 빠졌습니다)
- 숫자는 학년도입니다. "19 정답 → 26 밑줄"은 2019학년도에 정답 선지였고 2026학년도에 밑줄 단어였다는 뜻입니다. (논리)는 논리 빈칸 문제의 선지입니다
- **한 번 밑줄이나 정답이었던 단어도 다시 나옵니다.** 아래 %d개 중 %d개가 밑줄이나 정답 기록이 있는 단어입니다
- 예전 시험 단어를 전부 알고 들어갔다고 가정하면, 한 회 시험의 동의어 8문제와 논리 8문제에서 밑줄 단어 약 1개, 정답 단어 0~2개를 이미 본 단어로 만납니다 (2024·2025·2026학년도로 확인)
- 그래서 이 표는 점수를 크게 올리는 표가 아니라, 시험 전에 한 번 읽어 두면 1~2문제쯤 도움이 될 수 있는 표입니다
'''}
for school,dirn in (('dk','dankook'),('gc','gachon')):
    rows=[]
    for w,m,rec,ny,star in R[school]:
        if w in OV[school]: rec,star=OV[school][w]
        assert '→' in rec,w
        rows.append((w,m,rec,star))
    rows.sort(key=lambda r:(not r[3],))
    base='/home/claude/home/transfer-2027/schools/%s/'%dirn
    buf=io.StringIO();wr=csv.writer(buf,lineterminator='\n');wr.writerow(['단어','뜻','예상근거','우선순위'])
    for w,m,rec,star in rows: wr.writerow([w,m,('밑줄·정답 기록 있음: ' if star else '오답 선지로만 반복: ')+rec,'상' if star else '중'])
    open(base+'predicted.csv','w',encoding='utf-8-sig').write(buf.getvalue())
    md=INTRO[school]%(len(rows),sum(r[3] for r in rows))+'\n### 밑줄이나 정답이었던 적이 있는 단어\n| 단어 | 뜻 | 나온 기록 |\n|---|---|---|\n'+''.join('| %s | %s | %s |\n'%(w,m,rec) for w,m,rec,s in rows if s)+'\n### 오답 선지로만 되풀이된 단어\n| 단어 | 뜻 | 나온 기록 |\n|---|---|---|\n'+''.join('| %s | %s | %s |\n'%(w,m,rec) for w,m,rec,s in rows if not s)+'\n'
    t=open(base+'vocab.md',encoding='utf-8').read()
    t=re.sub(r'## 두 해 이상 나온 단어 전체.*?(?=\n## 같은 뜻)','',t,flags=re.S)
    i=t.index('## 같은 뜻');t=t[:i]+md+t[i:]
    t=t.replace('예상 단어는 지난 패턴에 근거한 추정입니다.','단어 표는 기출에 실제로 나온 기록입니다.')
    open(base+'vocab.md','w',encoding='utf-8').write(t)
    print(school,len(rows),sum(r[3] for r in rows))
