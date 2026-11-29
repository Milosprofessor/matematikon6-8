"""Check the converse without assuming a right angle."""
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="pitagora-obrat")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}

def right(lengths):
    a,b,c=sorted(lengths)
    return a>0 and a+b>c and a*a+b*b==c*c

triples=[(5,5,8),(9,40,41),(3,4,6)]
assert right((6,8,10)) and not right((1,2,3))
assert right((15,36,39)) and not right((8,15,16)) and not right((4,11,12))
assert [p for p in [(4,3),(2,3),(0,3)] if 4*p[0]==0]==[(0,3)]
answers=[f"{max(9,12,15)} cm","Da" if right((3,4,5)) else "Ne","8²+15²=17²",
         6**2+8**2-11**2,"Ne","Ugao C",isqrt(30**2+40**2),
         "Da" if right((Fraction(3,2),2,Fraction(5,2))) else "Ne","Sve pomnožiti sa 3",
         "B(0,3)",", ".join(map(str,next(t for t in triples if right(t)))),7**2+24**2,
         "Ne",isqrt(29**2-20**2)]
assert len(tasks)==len(answers)==14
for i,v in enumerate(answers,1):
    t=tasks[f"pitagora-obrat-{i}"]
    assert t["answer"]==str(v)
    if t.get("choices"):assert t["choices"].count(str(v))==1 and len(set(t["choices"]))==len(t["choices"])
assert not right((5,6,8)) and 5+6>8 and "61≠64" in lesson["examples"][0]
assert right((7,24,25)) and "625" in " ".join(lesson["solved"]["steps"])
print("14 zadataka i dva primera.")
