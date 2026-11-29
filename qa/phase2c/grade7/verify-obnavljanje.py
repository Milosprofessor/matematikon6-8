"""Exact grade-seven review of signed arithmetic and fractions."""
import json,re
from fractions import Fraction
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="kratko-obnavljanje-6")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}
def fraction(n):
    return f"[[frac:{n.numerator}|{n.denominator}]]"

keys={"7r-1":-6+11,"7r-2":fraction(Fraction(2,5)+Fraction(1,5)),"7r-3":(-3)**2}
for i,t in tasks.items():
    if not i.startswith("sw-r6-"):continue
    family=i.split("-")[2]
    ns=list(map(int,re.findall(r"-?\d+",t["math"].replace("−","-"))))
    if family=="compare":
        a,b=ns
        keys[i]="<" if a<b else ">" if a>b else "="
    elif family=="absolute":keys[i]=abs(ns[0])-abs(ns[1])
    elif family=="product":keys[i]=ns[0]*ns[1]
    elif family=="error":
        a,b,wrong=ns
        assert a-b!=wrong and str(a-b).replace("-","−") in t["solution"]
        keys[i]="Oduzimanje −2 treba zameniti sabiranjem 2."
    elif family=="fraction":
        a,b,c,d=ns
        keys[i]=fraction(Fraction(a,b)-Fraction(c,d))
    elif family=="number":keys[i]=sum(ns)
    elif family=="expression":
        a,b,c,d=ns
        keys[i]=a*(b+c)+d
assert len(keys)==45 and keys.keys()==tasks.keys()
for i,v in keys.items():
    t=tasks[i]
    assert t["answer"]==str(v),i
    if t.get("choices"):assert len(set(t["choices"]))==len(t["choices"]) and str(v) in t["choices"]
assert -3+8==5 and (-2)**3==-8
assert fraction(Fraction(1,3)+Fraction(1,6)) in lesson["examples"][1]
assert fraction(Fraction(3,4)-Fraction(1,6)) in lesson["solved"]["steps"][-1]
print("45 zadataka i četiri primera.")
