"""Egzaktni obračun 62 zadatka o presecima, omotaču i zapremini."""
import json
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
from sympy import sqrt

root=Path(__file__).resolve().parents[3]
d=json.loads((root/'qa/phase2/g8-extracted.json').read_text())
lessons={x['id'] for x in d['lessons'][27:30]}
bank={t['id']:t for t in d['bank'] if t.get('lesson') in lessons}
def diag(*legs):
    sq=sum(l*l for l in legs);q=isqrt(sq)
    assert q*q==sq,sq
    return q
def leg(c,a):return sqrt(c*c-a*a)
def m(o,s):return F(o*s,2)
def v(b,h):return b*F(h,3)
def hexbase(a):return 6*a*a*sqrt(3)/4
def sides(n):return n+2
k={}
def group(pre,vals):
    k.update({f'{pre}-{i}':v for i,v in enumerate(vals,1)})
group('s8-prizma',[
 2,'Pravougaonik',4**3,18*7,diag(6,8),F(5*12,2)*4,6,14//2,leg(17,15),
 f'{hexbase(4)*9/sqrt(3)}√3',6,diag(9,12),2*48+2*(6+F(48,6))*7,'Trostranu',2*15+72,diag(9,12,20)])
assert 2*6**2==(6*sqrt(2))**2
group('s8-piramida',[
 6,'Visina piramide',3*8,m(7,4),m(6*3,7),m(4*4,3),diag(8,15),diag(5,12),
 F((384-12**2)*2,4*12),'4√2','Vrh i teme osnove',m(30,8),2*leg(13,12),'Osnova',F(90*2,6*5),m(4*12,diag(6,8))])
assert sqrt(4*4+4*4)==4*sqrt(2)
group('s8-zapremina',[
 v(15,6),81//3,'dm³','Ne',F(3*72,3*8),isqrt(3*48//9),
 '24√3','1,5',diag(diag(6,8)//2,12),
 F(3*18,int(hexbase(2)/sqrt(3))),2,F(3*56,7),v(8**2,leg(5,4)),3,m(10,6),
 6*5*9-v(6*5,9)])
assert 18*sqrt(3)*4/3==24*sqrt(3)
assert F(1,2)*3==F(3,2)
k.update({
 's8-prizma-vezba':154-2*32,
 's8-piramida-vezba':leg(13,24//2),
 's8-zapremina-vezba':v(18,F('2.5')),
 's8-polugodiste-2':2*3,'s8-problemska-3':diag(2,3,6),'s8-simA-10':3,
 's8-simB-13':leg(leg(26,24),8),'s8-simC-10':sides(6),
 's8-polugodiste-3':m(4*isqrt(25),6),'s8-dijagnoza-5':4,'s8-simB-10':5-1,
 's8-simC-13':m(4*10,diag(5,12)),'s8-godisnja-5':F(3*150,45),'s8-simA-13':2*leg(15,12),
})
assert 2*F(3*4,2)+(3+4+diag(3,4))*10==132
assert diag(3,4,12)==13 and hexbase(2)*5==30*sqrt(3)
assert 6*6+m(4*6,5)==96 and leg(5,3)==4 and 18*diag(12,5)+10*diag(12,9)==384
assert v(4*9,10)==120 and 6**2*sqrt(3)/4*5/3==15*sqrt(3) and leg(13,5)==12
assert len(bank)==62 and k.keys()==bank.keys(),(len(bank),bank.keys()-k.keys())
for id,value in k.items():
    t=bank[id]
    assert t['answer']==str(value),(id,value,t['answer'])
    if 'choices' in t:assert t['choices'].count(str(value))==1,id
print('62 zadatka, uključujući provere i simulacije iz banke, i devet razrađenih primera.')
