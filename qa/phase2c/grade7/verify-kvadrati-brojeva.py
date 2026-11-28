"""Both roots, the positivity restriction and the zero case."""
import json,re
from fractions import Fraction
from math import isqrt
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="kvadrati-brojeva")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}
answers=[13**2,isqrt(196),">" if (-8)**2>7**2 else "<",17**2,isqrt(361),"x=−9 ili x=9","Ne",
         "Rezultat treba da bude [[frac:1|4]].",19**2,11]
assert (-9)**2==9**2==81 and Fraction(-1,2)**2==Fraction(1,4) and 100<11**2<144
keys={f"7-4{chr(97+i)}":str(ans) for i,ans in enumerate(answers)}
for i,t in tasks.items():
    if "-zero-" in i:
        c=int(re.search(r"\d+",t["math"])[0])
        assert c!=0
        keys[i]="0"
    if "-fraction-" in i:
        n=int(re.search(r"frac:1\|(\d+)",t["math"])[1])
        k=isqrt(n)
        assert Fraction(-1,k)**2==Fraction(1,n)==Fraction(1,k)**2
        keys[i]=f"x=−[[frac:1|{k}]] ili x=[[frac:1|{k}]]"
assert set(keys)==set(tasks) and len(tasks)==22
for i,v in keys.items():
    t=tasks[i]
    assert t["answer"]==v,i
    if t.get("choices"):assert t["choices"].count(v)==1 and len(set(t["choices"]))==len(t["choices"])
assert [12**2,15**2,18**2]==[144,225,324] and Fraction("-0.4")**2==Fraction("0.16") and (-7)**2==7**2==49
print("22 zadatka i pet primera.")
