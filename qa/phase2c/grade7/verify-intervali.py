import json,re
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="intervali")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}
def contains(interval,x):
    lo,hi=map(int,interval[1:-1].replace("−","-").split(","))
    return (lo<x or x==lo and interval[0]=="[") and (x<hi or x==hi and interval[-1]=="]")

expected=["(1,6]","0","−5≤x≤5","[−4,1)","−2<x<4","(−5,2]","−3","[−2,6]","Tačno je 1≤x<5.","A∈(1,3]"]
keys={f"7-7{chr(97+i)}":v for i,v in enumerate(expected)}
keys["t7-6"]="(−6,6)"
for i,t in tasks.items():
    if "-count-" in i:keys[i]=str(sum(contains(t["math"],x) for x in range(-16,17)))
    if "-two-" in i:
        a,b=t["math"].removeprefix("x∈").split(" i x∈")
        keys[i],=[v for v in t["choices"] if all(contains(v,x/2)==(contains(a,x/2) and contains(b,x/2)) for x in range(-32,33))]
assert set(keys)==set(tasks) and len(tasks)==23
for i,v in keys.items():
    t=tasks[i]
    assert t["answer"]==v
    if t.get("choices"):assert t["choices"].count(v)==1 and len(set(t["choices"]))==len(t["choices"])
for x in [n/2 for n in range(-20,21)]:
    assert contains("[−2,6]",x)==(abs(x-2)<=4)
    assert contains("(−2,4)",x)==(abs(x-1)<3)
    assert contains("[−3,2)",x)==(-3<=x<2)
assert not contains("(1,5]",1) and contains("(1,5]",5)
print("23 zadatka i četiri primera.")
