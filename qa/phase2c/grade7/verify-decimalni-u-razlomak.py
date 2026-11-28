"""Convert terminating and repeating decimals to exact fractions."""
import json,re
from fractions import Fraction
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="decimalni-u-razlomak")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}

def number(s):
    s=s.replace("−","-").replace(",",".")
    m=re.fullmatch(r"(-?)\[\[frac:(\d+)\|(\d+)\]\]",s)
    if m:return Fraction(int(m[1]+m[2]),int(m[3]))
    if s=="0.(3)":return Fraction(3,9)
    return Fraction(s)

for i,t in tasks.items():
    m=t["math"]
    ans=t["answer"]
    if t.get("choices"):assert t["choices"].count(ans)==1 and len(set(t["choices"]))==len(t["choices"])
    if i in ("7-2c","7-2i"):
        correct=[choice for choice in t["choices"] if number(choice.split("=")[0])==number(choice.split("=")[1])]
        assert correct==[ans]
    elif i=="7-2j":
        assert number("0,06")==Fraction(6,100)!=Fraction(6,10) and ans=="Imenilac treba da bude 100."
    elif i=="7-2k":
        a,b=m.split(" __ ")
        assert number(a)<number(b) and ans=="<"
    elif "-table-" in i:
        fracs=re.findall(r"\[\[frac:\d+\|\d+\]\]",m)
        assert list(map(number,fracs))==list(map(number,["0,25","0,75",ans]))
    elif "-missing-" in i:
        a,b=m[2:].split("=")
        assert number(ans)==number(b)-number(a)
    else:assert number(m)==number(ans),i
assert len(tasks)==24
for example in lesson["examples"]:
    a,b=example.split("=")
    assert number(a)==number(b)
assert number("0,375")==Fraction(375,1000)==Fraction(3,8)
print("24 zadatka i četiri primera.")
