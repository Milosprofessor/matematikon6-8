"""Nezavisna provera prvih pet lekcija osmog razreda i njihovih zadataka u proverama."""
import json
import re
from fractions import Fraction as F
from math import gcd, isqrt
from pathlib import Path
from sympy import sqrt, simplify

root = Path(__file__).resolve().parents[3]
d = json.loads((root/'qa/phase2/g8-extracted.json').read_text())
lessons = {l['id']: l for l in d['lessons'][:5]}
tasks = {t['id']: t for t in d['bank'] if t.get('lesson') in lessons}

def ratio(a, b):
    f = F(a)/F(b)
    return f'{f.numerator}:{f.denominator}'

keys = {
    '8r-1': isqrt(81)-4, '8r-2': f'{180-45-65}°', '8r-3': 8*5//2,
    '8r-4': isqrt(5**2+12**2),
    '8-1a': ratio(8,12), '8-1b': ratio(30,F('1.2')*100), '8-1c': F('1.08')*100/18,
    '8-1d': ratio(24,6*10), '8-1e': ', '.join(ratio(f,1) for f in sorted([F(5,2),F(3,4),F(1,3)])),
    '8-1f': 'b:a='+ratio(5,3), '8-1g': ratio(45,F('.15')*1000),
    '8-1h': 'Tačno' if F(200,50)==F(2,50) else 'Netačno',
    '8-1i': 18*F(2,3), '8-1j': ratio(F('2.4')*100,200),
    '8-1k': 'CD je četiri puta duža od AB.' if F(1,4)<1 else None,
    't8-1': ratio(35,F('1.4')*100),
    '8-2a': '5 cm i 8 cm' if F(5,8) and all(not sqrt(n).is_rational for n in (2,3)) else None,
    '8-2b': 'Nesamerljive su.' if not sqrt(2).is_rational else None,
    '8-2c': 'Da' if (3*sqrt(2)/(9*sqrt(2))).is_rational else 'Ne',
    '8-2d': 'Da' if (4*sqrt(5)/(10*sqrt(5))).is_rational else 'Ne',
    '8-2e': 'a i a√7' if not sqrt(7).is_rational else None,
    '8-2f': 'Da' if (6*sqrt(3)/(15*sqrt(3))).is_rational else 'Ne',
    '8-2g': 'a i a√2' if not sqrt(2).is_rational and (3*sqrt(5)/(12*sqrt(5))).is_rational else None,
    '8-2h': gcd(18,24),
    '8-2i': 'Razmera je 1:√5, pa su nesamerljive.' if not (1/sqrt(5)).is_rational else None,
    '8-2j': 'a:d=1:√2' if simplify(sqrt(2)**2)==2 else None,
    '8-2k': 'Samerljive duži imaju racionalnu razmeru.',
    't8-2': 'a i a√5' if not sqrt(5).is_rational else None,
    '8-3a': F(4,10)*25, '8-3c': 12/F(7,14), '8-3d': 15/F(9,12), '8-3e': 20/F(5,8),
    '8-3f': F(14,21)*9, '8-3g': 8/F(12,18), '8-3j': isqrt(4*9),
    '8-3h': 'a i b' if len({F(3,2),F(6,4),F(9,6)})==1 and len({F(4,2),F(7,4),F(10,6)})>1 else None,
    '8-3i': f'Proizvodi {5*20} i {8*15} nisu jednaki.',
    '8-3k': '10:x=2:7' if 10/F(2,7)==35 else None,
    't8-3': F(6,15)*25,
    '8-4a': F(4,10)*15, '8-4b': 'AM/AB=AN/AC', '8-4c': F(2,5)*20, '8-4d': F(5,8)*16,
    '8-4e': 'AM:AB='+ratio(6,6+3), '8-4f': F(6,9)*15, '8-4g': 4/F(3,9),
    '8-4h': F(4,4+6)*25, '8-4i': 4/F(3,6), '8-4j': 'OA:OC=OB:OD',
    '8-4k': 'Spoji 5. tačku sa krajem duži, pa kroz 2. povuci paralelu.' if F(2,5-2)==F(2,3) else None,
    '8-4l': f'AN treba da bude {F(3,9)*12}.', 't8-4': F(6,9)*15, 's8-godisnja-1': F(1,2)*18,
}
valid = [c for c in tasks['8-3b']['choices'] if all((lambda a,b,c,d: F(a,b)==F(c,d))(*map(int,re.findall(r'\d+',c))) for _ in [0])]
assert len(valid)==1
keys['8-3b']=valid[0]
ints=lambda s:[int(x) for x in re.findall(r'\d+',s)]
for id,t in tasks.items():
    if not id.startswith('sw-'):
        continue
    family=id[3:id.rfind('-')]
    n=ints(t['math'])
    if family=='r7-compare':
        a,b=n; value='>' if isqrt(a)>b else '<' if isqrt(a)<b else '='
    elif family=='r7-area': value=n[0]*n[1]
    elif family=='r7-error':
        a,b,c=n; assert a+b==c and simplify((sqrt(a)+sqrt(b))**2-c).is_positive
        value='Koren zbira nije zbir korena.'
    elif family=='r7-triangle':
        c,a=n; value=isqrt(c*c-a*a); assert a*a+value*value==c*c
    elif family=='r7-root':
        z,=n; k=isqrt(z//2); value=f'{k}[[sqrt:2]]'
        assert simplify(sqrt(z)-k*sqrt(2))==0
    elif family=='r7-perimeter':
        c,a=n; b=isqrt(c*c-a*a); assert a*a+b*b==c*c
        value=2*(a+b)
    elif family=='ratio-total':
        a,b,total=n; value=F(min(a,b),a+b)*total
    elif family=='measure-units':
        step,a,b=n; value=F(min(a,b),step)
        assert gcd(a,b)==step
    elif family=='measure-build':
        a,b,_=n; assert gcd(a,b)==1 and a>0 and b>0; value='u'
    elif family=='proportion-reverse':
        a,b,c,e=n; assert F(a,b)==F(c,e)
        value=f'{b}:{a}={e}:{c}'
    elif family=='proportion-sum':
        a,b,total=n; value=F(a,a+b)*total
    elif family=='tales-remaining':
        am,ab,ac=n; value=ac*(1-F(am,ab))
    else: raise AssertionError(family)
    keys[id]=value

assert len(keys)==126 and keys.keys()==tasks.keys()
for id,v in keys.items():
    t=tasks[id]
    assert t['answer']==str(v),(id,v,t['answer'])
    if 'choices' in t:
        assert len(set(t['choices']))==len(t['choices']) and t['choices'].count(str(v))==1,id
assert [len([t for t in tasks.values() if t['lesson']==l]) for l in lessons]==[40,18,24,24,20]
assert 6**2+8**2==10**2 and 'a²+b²=c²' in lessons['kratko-obnavljanje-7']['solved']['steps'][0]
assert ratio(15,F('.6')*100)=='1:4' and gcd(8,12)==4
assert F(6,9)*15==10 and F(3,9)*12==4
for a,b,c,d in ((6,9,2,3),(200,50,4,1),(12,30,2,5),(5,10,7,14)):
    assert F(a,b)==F(c,d)
print('126 matematičkih ključeva (uključene sve varijante i pet zadataka u proverama); 5 teorijskih celina i razrađenih primera.')
