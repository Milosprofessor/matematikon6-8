"""Egzaktne provere nagiba, nula, sistema i tekstualnih modela."""
from fractions import Fraction as F
import json
from pathlib import Path
root=Path(__file__).resolve().parents[3]
d=json.loads((root/'qa/phase2/g8-extracted.json').read_text())
ls={x['id'] for x in d['lessons'][30:34]}
bank={t['id']:t for t in d['bank'] if t.get('lesson') in ls}

def line(x1,y1,x2,y2):
    k=F(y2-y1,x2-x1)
    return k,y1-k*x1
def value(k,b,x):return k*x+b
def zero(k,b):return -F(b,k)
def fmt(v,decimal=False):
    v=F(v)
    if decimal:
        assert 10%v.denominator==0
        return ('−' if v<0 else '')+f'{abs(F(v))*10//10},{int(abs(v)*10)%10}' if v.denominator!=1 else str(v)
    return str(v)
def system(a,b,c,d,e,f):
    delta=a*e-b*d
    if not delta:
        return 'infinite' if a*f==c*d and b*f==c*e else 'none'
    x,y=F(c*e-b*f,delta),F(a*f-c*d,delta)
    assert a*x+b*y==c and d*x+e*y==f
    return x,y
def p(a,b,c,d,e,f):
    x,y=system(a,b,c,d,e,f);return f'({x};{y})'
k={}
def put(id,values):
    k.update({f'{id}-{i}':v for i,v in enumerate(values,1)})
put('s8-funkcija',[
 line(-2,1,0,7)[1],value(-4,1,1)-value(-4,1,0),value(-2,5,3),'Masa',
 zero(2,5-17),F(12,6-2),line(3,1,4,-1)[1],value(12,180,15),line(2,460,5,850)[1],
 'Ne daje funkciju y od x','Na y-osi',fmt(F(-10,4),True),line(1,82,3,70)[1],
 value(4,0,0),str(line(-2,5,2,-3)[0]).replace('-','−'),(F('2')-F('1.2'))*1000*F(7,4)])
put('s8-znak',[
 'Na x-osi',int(7==0),'Svi realni brojevi','Opada' if -1<0 else None,fmt(zero(4,-14),True),
 f'x>−{abs(zero(3,6))}',fmt(F(-3,2),True),'Poklapaju se' if F(4,2)==2 and F(-6,2)==-3 else None,
 3*zero(5,-20),next(x for x in range(20) if 160+12*x<100+20*x),
 'k=0',zero(5,-15),'x>2' if zero(-2,4)==2 else None,
 'Paralelna i različita','Seku se' if 4!=3 else None,line(5,0,1,12)[1]])
put('s8-sistemi',[
 'Da' if 2+2*3==8 else 'Ne','Vertikalna',0,'(2;-1)',p(1,0,3,2,1,10),
 p(-1,1,-2,1,1,8),p(3,1,11,1,-1,1),0 if system(2,1,1,4,2,3)=='none' else None,
 p(1,1,6,1,-1,2),'Svi parovi (7; y)',0 if system(1,0,3,1,0,5)=='none' else None,
 p(1,1,1,1,-1,5),3*2,'0x+0y=0',p(0,1,2,2,3,7),p(2,3,1,3,-2,8)])
put('s8-model',[
 'x+y','y+3',14,2*(100+160),system(1,1,34,1,-1,6)[0],system(1,1,9,2,3,22)[1],
 system(1,1,8,200,300,1900)[0],system(1,1,22,1,-1,4)[0]*system(1,1,22,1,-1,4)[1],
 system(1,1,5,1,3,9)[1],sum(u*v for u,v in zip((10,1),system(1,1,10,9,-9,36))),
 'Ne',system(3,2,16000,3,1,14000)[1],'Ne' if system(1,1,7,2,5,24)[1].denominator!=1 else 'Da',
 'y:x',system(1,1,54,1,-1,28)[1],system(1,1,18,2,3,47)[0]])
k.update({
 's8-funkcija-vezba':str(value(4,-3,-2)).replace('-','−'),
 's8-znak-vezba':'−2', 's8-sistemi-vezba':p(1,3,16,1,-1,4),
 's8-model-vezba':system(1,1,14,1,-1,2)[1],
 's8-polugodiste-1':value(-2,1,-3),'s8-godisnja-7':value(*line(-2,1,4,10),8),
 's8-dijagnoza-3':value(9,50,4),'s8-simA-6':line(-1,8,0,6)[1],
 's8-simB-6':value(*line(0,9,3,15),5),'s8-simC-6':zero(*line(0,-4,2,2)),
 's8-polugodiste-4':zero(F(-1,2),7), 's8-problemska-1':'Negativan nagib',
 's8-simA-8':next(x for x in range(20) if 200+30*x<55*x), 's8-simB-8':line(-3,0,0,6)[0],
 's8-simC-8':sum(2*x+1<4 for x in range(-3,4)),
 's8-polugodiste-5':p(2,1,14,1,-1,1),'s8-problemska-4':3*7,'s8-dijagnoza-4':p(1,1,16,1,-2,1),
 's8-simA-7':p(1,1,19,1,-1,5),'s8-simB-7':p(1,0,-2,-3,1,7),'s8-simC-7':p(1,1,0,2,-1,9),
 's8-godisnja-6':system(2,1,570,1,1,335)[1],'s8-problemska-6':2*system(1,1,750,4,3,2450)[1],
 's8-simA-20':system(1,1,24,90,150,2940)[1],'s8-simB-20':system(1,1,16,100,200,2500)[0],
 's8-simC-20':system(1,1,26,3,1,50)[1]})
assert len(bank)==90 and k.keys()==bank.keys(),(len(bank),bank.keys()-k.keys())
for id,t in bank.items():
    x=str(k[id]);assert t['answer']==x,(id,x,t['answer'])
    if 'choices' in t:assert len(set(t['choices']))==len(t['choices']) and x in t['choices']
assert line(1,4,3,10)==(3,1) and zero(-6,90)==15
assert system(2,3,12,2,-1,4)==(3,2) and system(2,-4,6,-1,2,-3)=='infinite'
assert system(3,1,250,1,1,110)==(70,40) and system(1,1,10,2,4,31)==(F(9,2),F(11,2))
print('90 tačnih ključeva i 12 razrađenih primera; grafik, nula, racionalni parovi i kontekst.')
