"""Provera stalnog količnika tačnim razlomcima i provera ulaza/izlaza."""
import json
from fractions import Fraction as F
from pathlib import Path

data = json.loads((Path(__file__).resolve().parents[2] / "phase2/g7-extracted.json").read_text())
lesson = next(row for row in data["lessons"] if row["id"] == "direktna-proporcionalnost")
tasks = {row["id"]: row for row in data["bank"] if row["lesson"] == lesson["id"]}
k = F(6, 2)
assert all(f(2) == 6 for f in (lambda x:x+4, lambda x:k*x, lambda x:8*x-10))
assert {f(5) for f in (lambda x:x+4, lambda x:k*x, lambda x:8*x-10)} == {9,15,30}
assert [x for x in ((3,-6),(-2,-4),(4,2)) if x[1] == -2*x[0]] == [(3,-6)]
assert 3*(2*7) == 2*(3*7) and len({F(3,1),F(6,2),F(8,3)}) == 2
answers = {
    "o7-dp-1":str(4*3), "o7-dp-2":"(3,−6)", "o7-dp-3":"y=5x",
    "o7-dp-4":str(k*5), "o7-dp-5":str(float(F(-20,8))).replace(".",","),
    "o7-dp-6":"Tačno", "o7-dp-7":str(F(28,-4)), "o7-dp-8":str(-3*0),
    "o7-dp-9":"Ne, količnik y/x nije isti u svim kolonama.",
    "o7-dp-10":str(F(-15,1)/F(10,-4))
}
for n in (2,3,4):
    for family,key in enumerate((F(3*(60+n),3),F(15,5)*n,F(7*n,1)/F(4*n,4)),1):
        answers[f"dop-direktna-proporcionalnost-{family}-{n}"] = str(key)
assert set(answers) == set(tasks) and len(answers) == 19
for id,key in answers.items():
    task=tasks[id]
    assert task["answer"] == key, (id,key)
    if task.get("choices"):
        assert task["choices"].count(key)==1 and len(set(task["choices"]))==len(task["choices"])
assert "direktno proporcionalne" in tasks["o7-dp-4"]["prompt"] and "y=kx" in tasks["o7-dp-5"]["prompt"]
assert 60*F(3,2)==90 and F(1800,5)*F(7,2)==1260
print("19 zadataka, primer i urađen primer.")
