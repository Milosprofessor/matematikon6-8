"""Compare locations and distances without rounded float keys."""
import json,re
from fractions import Fraction
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="brojna-prava")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}
def num(s):return Fraction(s.replace("−","-").replace(",","."))
keys=dict(zip((f"7-6{chr(97+i)}" for i in range(10)),("Između 3 i 4",">","−2, 2,7, π","Između −4 i −3","<","−3 i −2","π","2,75","<","C")))
keys["t7-5"]="Između −4 i −3"
assert num("-3")<num("-2,70")<num("-2,65")<num("-2") and abs(num("-0,9"))<min(abs(num("-3,72")),abs(num("1,4")))
assert 3<num("3,1")<Fraction(314,100)<Fraction(22,7)<4
for i,t in tasks.items():
    if "-between-" in i:
        lo,hi=map(num,re.findall(r"\d+,\d+",t["math"]))
        keys[i],=[s for s in t["choices"] if lo<num(s)<hi]
    elif "-constraints-" in i:
        lo,hi,opposite=map(num,re.findall(r"−?\d+(?:,\d+)?",t["math"]))
        keys[i],=[s for s in t["choices"] if lo<num(s)<hi and -num(s)==opposite]
assert keys.keys()==tasks.keys() and len(keys)==23
for i,v in keys.items():
    t=tasks[i]
    assert t["answer"]==v,i
    if t.get("choices"):assert len(set(t["choices"]))==len(t["choices"]) and v in t["choices"]
print("23 zadatka.")
