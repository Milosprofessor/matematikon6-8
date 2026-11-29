import json,re
from fractions import Fraction
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="kvadrat-racionalnog")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}
def rational(s):
    m=re.fullmatch(r"\[\[frac:(\d+)\|(\d+)\]\]",s)
    if m:return Fraction(int(m[1]),int(m[2]))
    return Fraction(s.replace(",","."))
keys=dict(zip("abcdefghij",[(-7)**2,Fraction(4,5)**2,Fraction("1.2")**2,Fraction("-1.4")**2,
                            Fraction(-5,6)**2,"+","<",Fraction(-7,10)**2,">",Fraction("1.2")**2]))
assert -3**2<(-3)**2 and Fraction("-1.5")**2>Fraction("1.4")**2
for i,t in tasks.items():
    if i.startswith("7-3"):value=keys[i[-1]]
    elif i=="t7-3":value=Fraction("-1.6")**2
    elif "-cancel-" in i:
        a,b,k=map(int,re.fullmatch(r"\(−(\d+)\)\^2−(\d+)\^2\+(\d+)",t["math"]).groups())
        value=(-a)**2-b**2+k
    else:
        a,b=map(int,re.fullmatch(r"(\d+)\^2=2·(\d+)",t["math"]).groups())
        assert a*a!=2*b
        value="Kvadrat je proizvod broja sa samim sobom."
    assert (t["answer"] if isinstance(value,str) else rational(t["answer"]))==value,i
    if t.get("choices"):assert t["choices"].count(t["answer"])==1 and len(set(t["choices"]))==len(t["choices"])
assert len(tasks)==23 and (-4)**2==16 and Fraction("0.5")**2==Fraction("0.25")
assert Fraction(2,3)**2==Fraction(4,9) and Fraction(-3,5)**2==Fraction(9,25)
print("23 zadatka i četiri primera.")
