"""Egzaktna kontrola cele oblasti jednačina i nejednačina."""
import json
import math
import re
from pathlib import Path
from sympy import FiniteSet, S, Symbol, solveset, solve_univariate_inequality
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor, rationalize

root=Path(__file__).resolve().parents[3]
d=json.loads((root/'qa/phase2/g8-extracted.json').read_text())
lessons={l['id'] for l in d['lessons'][16:23]}
bank={t['id']:t for t in d['bank'] if t.get('lesson') in lessons}
x=Symbol('x',real=True)
def ex(s):
    s=re.sub(r'\[\[frac:([^|]+)\|([^\]]+)\]\]',r'(\1)/(\2)',s).translate(str.maketrans('−,²·:','-.^*/')).replace('^','^2')
    assert re.fullmatch(r'[0-9x+*/.()^ -]+',s),s
    return parse_expr(s,local_dict={'x':x},transformations=standard_transformations+(convert_xor,implicit_multiplication_application,rationalize))
def eq(s):
    a,b=s.split('=');return solveset(ex(a)-ex(b),x,domain=S.Reals)
def one(s):
    r=eq(s);assert isinstance(r,FiniteSet) and len(r)==1,(s,r);return next(iter(r))
def ineq(s):
    a,c,b=re.split(r'([<>≤≥])',s);a,b=ex(a),ex(b)
    f={'<':a.__lt__,'>':a.__gt__,'≤':a.__le__,'≥':a.__ge__}[c]
    return solve_univariate_inequality(f(b),x,relational=False)
def eqid(i):return one(bank[i]['math'])
def ch(i):return next(v for v in bank[i]['choices'] if ineq(v)==ineq(bank[i]['math']))
keys={
 'o8-lj-1':'Da' if 5 in eq('2x+1=11') else 'Ne','o8-lj-2':eqid('o8-lj-2'),'o8-lj-3':'3x−7=2',
 'o8-lj-4':str(ex('4x+3').subs(x,-2)).replace('-','−'),'o8-lj-5':'Svaki realan broj' if eq('x+3=x+3')==S.Reals else None,
 'o8-lj-6':'Nijedno' if eq('2x+1=2x+4')==S.EmptySet else None,
 'o8-lj-7':f'Leva strana je {ex("2x+1").subs(x,3)}.',
 'ot8l-1':'Da' if 4 in eq('3x−2=10') else 'Ne', 'ot8l-2':'5x−3=12',
 'o8-et-1':next(c for c in bank['o8-et-1']['choices'] if eq(c)==eq('x−9=4')),
 'o8-et-2':eqid('o8-et-2'),'o8-et-3':eqid('o8-et-3'),'o8-et-4':'Podeliti obe strane nulom',
 'o8-et-5':'Tačno' if eq('2x=10')==eq('2x+3=13') else 'Netačno',
 'o8-et-6':'Treba x=−4' if one('−3x=12')==-4 else None,'o8-et-7':eqid('o8-et-7'),
 'ot8l-3':eqid('ot8l-3'),'ot8l-4':'Deljenje obe strane nulom',
 'o8-rj-1':eqid('o8-rj-1'),'o8-rj-2':eqid('o8-rj-2'),'o8-rj-3':eqid('o8-rj-3'),
 'o8-rj-4':next(c for c in bank['o8-rj-4']['choices'] if ex(c).expand()==ex('4(x−3)+2x').expand()),
 'o8-rj-5':'Svaki realan broj' if eq('3(x+2)=3x+6')==S.Reals else None,
 'o8-rj-6':'Treba 2x−10=8' if eq('2(x−5)=8')==eq('2x−10=8') else None,'o8-rj-7':eqid('o8-rj-7'),
 'ot8l-5':eqid('ot8l-5'),
 'o8-pj-1':one('x+9=23'),'o8-pj-2':one('2x−5=17'),'o8-pj-3':one('2(10+x)=34'),
 'o8-pj-4':'5x=35' if one('5x=35')==7 else None,'o8-pj-5':one('x+x+1=41'),'o8-pj-6':'Ne' if -12<0 else 'Da',
 'o8-pj-7':one('2(x+x+4)=40'),'ot8l-7':one('3x−7=20'),
 'o8-ln-1':ch('o8-ln-1'),'o8-ln-2':ch('o8-ln-2'),'o8-ln-3':ch('o8-ln-3'),
 'o8-ln-4':next(c for c in bank['o8-ln-4']['choices'] if ex(c) in ineq('x<−1')),
 'o8-ln-5':'Pun kružić kod 2, zraka desno' if 2 in ineq('x≥2') and 3 in ineq('x≥2') else None,
 'o8-ln-6':'Treba x≥−3' if ineq('−4x≤12')==ineq('x≥−3') else None,'o8-ln-7':ch('o8-ln-7'),
 'ot8l-10':'Prazan kružić kod 2, zraka desno' if 2 not in ineq('x>2') and 3 in ineq('x>2') else None,
 'svodjenje-jednacina-2':math.lcm(3,4),'svodjenje-jednacina-3':len(eq('x+2=x+3')),
 'svodjenje-jednacina-6':'Svi realni brojevi' if eq('2(x−3)=2x−6')==S.Reals else None,
 'svodjenje-jednacina-10':len(eq('(x−2)²=x²−4x')),
 'svodjenje-jednacina-11':next(c for c in bank['svodjenje-jednacina-11']['choices'] if ex(c).expand()==ex('(x−3)²').expand()),
 'svodjenje-jednacina-13':one('(x+1)²−x²=15'),
 's8-godisnja-3':one('3(x−2)=2x+9'),'s8-simA-5':one('5x−4=31'),'s8-simB-5':one('4(x+1)=28'),'s8-simC-5':one('x:3+2=9'),
 'slozene-nejednacine-1':'Deljenje sa −3', 'slozene-nejednacine-2':'Ne' if -2 not in ineq('x>−2') else 'Da',
 'slozene-nejednacine-3':ch('slozene-nejednacine-3'),'slozene-nejednacine-4':ch('slozene-nejednacine-4'),
 'slozene-nejednacine-5':next(v for v in range(10) if v in ineq('[[frac:x−1|2]]>1,5')),
 'slozene-nejednacine-6':'Prazan skup' if ineq('2(x+1)>2x+3')==S.EmptySet else None,
 'slozene-nejednacine-7':sum(1 for v in range(-2,4) if v in ineq('x>−2') and v in ineq('x≤3')),
 'slozene-nejednacine-8':max(v for v in range(20) if v in ineq('[[frac:2x−1|3]]≤[[frac:x+4|2]]')),
 'slozene-nejednacine-9':(500-80)//65,
 'slozene-nejednacine-10':'(−∞,−1)' if ineq('1−2(x+3)>x−2')==ineq('x<−1') else None,
 'slozene-nejednacine-11':next(c for c in bank['slozene-nejednacine-11']['choices'] if ex(c) in ineq('x<−0,5')),
 'slozene-nejednacine-12':'Da' if ineq('x+1≤x+2')==S.Reals else 'Ne',
 'slozene-nejednacine-13':next(v for v in range(10) if v in ineq('5−2x<−6')),
 'slozene-nejednacine-14':'≤',
 's8-godisnja-4':next(v for v in range(10) if v in ineq('5−3x<−8')),
}
for n in (1,4,5,7,8,9,12,14):
    i=f'svodjenje-jednacina-{n}';keys[i]=eqid(i)
