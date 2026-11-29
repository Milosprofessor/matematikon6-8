import json,re
from fractions import Fraction
from math import isqrt
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="kvadratni-koren")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}
assert Fraction(7,10)**2==Fraction(49,100) and Fraction(-17,10)**2==Fraction(289,100)
assert isqrt(12)**2<12<(isqrt(12)+1)**2
vals=[isqrt(64),"√36=6","0,7",isqrt(196),"-1,7","x=−8 ili x=8","Ne",abs(-6),isqrt(144),"√25 je 5.","[[sqrt:12]]"]
keys={f"7-8{chr(97+i)}":str(v) for i,v in enumerate(vals)}
keys.update({"t7-7":str(isqrt(225)),"s7-godisnja-1":str(isqrt(196)-isqrt(36))})
for i,t in tasks.items():
    if "-table-" in i:
        n=int(re.search(r"^a: 0, \d+, (\d+);",t["math"])[1]);k=isqrt(n)
        assert k*k==n
        keys[i]=str(k)
    elif "-reverse-" in i:keys[i]=str(int(t["math"].split("=")[1])**2)
assert keys.keys()==tasks.keys() and len(keys)==25
for i,v in keys.items():
    t=tasks[i]
    assert t["answer"]==v
    if t.get("choices"):assert t["choices"].count(v)==1 and len(set(t["choices"]))==len(t["choices"])
assert isqrt(49)==7 and (-7)**2==49 and isqrt(0)==0 and Fraction(9,10)**2==Fraction(81,100) and isqrt(121)==11
print("25 zadataka i pet primera.")
