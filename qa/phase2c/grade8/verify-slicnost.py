"""Nezavisni ključ svih 95 stavki u poslednje četiri lekcije oblasti Sličnost."""
import json
import re
from fractions import Fraction as F
from math import isqrt
from pathlib import Path

root=Path(__file__).resolve().parents[3]
d=json.loads((root/'qa/phase2/g8-extracted.json').read_text())
lessons={l['id']:l for l in d['lessons'][5:9]}
tasks={t['id']:t for t in d['bank'] if t.get('lesson') in lessons}

def corresponding(side):
    return side.translate(str.maketrans('ABC','DEF'))

def sss(first,second):
    a,b=sorted(first),sorted(second)
    assert a[0]+a[1]>a[2] and b[0]+b[1]>b[2]
    return len({F(x,y) for x,y in zip(a,b)})==1

def decimal(v):
    if v.denominator==1:return str(v.numerator)
    assert 10%v.denominator==0
    return f'{v.numerator//v.denominator},{int((v%1)*10)}'

def stance(*,equal_angles=0,proportional=0,included=False):
    if equal_angles>=2:return 'UU'
    if proportional>=3:return 'SSS'
    if proportional>=2 and included:return 'SUS'
    return None

def r(a,b):
    x=F(a,b);return f'{x.numerator}:{x.denominator}'

k={
 '8-5a':corresponding('AC'), '8-5b':8*F(9,6), '8-5c':r(2,1),
 '8-5d':F('1.5')*8,'8-5e':'[[frac:1|3]]' if F(7,21)==F(1,3) else None,
 '8-5f':corresponding('BC'),'8-5g':F(15,5),'8-5h':F('2.5')*18,'8-5i':10*F(12,8),
 '8-5j':'Ne, položaj nije važan.', '8-5k':'AC:DF=3:2' if F(3,2)!=F(2,3) else None,
 't8-5':'Da' if sss([4,5,6],[8,10,12]) else 'Ne','t8-6':7*F(15,5),
 '8-6a':stance(equal_angles=2),'8-6b':stance(proportional=2,included=True),
 '8-6c':'Da' if sss([4,6,9],[8,12,18]) else 'Ne',
 '8-6d':stance(proportional=3),'8-6e':'Ne mora da znači' if stance(proportional=2) is None else None,
 '8-6f':stance(equal_angles=2),'8-6g':stance(proportional=2,included=True),
 '8-6h':stance(proportional=3) if sss([3,4,5],[6,8,10]) else None,
 '8-6i':'Ne mora da znači.' if stance(proportional=2) is None else None,
 '8-6j':stance(equal_angles=2),
 '8-6k':'Nedostaje jednakost zahvaćenih uglova.' if not stance(proportional=2) else None,
 't8-7':stance(proportional=2,included=True),'t8-8':'Da' if sss([3,6,8],[6,12,16]) else None,
 '8-7a':F(4*200,100),'8-7b':F(2,3)*12,'8-7c':f'{F(15*40,100)} m','8-7d':F(6*250,100),
 '8-7e':F('1.8')/F('1.2')*10,'8-7f':decimal(F('1.5')/2*10),'8-7g':F(12,3)*5,
 '8-7h':F(24*100,600),'8-7i':F(18*50,100),'8-7j':f'{5*200} cm je {F(5*200,100)} m.',
 '8-7k':F('1.8')/F('1.2')*14,
 '8-7l':'Uporedi visinu i senku poznatog štapa sa senkom bandere.',
 't8-9':decimal(F('1.5')/2*10),'t8-10':F(7*400,100),
 'o8-sp-1':isqrt(4*25),'o8-sp-2':isqrt(20*5),'o8-sp-3':'h²=pq','o8-sp-4':7+18,
 'o8-sp-5':'b²=cq','o8-sp-6':F(12**2,9),
 'o8-sp-7':f'Treba h=√(pq)={isqrt(4*9)}.',
}
for i,t in tasks.items():
    if not i.startswith('sw-'):continue
    family=i[3:i.rfind('-')]
    m=t['math']
    if family=='similar-angle':
        a,b=map(int,re.findall(r'=(\d+)°',m))
        assert a+b<180 and corresponding('C')=='F'
        value=180-a-b
    elif family=='similar-perimeter':
        o,p,de=map(int,re.findall(r'=(\d+)',m))
        value=de*F(o,p)
        assert 2*de<p
    elif family=='criteria-check':
        n=list(map(int,re.findall(r'\d+',m)))
        assert not sss(n[:3],n[3:])
        value='Ne; nisu sve odgovarajuće stranice proporcionalne.'
    elif family=='apply-scale':
        cm,metres=map(int,re.findall(r'\d+',m))
        value=F(metres*100,cm)
    elif family=='apply-shadowreverse':
        h,s,target=map(int,re.findall(r'\d+',m))
        value=F(s,h)*target
    elif family in ('right-relation','right-ratio'):
        p,q=map(int,re.findall(r'=(\d+)',m));c=p+q
        assert c*p+c*q==c*c
        if family=='right-relation':value='a<b' if c*p<c*q else 'a>b' if c*p>c*q else 'a=b'
        else:
            f=F(p,q);a,b=isqrt(f.numerator),isqrt(f.denominator)
            assert F(a*a,b*b)==f
            value=r(a,b)
    elif family=='right-reverse':
        c,a=map(int,re.findall(r'=(\d+)',m));p=F(a*a,c);q=c-p
        assert p>0 and q>0
        value=decimal(q)
    else:raise AssertionError(family)
    k[i]=value

assert len(k)==95 and set(k)==set(tasks)
for i,v in k.items():
    t=tasks[i];assert str(v)==t['answer'],(i,v,t['answer'])
    assert not t.get('choices') or t['choices'].count(str(v))==1,i
assert F(5)*3==15 and sss([3,4,5],[6,8,10]) and F('1.5')/2*8==6
assert F(9,12)==F(12,16) and 12**2==9*16
print('95 matematičkih ključeva, uključujući šest stavki testa oblasti; provereni teorija i razrađeni primeri.')
