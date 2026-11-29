"""Ključ iz brojanja parova, triangulacije, odnosa, površina i podudarnosti."""
import json
from itertools import combinations
from math import isqrt
from fractions import Fraction as F
from pathlib import Path
data=json.loads((Path(__file__).resolve().parents[2]/'phase2/g7-extracted.json').read_text())
def D(n):
 return sum(1 for i,j in combinations(range(n),2) if (j-i) not in (1,n-1))
def A(n):return (n-2)*180
def U(n):return 180-F(360,n)
assert D(8)==20 and D(9)==27 and A(7)==900 and A(5)-sum((95,100,110,120))==115 and D(360//24)==90
assert U(8)==135 and (180-60)//2==60 and 360//(90//2)==8
assert 32*4//2==64 and 12*8-3*4==84 and 36*3//2==54
assert 12*F(2,3)==8 and 12*F(1,3)==4
assert A(5)-4*85>180 and 360%50!=0 and (5*360)//180+2==12
assert 4+8==10+2 and 3+4>5 and 5*15==75
spec={
'dijagonale-mnogougla':[D(3),6-3,'AC',D(5),9+3,'Svaka dijagonala je brojana sa oba kraja',D(10),next(n for n in range(3,20) if D(n)==14),D(11)-D(10),len(list(combinations(range(8),2))),D(4),12-3,D(6)-(6-3),next(n for n in range(3,20) if D(n)==n)],
's7-uglovi':[8,6-2,'Nekonveksan',180-137,A(12),1260//180+2,A(4)-sum((82,96,101)),360-sum((50,65,80,90)),A(8)-A(7),'Ne',A(5+3),9-2,360//18,5*360//180+2,180-56,10+2-4],
's7-pravilni':[F(360,5),2*2,7,'Sve stranice su jednake',U(12),3*F(360,40),6//2,'Simetrala pripadnog centralnog ugla',F(360,F(180,6)),'Ne',F(180-F(360,10),2),F(360,20),F(14,2),F(360,180-165)-3,6*4,'SUS'],
's7-povrsina':[8*F(5,2),'Normalno rastojanje centra do stranice',F(7*4,2),'m²',9*8-3**2,F(2*64,32),8*5+F(8*3,2),3**2,isqrt(13**2-(10//2)**2),2*(7+5)-2-1+2+1,15,F(54,9),F((10+6)*5,2)+3**2,20**2-(20-2*2)**2,isqrt(36)//2,6*F(4**2,4)],
's7-centri':['Ortocentar',18//2,'Sredinu naspramne stranice','B',2*5,F(3,2)*14,'Izvan trougla','SSS',54//2,'Podudarni su po SUS',2,24//3,'U unutrašnjosti',3*6,'Težište','SUS'],
}
assert 8**2+15**2==17**2 and 5**2+12**2==13**2
extra={
 's7-uglovi':{'s7-polugodiste-1':U(8),'s7-godisnja-7':D(7+3),'s7-izazov-2':F(360,F(180,4))},
 's7-povrsina':{'s7-godisnja-9':8*isqrt(17**2-8**2)},
 's7-centri':{'s7-geometrija-primena':F(18*12,2),'s7-polugodiste-10':F(30,3),'s7-izazov-9':F(3,2)*14-F(14,2)}
}
for lesson,values in spec.items():
 tasks={t['id']:t for t in data['bank'] if t['lesson']==lesson}
 key={f'{lesson}-{i}':v for i,v in enumerate(values,1)}|extra.get(lesson,{})
 assert set(key)==set(tasks),(lesson,set(key)^set(tasks))
 for id,v in key.items():
  t=tasks[id];assert t['answer']==str(v),(id,t['answer'],v)
  if t.get('choices'):assert t['choices'].count(str(v))==1 and len(set(t['choices']))==len(t['choices'])
 print(lesson,len(tasks),'provera')
