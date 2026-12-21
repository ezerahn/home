import sys,collections
sys.path.insert(0,'/home/claude/gen')
from rec3 import load,root
for school in ('dk','gc'):
    occ=load(school)
    for Y in ('2024','2025','2026'):
        prev=collections.defaultdict(set)
        for y,ex,n,k,w in occ:
            if y<Y: prev[root(w)].add((y[2:],k[:2]))
        cur=collections.OrderedDict()
        for y,ex,n,k,w in occ:
            if y==Y: cur.setdefault((root(w),k),w)
        tot=collections.Counter(k for (r,k) in cur);hit=collections.defaultdict(list)
        for (r,k),w in cur.items():
            if r in prev: hit[k].append('%s(%s)'%(w,','.join(sorted(a+b for a,b in prev[r]))))
        print('==',school,Y,'이전 낱말 수',len(prev))
        for k in tot: print('  %s %d개 중 %d개:'%(k,tot[k],len(hit[k])),' '.join(hit[k]))
