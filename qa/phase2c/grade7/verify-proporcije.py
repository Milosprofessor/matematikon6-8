"""Egzaktne provere tri lekcije: proporcije, produžena proporcija i primene."""
import json
from fractions import Fraction as F
from pathlib import Path
d=json.loads((Path(__file__).resolve().parents[2]/'phase2/g7-extracted.json').read_text())
specs={
 'proporcije': ('pr', [F(3,5)*20,'4:6=10:15','Pogrešno su upareni proizvodi.',F(21*4,7),'5:2=15:6',
  F(6,10)*F(20,3),'a·d=b·c','a i d',F(200,4)*7,'Ne, razmera 5:0 nije definisana.']),
 'produzena-proporcija': ('pp', [f'b={2*5}, c={4*5}',F(90,2+3+4)*2,F(180,3+4+5)*5,4+5+7,'a=2x,b=3x,c=6x',
  F(180,2+3+7)*2,'Treba deliti sa 6.','a:b:c=4:6:10','a:b:c=4:6:5',F(21,4-1)*2]),
 'primena-produzene-proporcije': ('ppr', [F(240,2+3+5)*5,', '.join(str(F(96,1+3+4)*p) for p in (1,3,4)),
  F(54,8-2)*5,F(150,2+3+5)*2,F(420,3+4+5)*4,'Da',F(18,2)*(2+5+7),F(30,2+1+3),F(50,2)*F(2,2+3),
  9000*(1-F(20,100))*F(3,2+3+4)])
}
assert F(4,6)==F(10,15) and F(8,12)==F(10,15) and 8*10!=12*15 and F(5,2)==F(15,6)
assert F(4,6)==F(2,3) and F(4,5)==F(2,3)*F(6,5) and [2*x for x in (2,3,5)]==[4,6,10]
assert sum((40,60,80))==180 and [F(40,2),F(60,3),F(80,4)]==[20,20,20]
assert 5*6==2*15 and F(3,8)*20==F(15,2)
assert [F(32,8)*i for i in (1,2,5)]==[4,8,20] and F(18,3)*2==12 and F(18,3)*4==24
assert [F(180,10)*i for i in (2,3,5)]==[36,54,90] and [F(2700,9)*i for i in (2,3,4)]==[600,900,1200]
for lesson,(prefix,values) in specs.items():
 tasks={t['id']:t for t in d['bank'] if t['lesson']==lesson}
 answers={f'o7-{prefix}-{n}':str(a) for n,a in enumerate(values,1)}
 for n in (2,3,4):
  groups={'pr':(F(2*n,2)*3,F(20*10*n,100),F(4*n,2)-1),
          'pp':(F(2*n,2)*5,F(7*n,7)*2,F(4*n,4)*7),
          'ppr':(F(600*n,6),F(20*n,2)*4,F(2*n,5-3)*(3+4+5))}
  for family,value in enumerate(groups[prefix],1):
   answers[f'dop-{lesson}-{family}-{n}']=str(value)
 if prefix=='pp':answers['s7-godisnja-6']=str(F(180,2+3+7)*7)
 assert set(answers)==set(tasks),(lesson,set(answers)^set(tasks))
 for key,a in answers.items():
  t=tasks[key];assert t['answer']==a,(key,t['answer'],a)
  if t.get('choices'):assert t['choices'].count(a)==1 and len(t['choices'])==len(set(t['choices']))
 assert len(tasks)==(20 if prefix=='pp' else 19)
 print(lesson,len(tasks),'provera')
