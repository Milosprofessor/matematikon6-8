"""Nezavisna provera rešenja kvadratnih jednačina bez aproksimacije."""
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path

data = json.loads((Path(__file__).resolve().parents[2] / "phase2/g7-extracted.json").read_text())
lesson = next(l for l in data["lessons"] if l["id"] == "jednacine-kvadrat")
tasks = {t["id"]: t for t in data["bank"] if t["lesson"] == lesson["id"]}

p, q, r, t = isqrt(144), Fraction(6, 10), isqrt(100//4), isqrt(9)
assert p*p == 144 and q*q == Fraction(36, 100) and 4*r*r == 100
assert 2 > 0 and 1**2 < 2 < 2**2
assert 2**2*3 == 12 and 12-5 == 7
assert t*t == 9 and all((x-2)**2 == 9 for x in (2-t, 2+t))
assert (-isqrt(49))**2 == 49
answers = {
    "o7-jkvr-1": f"−{p} i {p}", "o7-jkvr-2": "0", "o7-jkvr-3": "0",
    "o7-jkvr-4": "−0,6 i 0,6", "o7-jkvr-5": "x=−[[sqrt:2]] ili x=[[sqrt:2]]",
    "o7-jkvr-6": f"−{r} i {r}", "o7-jkvr-7": "Izostavljeno je rešenje x=−7.",
    "o7-jkvr-8": "x=−2[[sqrt:3]] ili x=2[[sqrt:3]]",
    "o7-jkvr-9": f"−{t-2} i {t+2}", "o7-jkvr-10": "−[[sqrt:3]]"
}
for n in (2, 3, 4):
    squares = ((n+6)**2, (n+2)**2, (n+1)**2)
    positive, distance, lesser = isqrt(squares[0]), 2*isqrt(squares[1]), 2-isqrt(squares[2])
    assert positive**2 == squares[0] and (distance//2)**2 == squares[1] and (lesser-2)**2 == squares[2]
    for family, expected in enumerate((positive, distance, lesser), 1):
        answers[f"dop-jednacine-kvadrat-{family}-{n}"] = str(expected)
assert set(tasks) == set(answers) and len(tasks) == 19
for task_id, expected in answers.items():
    task = tasks[task_id]
    assert task["answer"] == expected, (task_id, task["answer"], expected)
    if task.get("choices"):
        assert task["choices"].count(expected) == 1 and len(set(task["choices"])) == len(task["choices"])
assert 0**2 == 0 and all((x-1)**2 == 9 for x in (4, -2))
print("19 zadataka, primer sa nulom i urađen primer.")
