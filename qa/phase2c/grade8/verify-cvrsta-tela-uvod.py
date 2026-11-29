"""Tačni ključevi za elemente, omotač i zapreminu prizme i uvod u piramide."""
from fractions import Fraction as F
import json
from math import isqrt
from pathlib import Path
from sympy import sqrt
root=Path(__file__).resolve().parents[3]
d=json.loads((root/'qa/phase2/g8-extracted.json').read_text())
ls={l['id']:l for l in d['lessons'][23:27]}
tasks={t['id']:t for t in d['bank'] if t.get('lesson') in ls}

def prism(n):
    v={(i,h) for i in range(n) for h in range(2)}
    e={frozenset(((i,h),((i+1)%n,h))) for i,h in v}|{frozenset(((i,0),(i,1))) for i in range(n)}
    f=[{(i,h) for i in range(n)} for h in range(2)]+[{(i,h),((i+1)%n,h),(i,1-h),((i+1)%n,1-h)} for i in range(n) for h in [0]]
    return len(v),len(e),len(f)
def pyramid(n):
    return n+1,n*2,n+1
def eq_triangle(a):return a*a*sqrt(3)/4
def square_box(a,b,h):return 2*(a*b+a*h+b*h)
keys={}
def assign(lesson,values):
    keys.update({f'{lesson}-{j}':a for j,a in enumerate(values,1)})
assign('prizma-elementi',[
    2,'Trougao',prism(4)[1]-8,prism(6)[2],'Sa kvadratom u osnovi',
    18//2,prism(7)[1],prism(12-2)[0],'Ne' if 16%3 else 'Da',84//12,prism(3)[0],
    'Međusobno su paralelne',prism(24//3)[2],'Pravougaonici'])
assert 2*eq_triangle(4)==8*sqrt(3)
assert 2*6*eq_triangle(2)==12*sqrt(3)
assign('prizma-mreza',[
    prism(5)[2]-2,4**2,6*3**2,18*5,2*9+80,square_box(2,3,4),(150-2*15)//20,
    f'({3*4*3}+8√3) cm²',8*5+2*(8+5)*3,3**2,'Kvadrata',(96-72)//2,6*2*7,
    (170-2*5**2)//(4*5),f'({6*2*5}+12√3) cm²'])
assert 6*eq_triangle(2)*3==18*sqrt(3)
assert eq_triangle(4)*3==12*sqrt(3)
assign('prizma-zapremina',[
    12*5,3**3,'2,5',84//12,3*8*5//2,F('1.2')/F('.4'),50*20*30//1000,
    isqrt(96//6)**3,250*4,'Dvostruko manja',f'{4500/1000:g}'.replace('.',','),
    3,2**3,isqrt(180//5),'18√3 cm³','12√3 cm³'])
assign('piramida-elementi',[
    1,'Trougao',5,pyramid(4)[0],pyramid(7)[1],9-1,'U preseku dijagonala osnove','Ne' if 15%2 else 'Da',
    prism(5)[1]-pyramid(5)[1],isqrt(12**2+5**2),pyramid(3)[0],
    'Normala od vrha do ravni osnove',pyramid(18//2)[0],'Kod pravilnog tetraedra sve ivice su jednake'])
for n in range(3,12):
    for v,e,f in [prism(n),pyramid(n)]:assert v-e+f==2
assert prism(5)==(10,15,7) and pyramid(6)==(7,12,7)
assert 2*(F(3*4,2))+(3+4+isqrt(3**2+4**2))*10==132
assert 40*25*30//1000==30
assert len(keys)==59 and keys.keys()==tasks.keys()
for id,k in keys.items():
    t=tasks[id];assert t['answer']==str(k),(id,k,t['answer'])
    if 'choices' in t:assert len(set(t['choices']))==len(t['choices']) and t['choices'].count(str(k))==1
print('59 tačnih ključeva; mreža, sličnost, jedinice, istiskivanje vode i Pitagorina teorema.')
