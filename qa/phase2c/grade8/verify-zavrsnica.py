"""Egzaktni ključ 139 preostalih zadataka, uključujući kratko obnavljanje u ispitima."""
from fractions import Fraction as F
from math import gcd,isqrt,lcm
from statistics import median,mode
import json
from pathlib import Path
root=Path(__file__).resolve().parents[3]
d=json.loads((root/'qa/phase2/g8-extracted.json').read_text())
known={x['id'] for x in d['lessons']}
last={x['id'] for x in d['lessons'][34:]}
bank={t['id']:t for t in d['bank'] if t.get('lesson') in last or t.get('lesson') not in known}
def sq(a):
    q=isqrt(a);assert q*q==a,a
    return q
def pi(n):return str(n)+'π'
def cyl(r,h):return r*r*h
def cyl_surf(r,h):return 2*r*r+2*r*h
def cone(r,h):return F(r*r*h,3)
def sphere_p(r):return 4*r*r
def sphere_v(r):return F(4*r**3,3)
def dec(v):return format(float(v),'g').replace('.',',')
k={}
def put(id,values):k.update({f'{id}-{i}':v for i,v in enumerate(values,1)})
put('s8-valjak',[
 3,'Pravougaonik',pi(5**2),pi(8),pi(cyl_surf(2,9)),pi(cyl(3,2)),sq(100),F(60,2*6),
 F(sq(17**2-15**2),2),pi(4**2+2*4*6),2,F(75,5**2),dec(F(3**2,2)),2*3*8,14,F(cyl(2,9),3**2)])
put('s8-kupa',[
 'Kružni isečak','Omotač',pi(2*6),pi(2*7),sq(10**2-6**2),pi(cone(10//2,12)),
 pi(5**2+45),27//3,10//2,sq((3*96)//8+8**2),'Izvodnica',F(12*8,2),F(8,2*12)*360,
 F(12*9,3),2*F(40,10),pi(cone(3,2)/F('.5'))])
put('s8-lopta',[
 'Sfera',14//2,'Veliki krug',1,pi(sphere_p(4)),pi(sphere_v(3)),2*sq(100//4),
 sq(13**2-12**2),sq(10**2-sq(64)**2),next(r for r in range(1,10) if sphere_v(r)==8*sphere_v(2)),
 'Prazan',3**2,pi(sphere_p(5)//2),'Kružnici',
 pi(4*49),sphere_v(3)/12])
put('s8-tela',[
 F('2.5')*100,dec(F(3500,1000)),'B·H:3','Jednakokraki trougao',42+42//3,1000-125,2*6*2**2-2*2**2,
 F('.4')*F(25,100)*1000,6**3,pi(cyl(4,9)-cone(4,9)),48,3,
 cyl(2,6)+sphere_v(2),'Kroz centar',F('.72')*1000,cyl(1,6)])
put('s8-godina',[
 F(4*25,100),'Slična',0,'Graduiranom posudom',F(8-2,2),F(490+505+505,3),sq(245//5),34-8*3,
 3**2,next(n for n in range(30) if 80-5*n<0),'Unutrašnje',2**3,270+F(410-270,10-6)*2,
 'Površina etikete',20*F(9,6)**2,F(50+4*7-10,4)])
k.update({
 's8-valjak-vezba':F(36//2-10,2),'s8-polugodiste-6':pi(cyl_surf(3,7)),
 's8-dijagnoza-6':pi(cyl_surf(1,3)),'s8-simB-11':F(72,2*4),
 's8-kupa-vezba':pi(F(49*6,3)),
 's8-polugodiste-7':pi(cone(8,sq(17**2-8**2))),'s8-problemska-5':pi(cyl(3,9)-cone(3,9)),
 's8-simA-11':pi(cone(3,8)),'s8-simC-11':pi(3**2+3*10),
 's8-lopta-vezba':2*sq(8**2+6**2),'s8-polugodiste-8':sq(13**2-sq(25)**2),
 's8-problemska-7':pi(sphere_v(sq(108//3//4))),'s8-simA-12':sq(144//4),'s8-simB-12':sphere_v(4//2),
 's8-simC-12':pi(7**2),
 's8-tela-vezba':F(72,4),'s8-godisnja-8':F(8**3,16**2),'s8-problemska-2':F('4.2')*1000/350,
 's8-dijagnoza-7':F('1.75')*1000,'s8-simA-14':F('.45')*1000,'s8-simA-16':60/F('2.4'),
 's8-simB-14':dec(F(780,1000)),'s8-simB-16':18*F(1,3),'s8-simC-14':F('.032')*1000,'s8-simC-16':70-15,
 's8-godina-vezba':F(15*100,250),'s8-problemska-8':80*F(3,2)**3,
 's8-dijagnoza-1':lcm(6,8),'s8-dijagnoza-2':720-450,'s8-dijagnoza-8':F('2.5')*4*100,
 's8-dijagnoza-9':median([7,2,8,4,9]),'s8-dijagnoza-10':F(8*5+2*10,8+2),
 's8-simA-1':137%9,'s8-simA-2':5-(-6),'s8-simA-3':F(24,60),'s8-simA-4':3600/F('.8'),
 's8-simA-9':360//12,'s8-simA-15':dec(F(350,100)),'s8-simA-17':mode([11,9,8,9,12]),
 's8-simA-18':F(7,28)*100,'s8-simA-19':4*148-sum([140,150,152]),
 's8-simB-1':gcd(36,48),'s8-simB-2':-8+3*4,'s8-simB-3':F('.375'),'s8-simB-4':900*F('1.1')*F('.9'),
 's8-simB-9':(5-2)*180,'s8-simB-15':10*8,'s8-simB-17':median([4,6,10,12]),
 's8-simB-18':F(14,14+18+8)*360,'s8-simB-19':F(6*F('2.5')+6,7),
 's8-simC-1':next(v for v in range(10) if (4+v+2)%3==0),'s8-simC-2':-7-(-12),
 's8-simC-3':dec(2-F(3,4)),'s8-simC-4':F(1500-1250,1250)*100,
 's8-simC-9':360//45,'s8-simC-15':F('2.4')*1000,'s8-simC-17':max(12,17,9,14)-min(12,17,9,14),
 's8-simC-18':F(78-60,60)*100,'s8-simC-19':4*5-sum([2,3,7]),
})
assert len(bank)==139 and bank.keys()==k.keys(),(len(bank),bank.keys()-k.keys())
for i,t in bank.items():
    v=dec(k[i]) if isinstance(k[i],float) else str(k[i])
    assert t['answer']==v,(i,v,t['answer'])
    if 'choices' in t:assert len(set(t['choices']))==len(t['choices']) and v in t['choices'],i
assert cyl(2,5)==20 and cyl(2,5)*F('3.14')==F('62.8') and sq(13**2-5**2)==12
assert 3**2+3*sq(3**2+4**2)==24 and cone(4,sq(5**2-4**2))==16 and 360*F(3,12)==90
assert sphere_p(3)==36 and sq(5**2-3**2)==4 and sphere_v(6)/2==144
assert 3*2*F('1.5')==9 and cyl(2,6)+cone(2,6)==32 and 2*3*8+sphere_p(3)==84
assert F(18*50,100)==9 and (F('1.2')-F('1.15'))*1000==50 and 600+12*50==300+18*50
assert 24*90==2160 and 2500-16*100==900 and 50-26==24
print('139 zadataka, 15 razrađenih primera i tri dodatna zahteva simulacija; svih 32 zadatka ranijih razreda obuhvaćena.')
