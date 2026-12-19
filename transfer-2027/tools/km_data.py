# 국민대 2020 오전·오후, 2021 오후1 문항 표 (정답은 학교 정답표)
KEY={'2020 오전':'4322143423 4131411142 3133321413 1444231422','2020 오후':'1242344432 3142241121 3323411223 1434124342','2021 오후1':'2132341414 4141113134 3332213242 1331124422'}
KEY={k:[int(c) for c in v.replace(' ','')] for k,v in KEY.items()}
R={'2020 오전':{15:'MAIN',16:'BNOT',17:'SYN',18:'TRUE',19:'BLANK',20:'NOT',21:'CONN',22:'BLANK',23:'SYN',24:'NOT',25:'MAIN',26:'NOT',27:'REF',28:'NOT',29:'SYN',30:'REF',31:'BLANK',32:'BLANK',33:'SYN',34:'ORDER',35:'ETC',36:'BLANK',37:'BLANK',38:'NOT',39:'TRUE',40:'NOT'},
'2020 오후':{14:'BLANK',15:'INSERT',16:'MAIN',17:'REF',18:'BLANK',19:'MAIN',20:'BLANK',21:'CONN',22:'SYN',23:'BLANK',24:'SYN',25:'MAIN',26:'BLANK',27:'MAIN',28:'BLANKP',29:'TRUE',30:'BLANKP',31:'MAIN',32:'ORDER',33:'MAIN',34:'ETC',35:'CONN',36:'CONN',37:'BLANK',38:'NOT',39:'BLANKP',40:'TRUE'},
'2021 오후1':{15:'BLANK',16:'BLANK',17:'NOT',18:'TRUE',19:'REF',20:'INSERT',21:'REF',22:'NOT',23:'TRUE',24:'BNOT',25:'NOT',26:'BLANK',27:'SYN',28:'TRUE',29:'CONN',30:'NOT',31:'MAIN',32:'NOT',33:'ORDER',34:'NOT',35:'BLANK',36:'TRUE',37:'BLANKP',38:'MAIN',39:'SYN',40:'NOT'}}
PART={'2020 오전':(4,10,14),'2020 오후':(4,10,13),'2021 오후1':(4,9,14)}
LAB={'MAIN':'주제·제목','TRUE':'일치 (true)','NOT':'불일치 (NOT true, NOT mentioned)','BLANK':'빈칸 1개 (단어·구·문장)','BLANKP':'빈칸 2개 짝','BNOT':'빈칸에 안 맞는 것','CONN':'연결어','SYN':'지문 속 동의어','REF':'지시 대상·의미','ORDER':'순서 배열','INSERT':'문장 삽입','ETC':'기타 (문맥에 안 맞는 것, 예시 고르기)'}
def part(ex,n):
    g,s,c=PART[ex]
    return 'G' if n<=g else 'S' if n<=s else 'C' if n<=c else 'R'
def items():
    for ex,k in KEY.items():
        for i,a in enumerate(k,1):
            p=part(ex,i);yield ex,i,p,(R[ex][i] if p=='R' else p),a
