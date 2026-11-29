"""Check decimal classifications, exact repeating decimals and the pattern rule."""
import json,re
from fractions import Fraction
from pathlib import Path

data=json.loads((Path(__file__).resolve().parents[2]/"phase2/g7-extracted.json").read_text())
lesson=next(l for l in data["lessons"] if l["id"]=="realni-brojevi")
tasks={t["id"]:t for t in data["bank"] if t["lesson"]==lesson["id"]}
values=["π","Svaki racionalan broj je realan.","0,(18)","−2,75","Broj π pripada iracionalnim brojevima.",
        "Iracionalan","0,(27)","∈ Q i ∈ R","[[frac:22|7]] je samo približna vrednost broja π.","Z⊂Q⊂R"]
keys={f"7-5{chr(97+i)}":v for i,v in enumerate(values)}
keys["t7-4"]="π"
assert Fraction(18,99)==Fraction(2,11) and Fraction("-1.25")==Fraction(-5,4)
for i,t in tasks.items():
    if "-periodic-" in i:
        digits=re.fullmatch(r"0,\((\d+)\)",t["math"])[1]
        assert Fraction(int(digits),10**len(digits)-1)*99==int(digits)
        keys[i]="Racionalan je i realan."
    if "-pattern-" in i:
        start=int(i.rsplit("-",1)[1])+1
        keys[i]="0,1"+"".join("0"*n+"1" for n in range(start,start+3))+"…"
assert len(tasks)==23 and keys.keys()==tasks.keys()
for i,v in keys.items():
    t=tasks[i]
    assert t["answer"]==v and t["choices"].count(v)==1 and len(set(t["choices"]))==len(t["choices"]),i
for text in [lesson["examples"][-1],lesson["solved"]["question"],tasks["7-5c"]["math"]]:
    assert "jednu nulu i jedinicu" in text and "tri nule i jedinicu" in text
for text in [lesson["examples"][-1]," ".join(lesson["solved"]["steps"]),tasks["7-5c"]["solution"]]:
    assert "beskonačno često" in text and "bez granice" in text
assert any("različit od nule" in rule for rule in lesson["rules"])
print("23 zadatka i četiri primera.")
