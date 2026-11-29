"""Nezavisno računanje monoma, polinoma, identiteta, činilaca i jednačina."""
import json,re
from math import gcd
from pathlib import Path
from sympy import symbols, expand, degree, solve, factor, simplify
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor

x,a,y,b,c,k=symbols('x a y b c k')
def parse(s):
 assert re.fullmatch(r"[0-9xakbyc+−*⁰¹²³⁴^() -]+",s),s
 return parse_expr(s.translate(str.maketrans({'−':'-','²':'^2','³':'^3','⁴':'^4'})),transformations=standard_transformations+(implicit_multiplication_application,convert_xor))
def poly(p):return expand(p)
def coeff(p):return poly(p).coeff(x,1)
def eq(p,q):return solve(poly(p-q), x)[0]
data=json.loads((Path(__file__).resolve().parents[2]/'phase2/g7-extracted.json').read_text())
assert poly((5*x-2*x+4*y))==3*x+4*y and (-3*2**2*(-1))*(-2*2*(-1)**3)==48
assert poly(3*x**2-2*x+4+x**2+5*x-9)==4*x**2+3*x-5
assert poly(5*a*a-a-4-(2*a*a-3*a+1))==3*a*a+2*a-5
assert poly((2*x-3)*(x*x+x-4))==2*x**3-x*x-11*x+12
assert poly((x+4)**2)==x*x+8*x+16 and poly((3*x-2)**2)==9*x*x-12*x+4 and 103*97==9991
assert poly(4*x*(2*x+3))==8*x*x+12*x and poly((3*x-4)*(3*x+4))==9*x*x-16
assert poly(2*(x-3)**2)==2*x*x-12*x+18 and solve(x*x-3*x,x)==[0,3]
assert eq(x*(x+3)-x*x,12)==4 and eq((x-2)**2,x*x+8)==-1 and eq((x+2)**2-x*x,28)==6
assert poly((x+1)**2-x*x-2*x-1)==0 and solve((x-1)*(x+1)-x*x-1,x)==[]
assert solve(x*(x+2)-x*x-2*x-7,x)==[]
spec={
's7-monomi':[-7,3+2,3*(-2)-1,'−3b²a',poly(8*x-3*x+x),poly((-2*x*x)*(3*x**3)),4*(-12)**2-4*(-12)**2,-(-3)**2+2*4,4*x+3*2*x,8-3,(-1)*(-5),-1,4*(-2)**2-3*(-2),-9,1+4+1,3*x*2*x+x*x],
's7-polinomi':[3,-2,degree(8-4*x**5+x*x,x),poly(2*x+4+3*x-1),poly(4*x-(x-6)),degree(poly(5*x**4+3-5*x**4),x),poly(6*x+8-(2*x+3)),'Stalni član',solve(k-3,k)[0],poly(x*x+5*x+1-(x*x-2*x+4)),poly(-(2*x-9)),degree(4*x*x-x+7,x),poly((7*x-3)-(2*x+5)),-(2*2**2-5*2+1),degree(poly(x**3+x*x-x**3+2),x),poly(3*x-4+2-x)],
's7-proizvod':[2*3,poly(4*(x+3)),poly(x*(x-2)),(-7)*3,poly((x+3)*(x+4)),poly((x-2)*(x-6)),coeff((2*x+3)*(x-5)),poly(-2*x*(x*x-x+3)),poly((x+3)*(x+1)-x*x),solve(coeff((x+k)*(x-2))-5,k)[0],(-1+3)*(2*(-1)-4),poly(5*(x-7)),poly((x+1)*(x-4)),solve(-4*k-28,k)[0],3*3,0],
's7-identiteti':[coeff((x+6)**2),(-7)**2,'(a−3)(a+3)',poly((x+2)**2),poly((2*x-5)**2),48*52,(24//(2*3))**2,(3+1)**2-(3**2+1),51**2-49**2,poly((x+3)**2-(x-3)**2),2,poly((x-4)**2),101**2,solve(-6*k+42,k)[0],coeff((x-9)**2),22**2-18**2],
's7-cinioci':[gcd(12,18),1,factor(x*x-25),factor(x*x+6*x+9),factor(3*x*x-12*x),factor(x*x-10*x+25),coeff((x-4)*(x+9)),'Ne',factor(2*x*x-18),87**2-13**2,7**2,factor(x*x-4),factor(x*x-14*x+49),factor(3*x*x-48),poly((6*x*x+18*x)/(6*x)).simplify(),2*6],
's7-jednacine':['Da',coeff((x+3)**2-x*x),eq(x*(x+2)-x*x,10),'Svi realni brojevi',eq((x+2)**2,x*x+20),eq((x-3)**2-x*x,21),0,eq((x+1)*(x+4),x*(x+3)+10),eq((x+3)**2-x*x,45),0,eq((x+1)**2-(x-1)**2,28),eq(x*(x-4)-x*x,12),eq((x+5)**2,x*x+55),eq(x*x-(x-2)**2,32),0,eq((x+2)*(x-3),(x-1)**2)]
}
extra={
 's7-monomi':{'s7-polugodiste-2':2+3+2,'s7-izazov-6':(-3)*(-4)},
 's7-proizvod':{'s7-polugodiste-3':poly((x-3)*(x+7)),'s7-izazov-8':solve(coeff((2*x+5)*(x-k))+9,k)[0]},
 's7-identiteti':{'s7-izazov-3':18*4}, 's7-cinioci':{'s7-polugodiste-7':factor(x*x-18*x+81)},
 's7-jednacine':{'s7-algebra-primena':eq((x+4)**2-x*(x+3),36),'s7-godisnja-4':eq((x-4)**2-x*x,40)}
}
for lid,values in spec.items():
 tasks={t['id']:t for t in data['bank'] if t['lesson']==lid}
 expected={f'{lid}-{i}':v for i,v in enumerate(values,1)}|extra.get(lid,{})
 assert tasks.keys()==expected.keys(),(lid,set(tasks)^set(expected))
 for id,v in expected.items():
  t=tasks[id];key=t['answer']
  if isinstance(v,str):
   assert key==v,(id,key,v)
  else:
   assert simplify(parse(key)-v)==0,(id,key,v)
  if t.get('choices'):
   assert t['choices'].count(key)==1 and len(set(t['choices']))==len(t['choices'])
 print(lid,len(tasks),'provera')