for i,t in bank.items():
    if not i.startswith('ow-'):continue
    family=i[3:i.rfind('-')];m=t['math']
    if family=='eqconcept-table':a=one(m.split(';',1)[0])
    elif family=='eqconcept-parameter':a=ex(m.split('=')[0]).subs(x,-2)
    elif family=='eqconcept-common':
        first,second=m.split(' i ');a=one(first);assert a in eq(second)
    elif family=='transform-pair':a=next(c for c in t['choices'] if eq(c)==eq(m))
    elif family=='transform-zero':a='Ne' if eq(m.split(' → ')[0])!=eq('0=0') else 'Da'
    elif family in ('transform-fraction','solve-fraction','solve-decimal','solve-twosides'):a=one(m)
    elif family=='application-price':n,p=map(int,re.findall(r'\d+',m));a=one(f'{n}x={p}')
    elif family=='application-error':
        span,total=map(int,re.findall(r'\d+',m));a=next(c for c in t['choices'] if eq(c)==eq(f'2x={total-span}'))
    elif family=='application-fraction':
        n,=map(int,re.findall(r'\d+',m));a=one(f'x/3+{n}=x/2')
    elif family=='inequality-boundary':s,b=m.split('; broj ');a='Da' if int(b) in ineq(s) else 'Ne'
    elif family=='inequality-integer':a=math.ceil(ineq(m).sup)-1
    elif family=='inequality-budget':
        p,n=map(int,re.findall(r'\d+',m));a=n//p;assert p*a<=n<p*(a+1)
    else:raise AssertionError(family)
    keys[i]=a
assert len(bank)==165 and set(keys)==set(bank),(len(bank),set(bank)-set(keys))
for i,t in bank.items():
    v=str(keys[i]);assert t['answer']==v,(i,v,t['answer'])
    if 'choices' in t:assert len(set(t['choices']))==len(t['choices']) and v in t['choices'],i
assert one('3x−5=16')==7 and one('4(x−1)=2x+10')==7 and one('x+x+6=30')==12
assert one('(x+2)²−x²=16')==3 and ineq('3−2(x−1)≤9')==ineq('x≥−2')
print('165 egzaktnih ključeva i razrađeni primeri; identitet, kontradikcija, nula, granice i realni kontekst.')
