"""Egzaktni ključ: krug i rotacija, statistika, greška i sinteza."""
import json
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
from statistics import median, mode
d=json.loads((Path(__file__).resolve().parents[2]/'phase2/g7-extracted.json').read_text())
def m(xs):return F(sum(xs),len(xs))
def middle(a):
 a=sorted(a);return F(a[(len(a)-1)//2]+a[len(a)//2],2)
def decimal(v,places):
 n=v*10**places;assert n.denominator==1
 n=int(n);sgn='-' if n<0 else '';n=abs(n)
 return f'{sgn}{n//10**places},{n%10**places:0{places}d}'
def rot(p,q,mode):
 x,y=p[0]-q[0],p[1]-q[1]
 a,b={'+90':(-y,x),'-90':(y,-x),'180':(-x,-y)}[mode]
 return (q[0]+a,q[1]+b)
def piv(k):return 'π' if k==1 else f'{k}π'
df=lambda s:F(s)
origin=(0,0)
assert 100//2==50 and df('31.416')*3==df('94.248')
assert 360-(2*52)==256 and F(150*2,3*2)==50
assert 2*7==14 and 6*10==60 and 2*6==12
assert 20**2//4==100 and 16**2-8**2*4==0 and isqrt(36+8**2)==10
assert rot((7,1),(3,1),'+90')==(3,5) and middle([3,9])==6
assert m([5]*4+[11]*2)==7 and middle([11,5,6])==6 and 2*5-5==5
assert df('6.2')-df('6.18')==df('0.02') and df('6.5')-df('0.2')==df('6.3') and 30*df('0.002')==df('0.06')
assert 2*11==22 and isqrt(9*9+12*12)==15 and middle([4,10])==7
spec={
's7-kruznica':[2*5,60//2,30*2,180//2,(360-60)//2,33,180-70,180-90-30,2*30,F(90,3), (360-80)//2,2*6,43,2*40,40*2,F(120,3)],
's7-luk':[2*4,piv(2*5),piv(F(6,6)),piv(F(8,2)),piv(2*8*F(90,360)),12//2,piv(4*6),decimal(10*df('3.14'),1),F(4,2*12)*360,f'{piv(4)}+{2*4}',piv(F(90,360)*2*10),2*5,16//2,F(5,2*15)*360,piv(1),f'{piv(5)}+{2*5}'],
's7-isecci':[piv(4**2),piv((12//2)**2),isqrt(16),str(F(90,360)),piv(F(4**2,4)),piv(6**2-4**2),f'{8**2}-{piv((8//2)**2)}',f'{8*3}+{piv(F((8//2)**2,2))}',F(4,24)*360,isqrt(20+4**2),piv(F(6**2,4)),piv(6**2),piv(8**2-6**2),F(6,36)*360,isqrt(36),isqrt(28+6**2)],
's7-rotacija':[rot((3,0),origin,'+90')[1],5,0,rot((3,5),origin,'180')[0],rot((3,5),origin,'-90')[1],20+75,rot((5,1),(1,1),'+90')[1],5,'360/8',middle([1,7]),rot((4,6),origin,'-90')[1],rot((4,0),origin,'+90')[1],40+75,'360/12',0,middle([2,8])],
's7-podaci':[m([3,5,7]),middle([9,3,4]),mode([3,5,3,6]),3+6,decimal(middle([9,3,2,10]),1),3*7-3-5,2*3-3,str(m([3]*2+[5]*3)),F(5,5),m([3]*4+[9]*2),decimal(middle([9,4,2,10]),1),m([4,6,8]),3*8-4-6,F(10,5),mode([4,6,4,7]),m([4]*4+[10]*2)],
's7-procena':[decimal(F(44,10),1),decimal(df('4.2')-df('4.18'),2),isqrt(17),abs(4-4),decimal(-F(475,100),2),F(2,2),decimal(df('4.5')-df('0.2'),1),decimal(min([df('4.49'),df('4.50')],key=lambda x:abs(x-df('4.496'))),2),3*1,decimal(10*df('0.002'),2),decimal(-F(575,100),2),decimal(F(54,10),1),F(4,2),3*2,isqrt(26),decimal(20*df('0.002'),2)],
's7-sinteza':[F(8,2)*3,piv(2*9),isqrt(144),rot((7,9),origin,'180')[0],decimal(middle([9,7,2,10]),1),F(10,2),isqrt(3**2+4**2),F(11-1,2),decimal(30*df('3.1416')-94,3),F(6,2)*4,decimal(middle([9,8,2,10]),1),2*7,F(12,2),F(8,48)*360,isqrt(196),middle([3,9])]
}
extra={
's7-kruznica':{'s7-polugodiste-8':360-52*2,'s7-izazov-5':decimal(F(360*3,(3+5)*2),1)},
's7-luk':{'s7-polugodiste-4':piv(2*15//2),'s7-izazov-7':5+9},
's7-isecci':{'s7-polugodiste-9':piv(F(8**2,2)-2*F((8//2)**2,2)),'s7-godisnja-10':piv(F(10**2-6**2,4))},
's7-rotacija':{'s7-krug-primena':f'{28}+{piv(F(28,4))}','s7-polugodiste-6':rot((0,7),origin,'+90')[0],'s7-godisnja-8':sum(rot((1,8),(-2,3),'180')),'s7-izazov-1':360//90},
's7-podaci':{'s7-statistika-primena':middle([2]+[3]*3+[5]*2),'s7-polugodiste-5':m([6,12,3,6,13])-middle([6,12,3,6,13]),'s7-godisnja-5':mode([8,9,11,8,12,10]),'s7-izazov-4':F(8*14-2*11,6)},
's7-procena':{'s7-izazov-10':decimal(max(abs(df(v)**2-25) for v in ('4.9','5.1')),2)},
's7-sinteza':{'s7-zavrsnica-primena':piv(4*3**2)}
}
assert F(spec['s7-rotacija'][8])==45 and F(spec['s7-rotacija'][13])==30
for lid,values in spec.items():
 tasks={t['id']:t for t in d['bank'] if t['lesson']==lid}
 key={f'{lid}-{i}':v for i,v in enumerate(values,1)}|extra[lid]
 assert set(key)==set(tasks),(lid,set(key)^set(tasks))
 for id,value in key.items():
  task=tasks[id];a=task['answer'];assert a==str(value),(id,a,value)
  if task.get('choices'):
   assert task['choices'].count(a)==1 and len(set(task['choices']))==len(task['choices'])
 print(lid,len(tasks),'provera')
