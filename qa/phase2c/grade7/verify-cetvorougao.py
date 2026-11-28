"""Exact check of the two right triangles and their shared diagonal."""
import json
import re
from math import isqrt
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
tasks={t["id"]:t for t in data["bank"] if t["lesson"]=="pitagora-cetvorougao"}
lesson=next(l for l in data["lessons"] if l["id"]=="pitagora-cetvorougao")

def root(n):
    r=isqrt(n)
    assert r*r==n and r>0
    return r

keys=dict(zip((f"o7-cv-{i}" for i in range(1,8)),(
    root(8**2+15**2),"AC²=AB²+BC²",root(9**2+12**2+8**2),"Netačno",
    f"Treba AC={root(6**2+8**2)}.",6+8+24+26,"Podatak da je ∠ABC=90°")))
keys["ow-quad-opposite-0"]="AD"
for task_id,t in tasks.items():
    if "-area-" in task_id:
        ab,bc,cd=map(int,re.search(r"AB=(\d+), BC=(\d+), CD=(\d+)",t["math"]).groups())
        assert "Tačke B i D nalaze se sa suprotnih strana prave AC." in t["math"]
        assert t["diagram"]["labels"]==dict(AB=str(ab),BC=str(bc),CD=str(cd),AC="?",AD="")
        ac=root(ab*ab+bc*bc)
        assert f"AC={ac} jedinica" in t["solution"]
        keys[task_id]=(ab*bc+ac*cd)//2
    if "-reverse-" in task_id:
        ad,ac=map(int,re.search(r"AD=(\d+) cm, AC=(\d+) cm",t["math"]).groups())
        keys[task_id]=root(ad*ad-ac*ac)
assert len(keys)==20 and keys.keys()==tasks.keys()
for task_id,v in keys.items():
    t=tasks[task_id]
    assert str(v)==t["answer"],task_id
    if t.get("choices"):assert len(set(t["choices"]))==len(t["choices"]) and str(v) in t["choices"]
for s,v in zip(lesson["examples"]+[" ".join(lesson["solved"]["steps"])],
               [root(36+64),root(25+144),root(81+144+64),root(36+64+576)],strict=True):
    assert f"={v} cm." in s
print("20 zadataka i četiri primera.")
