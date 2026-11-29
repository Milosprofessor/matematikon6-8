"""Potvrđuje pripadnost, koeficijente, smer, razmeru skale i preseke."""
import json
from fractions import Fraction as F
from pathlib import Path
data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="funkcija-ykx")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}
assert 2*3==6 and F(-12,4)==-3 and F(-1,2)<0 and all(k*0==0 for k in (-2,3))
pairs=[[(1,3),(2,6)],[(1,2),(3,6)],[(0,3),(3,0)]]
assert [i for i,p in enumerate(pairs) if all(3*x==y for x,y in p)]==[0]
assert abs(F(4))>abs(F(3,2))
answers={"o7-fg-1":"Da","o7-fg-2":str(F(-12,4)),"o7-fg-3":"Opada","o7-fg-4":"(0,0)",
 "o7-fg-5":"(1,3) i (2,6)","o7-fg-6":"y=4x","o7-fg-7":f"Treba da je y=−{abs(2*-2)}.",
 "o7-fg-8":"−4","o7-fg-9":str(F(-1,2)*(-2)),"o7-fg-10":f"A({2*F(1,2)},{3*1})","s7-godisnja-2":str(F(-12,4))}
for n in (2,3,4):
 for family,key in enumerate((-n*3,F(2*n,-2),F(2*n+2,-2)),1):
  answers[f"dop-funkcija-ykx-{family}-{n}"]=str(key)
assert set(tasks)==set(answers) and len(tasks)==20
for k,v in answers.items():
 t=tasks[k];assert t["answer"]==v,(k,t["answer"],v)
 if t.get("choices"):
  assert t["choices"].count(v)==1 and len(t["choices"])==len(set(t["choices"]))
assert tasks["o7-fg-1"]["diagram"]["point"]=={"x":3,"y":6} and "diagram" not in tasks["o7-fg-6"]
assert tasks["o7-fg-8"]["diagram"]["point"]=={"x":2,"y":-4}
print("20 zadataka i tri ciljane provere podataka crteža.")
