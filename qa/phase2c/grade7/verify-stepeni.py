"""Nezavisni ključ za stepenovanje i standardni zapis."""
import json
from fractions import Fraction as F
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[2]/'phase2/g7-extracted.json').read_text())
assert -(3**2)<(-3)**2 and (-4)**7<0 and -4**2<(-4)**2 and (-2)**9<0
assert (-3)**5==-243 and 3**4==81 and (-2)**4==16 and -(2**4)==-16
assert 3**5*3**2//3**4==27 and F(5**2,5**4)==F(1,25)
assert F(12**3,4**3)==27 and (-3)**2==9
assert (1+1)**2==4 and 1**2+1**2==2 and [a for a in (F(71,10),F(71),F(71,100)) if 1<=abs(a)<10]==[F(71,10)]
assert F(64,10)*F(1,1000)==F(64,10000) and F(72,10)*F(1,10**5)*10**6==72
expected={
 'pojam-stepena': [5**4,2**6,'Negativan','<','a³','Tačno','Treba pomnožiti pet dvojki.',4,'(−3)·(−3)·(−3)·(−3)',(-2)**6],
 'stepeni-ista-osnova': [3+4,7-2,F(7**4,7**4),9-4,F((-2)**5,(-2)**3),'a²·a³=a⁵','[[frac:1|27]]',2*3+5,'3⁸',3+2,2+1,10**(6-4),F(2**6+2**6,2**5),0],
 'stepen-proizvoda':[3*2,(2*5)**3,'[[frac:4|9]]',(-2*3)**3,(F(1,5)*5)**4,(-2)**3,'(a+b)²=a²+b² za sve a i b',3*4-5,F(15**3,5**3)-(-2)**4,F(2*6,3),3**3,2*4,F(-1,2)**4*4**2,'(3a)²'],
 'standardni-zapis':[4,F(28,10)*1000,'7,1·10⁴',-4,'-8,2','1,1·10⁻³',3*10**2*60,3+5+1,F(1,1000)/F(2,10**5),F(32,10)+F(8,10),'0,01',0,F(12*10**8,3*10**8),10**3]
}
assert 5**4==625 and F(3**2,3**5)==F(1,27) and 3**8>9**3
assert F(2,3)**2==F(4,9) and F(-82000,10**4)==F(-82,10) and F(99,10)*F(1,10**4)<F(11,10)*F(1,10**3)
assert F(56,10)*F(1,10**4)==F(56,10**5) and F(1,10**2)==F(1,100)
for lid, values in expected.items():
 tasks={t['id']:t for t in d['bank'] if t['lesson']==lid}
 answers={f"{'o7-ps' if lid=='pojam-stepena' else lid}-{i}":str(v) for i,v in enumerate(values,1)}
 if lid=='pojam-stepena':
  answers['o7-ps-1']='5⁴'
  for v in range(6):
   assert (v+2)**4==((v+2)**2)**2
   answers.update({f'ow-power-base-{v}':str(-v-3),f'ow-power-compare-{v}':'=',f'ow-power-both-{v}':str(-v-2)})
  answers.update({f'ot7s-{i}':str(v) for i,v in enumerate(('4⁵',3**4,'−5','Negativan','<','Treba pomnožiti šest dvojki.'),1)})
 if lid=='standardni-zapis':answers['s7-godisnja-3']=str(F(6*10**5,3*10**2))
 assert set(tasks)==set(answers),(lid,set(tasks)^set(answers))
 for k,v in answers.items():
  t=tasks[k];assert t['answer']==v,(k,t['answer'],v)
  if t.get('choices'):assert t['choices'].count(v)==1 and len(set(t['choices']))==len(t['choices'])
 print(lid,len(tasks),'provera')
