"""Verify exact radicands, intervals and constructibility."""
import json
import re
from math import isqrt
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="konstrukcija-iracionalnih-brojeva")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}
assert 1**2+2**2==5 and 2**2+2**2==8 and isqrt(8-1)**2!=7 and 1**2+4**2==17
keys=dict(zip((f"o7-ki-{i}" for i in range(1,8)),
              ("1 i 2",f"√{2**2+3**2}","Prenesi je šestarom na brojnu pravu.","Tačno","√8",f"Daju √{1+3**2}.","1 i 4")))
keys["ow-rootconstruct-tool-0"]="Šestarom"
for task_id,t in tasks.items():
    if "-locate-" in task_id:
        a,b=map(int,re.findall(r"\d+",t["math"]))
        n=a*a+b*b
        lo=isqrt(n)
        assert lo*lo<n<(lo+1)**2 and f"[[sqrt:{n}]]" in t["solution"]
        keys[task_id]=f"{lo} i {lo+1}"
    if "-extend-" in task_id:
        n,b=map(int,re.findall(r"\d+",t["math"]))
        keys[task_id]=f"[[sqrt:{n+b*b}]]"
assert set(keys)==set(tasks) and len(keys)==20
for i,v in keys.items():
    t=tasks[i]
    assert t["answer"]==v and t["choices"].count(v)==1 and len(set(t["choices"]))==len(t["choices"])
for text,(a,b) in zip(lesson["examples"],[(1,1),(1,2),(2,3)],strict=True):
    assert f"c=[[sqrt:{a*a+b*b}]]" in text
assert "pozitivnu polupravu" in lesson["solved"]["steps"][-1] and "[[sqrt:5]]" in lesson["solved"]["steps"][-1]
print("20 zadataka i četiri primera.")
