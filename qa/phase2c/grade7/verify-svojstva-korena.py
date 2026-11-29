"""Provera kvadriranjem pozitivnih vrednosti i direktnom zamenom."""
import json
import re
from fractions import Fraction
from math import isqrt
from pathlib import Path

data = json.loads((Path(__file__).resolve().parents[2] / "phase2/g7-extracted.json").read_text())
tasks = {t["id"]: t for t in data["bank"] if t["lesson"] == "svojstva-korena"}
answers = {"7-10b": str(isqrt(16*9)), "7-10e": str(isqrt(25*4)),
           "7-10h": str(abs(-9)), "7-10j": str(isqrt(12*3))}
for key, n, factor, rest in [("7-10a",50,5,2), ("7-10d",98,7,2),
                             ("7-10f",200,10,2), ("t7-9",75,5,3)]:
    assert factor**2*rest == n
    answers[key] = f"{factor}√{rest}"
assert Fraction(8,5)**2 == Fraction(64,25)
answers["7-10g"] = "[[frac:8|5]]"
for key,a,b in [("7-10c",3,4), ("t7-10",2,3)]:
    assert (a+b)**2 != a*a+b*b
    answers[key] = f"√({a*a}+{b*b})=√{a*a}+√{b*b}"
assert isqrt(9+16)==5 and 3+4==7
answers["7-10i"] = "Koren zbira se ne rastavlja; rezultat je 5."
for key,t in tasks.items():
    if "-table-" in key:
        a,b = map(int,re.match(r"a: (\d+), (\d+);",t["math"]).groups())
        assert a==isqrt(a)**2 and b==isqrt(b)**2
        answers[key]=str(2*isqrt(b))
    elif "-missing-" in key:
        total=int(t["math"].split("=")[1])
        assert total%3==0
        answers[key]=str((total//3)**2)
assert tasks.keys()==answers.keys() and len(tasks)==24
for key,t in tasks.items():
    assert t["answer"]==answers[key]
    if t.get("choices"):
        assert t["choices"].count(answers[key])==1 and len(t["choices"])==len(set(t["choices"]))
assert 2**2*7==4*7 and 6**2*5==36*5 and Fraction(5,3)**2==Fraction(25,9) and 6**2*2==72
print("24 zadatka, tri primera i urađen primer.")
