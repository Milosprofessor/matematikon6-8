"""Nezavisna recenzija sedam lekcija o prostoru, ravnima i poliedrima."""
import itertools as it
import json
import re
from pathlib import Path
from sympy import Matrix

root=Path(__file__).resolve().parents[3]
d=json.loads((root/'qa/phase2/g8-extracted.json').read_text())
ls={x['id']:x for x in d['lessons'][9:16]}
bank={x['id']:x for x in d['bank'] if x.get('lesson') in ls}
v=list(it.product((0,1),repeat=3))
edges={tuple(sorted((a,b))) for a,b in it.combinations(v,2) if sum(x!=y for x,y in zip(a,b))==1}
faces=[{a for a in v if a[i]==j} for i in range(3) for j in (0,1)]
corners=(0,0,0)
degree=sum(corners in e for e in edges)
incident_faces=sum(corners in face for face in faces)
assert all(sum(a in face and b in face for face in faces)==2 for a,b in edges)
assert len(edges)==12 and incident_faces==degree==3
assert len([a for a in v if all(x!=y for x,y in zip(a,corners))])==1
assert len({frozenset(face) for face in faces})==6
assert all(len(face)==4 for face in faces)

A,B,C,D=(Matrix(p) for p in [(0,0,0),(1,0,0),(1,1,0),(0,1,0)])
ez=Matrix([0,0,1]);ez2=Matrix([0,0,2])
assert (B-A).cross(ez)!=Matrix([0,0,0])
assert Matrix.hstack(B-A,ez,C-A).det()!=0
assert Matrix.hstack(B-A,-(B+ez-(A+ez))).rank()==1
tetra=[A,B,D,ez]
assert Matrix.hstack(B-A,D-A,ez-A).det()!=0
assert all((b-a).cross(c-a).norm()>0 for a,b,c in it.combinations(tetra,3))

def project(a):return Matrix([a[0],a[1],0])
def euler(*,V=None,E=None,F=None):
    if V is None:return 2+E-F
    if E is None:return V+F-2
    if F is None:return 2-V+E
    return V-E+F==2
assert (B+ez-A-ez).norm()==(project(B+ez)-project(A+ez)).norm()
AB=(B+ez2-A-ez).norm();ABp=(project(B+ez2)-project(A+ez)).norm()
assert AB>ABp and project(A+ez)==project(A+ez2)==A
assert (B-A).dot(ez)==0 and (D-A).dot(ez)==0
assert Matrix.hstack(B-A,D-A).rank()==2

keys={}
def group(prefix,*values):
    assert len(values)==7
    keys.update({f'{prefix}-{i}':x for i,x in enumerate(values,1)})
group('o8-ms',len(v),'Isprekidana','Netačno',incident_faces,'Naspramne strane su paralelne.',1,f'Kocka ima {len(edges)} ivica.')
group('o8-tpr','A∈p','Tačno jednu ravan','Tri kolinearne tačke','p⊂α',len(list(it.combinations([A,B,C],2))),'Prava i tačka van nje',len(list(it.combinations(tetra,3))))
group('o8-opr','Seku se','Mimoilazne','a⊂α, a∩α={P} ili a∥α','Mimoilazne','Paralelne','Tačno','Mogu biti mimoilazne.')
group('o8-dr','Paralelne','Prava','Dve paralelne prave','α∥β','Prava koja sadrži zajedničku ivicu','Ne',len(list(it.combinations(tetra,3))))
group('o8-or','p⊥α','AA_1','Tačno','Ravan zida','p seče α u jednoj tački.','Normalne ravni','Jedna prava nije dovoljna.')
group('o8-pro','A′=A','Tačka','AB>A′B′' if AB>ABp else None,'AB=A′B′','Normala na ravan','Kad je AB normalna na ravan','AB≥A′B′')
group('o8-po',len(faces),euler(V=6,F=5),'Mnogouglovi',euler(V=8,E=12),'Lopta','Važi' if euler(V=5,E=8,F=5) else 'Ne važi',euler(E=15,F=7))
keys.update({'ot8p-4':'Kocka','s8-godisnja-2':'Istu kao duž','ow-poly-edge-0':'Zajednička duž dve strane'})

for i,t in bank.items():
    m=t['math']
    if i.startswith('ow-poly-impossible-'):
        V,F,E=map(int,re.findall(r'=(\d+)',m));keys[i]='Da' if euler(V=V,E=E,F=F) else 'Ne'
    elif i.startswith('ow-poly-counts-'):
        F,=map(int,re.findall(r'F=(\d+)',m));keys[i]=euler(V=2*F-4,F=F)
    elif i.startswith('sw-'):
        f=i[3:i.rfind('-')]
        if f=='space-face':keys[i]='Četiri temena, četiri ivice.'
        elif f=='space-edges':keys[i]=len(edges)-degree
        elif f=='space-hidden':keys[i]='Zaklonjene ivice i dalje postoje.'
        elif f=='plane-membership':keys[i]=m[0]+'∈α'
        elif f=='plane-unique':keys[i]='Tri nekolinearne tačke.'
        elif f=='plane-four':keys[i]=1
        elif f=='lines-plane':keys[i]='Tačno jednu.'
        elif f=='lines-intersection':keys[i]='Postoji jedna ravan koja ih sadrži.'
        elif f=='lines-counter':keys[i]='Da leže u istoj ravni.'
        elif f=='planes-common':keys[i]='U obe ravni.'
        elif f=='planes-exclude':keys[i]=m[0]+'∉p'
        elif f=='planes-three':keys[i]='Te tri tačke su kolinearne.'
        elif f=='normal-two':keys[i]='Da.'
        elif f=='normal-parallel':keys[i]='q⊥α'
        elif f=='normal-angle':keys[i]=90 if ez.dot(B-A)==0 else None
        elif f=='project-endpoints':keys[i]='Projektuj krajeve i spoji njihove projekcije.'
        elif f=='project-plane':keys[i]='Sama duž AB.'
        elif f=='project-reverse':keys[i]='AB⊥α'
        else:raise AssertionError(f)
assert len(bank)==172 and set(keys)==set(bank),(len(bank),set(bank)-set(keys))
for i,t in bank.items():
    k=str(keys[i]);assert t['answer']==k,(i,t['answer'],k)
    if 'choices' in t:assert len(t['choices'])==len(set(t['choices'])) and k in t['choices'],i
assert euler(V=len(v),E=len(edges),F=len(faces))
assert euler(V=4,E=6,F=4)
assert euler(V=6,E=9,F=5)
print('172 ključa; kocka, odnosi pravih i ravni, Ortogonalnost, projekcije i Ojlerovi proračuni.')
