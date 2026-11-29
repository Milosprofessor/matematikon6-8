"""Verify exact values and the positions of periodic decimal digits."""
import json,re
from fractions import Fraction
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="decimalni-zapis")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}

def value(s):
    s=s.strip(" =").replace(",",".")
    if s.startswith("[[frac:"):
        a,b=map(int,re.findall(r"\d+",s))
        return Fraction(a,b)
    if "(" in s:
        prefix,period=s[:-1].split("(")
        places=len(prefix.partition(".")[2])
        return Fraction(prefix+"0")+Fraction(int(period),(10**len(period)-1)*10**places)
    return Fraction(s)

for i,t in tasks.items():
    m,ans=t["math"],t["answer"]
    if t.get("choices"):assert t["choices"].count(ans)==1 and len(set(t["choices"]))==len(t["choices"])
    if i=="7-1b":assert [v for v in t["choices"] if "(" in v]==[ans]
    elif i=="7-1g":assert value(m)==Fraction(7,55) and ans=="Beskonačan periodičan"
    elif i=="7-1h":assert ans=="36"[(15-1)%2]
    elif i=="7-1i":assert value(m.split("=")[0])==value("0,4")!=value("0,25") and "0,4" in ans
    elif i=="7-1j":assert ans==max(m.split("; "),key=value)
    elif "-period-" in i:
        digits,position=re.fullmatch(r"0,\((\d+)\); mesto (\d+)",m).groups()
        assert ans==digits[(int(position)-1)%len(digits)]
    elif "-parts-" in i:assert int(ans)==100*value(m.split("=")[0])
    else:assert value(m)==value(ans),i
assert len(tasks)==23
for ex in lesson["examples"]:
    a,b=ex.split("=")
    assert value(a)==value(b)
assert Fraction(3,8)==value("0,375")
print("23 zadatka i četiri primera.")
