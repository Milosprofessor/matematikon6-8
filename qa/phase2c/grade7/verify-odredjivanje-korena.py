"""Egzaktna provera odgovora pomoću celobrojnih kvadrata."""
import json
import re
from fractions import Fraction
from math import isqrt
from pathlib import Path

data = json.loads((Path(__file__).resolve().parents[2] / "phase2/g7-extracted.json").read_text())
tasks = {t["id"]: t for t in data["bank"] if t["lesson"] == "odredjivanje-korena"}
answers = {
    "7-9a": str(isqrt(169)), "7-9c": "8 i 9", "7-9e": "10 i 11",
    "7-9h": "12<√155<13", "7-9i": "Imenilac treba da bude 7.", "7-9j": "0,03"
}
for n, lower in [(70, 8), (120, 10), (155, 12)]:
    assert lower**2 < n < (lower + 1)**2
for key, n, d in [("7-9b", 81, 100), ("7-9d", 121, 144), ("t7-8", 64, 121)]:
    a, b = isqrt(n), isqrt(d)
    assert a*a == n and b*b == d
    answers[key] = f"[[frac:{a}|{b}]]"
assert Fraction(6,7)**2 == Fraction(36,49) and Fraction(3,100)**2 == Fraction(9,10000)
for key, task in tasks.items():
    if "compare-" in key:
        n, b = map(int,re.findall(r"\d+",task["math"]))
        answers[key] = "<" if n < b*b else ">" if n > b*b else "="
    if "round-" in key or key in ("7-9f","7-9g"):
        n = int(re.search(r"sqrt:(\d+)",task["math"])[1])
        scale = 10 if key == "7-9g" else 100
        a = isqrt(n*scale**2)
        rounded = a + (4*n*scale**2 >= (2*a+1)**2)
        answers[key] = f"{rounded//scale},{rounded%scale:0{len(str(scale))-1}d}"
assert tasks.keys() == answers.keys() and len(tasks) == 23
for key, expected in answers.items():
    assert tasks[key]["answer"] == expected
    options = tasks[key].get("choices", [])
    if options:
        assert options.count(expected) == 1 and len(options) == len(set(options))
assert 12**2==144 and 15**2==225 and Fraction(7,8)**2==Fraction(49,64) and 5**2==25
print("23 zadatka, tri primera, urađen primer i crtež.")
