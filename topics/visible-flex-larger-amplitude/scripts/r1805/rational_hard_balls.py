"""Exact rational checks used by the R1801 and R1805 hard-ball proofs."""
from fractions import Fraction as Q
from math import factorial
import json
from pathlib import Path
def q(x):
    return Q(str(x))
rows=[]
def gt(name,a,b=Q(0)):
    assert a>b, (name,str(a),str(b))
    rows.append(dict(name=name,lower=str(a),comparison=str(b),gap=str(a-b)))
def square(a):
    c=[Q(0)]*(2*len(a)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(a):
            c[i+j]+=x*y
    return c
def plus(a,b):
    return [(a[i] if i<len(a) else Q(0))+(b[i] if i<len(b) else Q(0))
            for i in range(max(len(a),len(b)))]
rtlo=q('1.414213')
rthi=q('1.414214')
piup=Q(355,113)
gt('sqrt2 lower',Q(2),rtlo**2)
gt('sqrt2 upper',rthi**2,Q(2))
gt('disk joint constant',q('1.54'),
   Q(36,25)+2*Q(2,9)*q('.038')*Q(36,25)+Q(2,27))
gt('disk horizontal unit-center radius',(q('1.473')-Q(6,5))**2,Q(2,27))
gt('normal vertical component',Q(25,27),q('.962')**2)
gt('inverse Q bound',q('1.021')**2*Q(24,25),Q(1))
gt('smallest A',Q(8,9),q('.942')**2)
gt('negative-axis center coefficient',q('.883'),1-q('.942')/8)
gt('negative-axis positivity',q('.227')**2,Q(2,9)**2/Q(24,25))
gt('global cS',q('1.111'),piup/(2*rtlo)+q('.0001'))
gt('turn P0',Q(654,100)-2*q('1.111'),q('3.053')*rthi)
x=q('1.0439')
cosup=sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(5))
gt('S bound at absolute k .7',q('.255'),cosup**2)
gt('moderate panel first range',q('3.27')-q('1.044')*q('.8')**2+
   2*q('.8')-q('1.043')*q('.6'),q('3.51'))
gt('moderate panel second range',q('3.27')-q('.896')*q('.51')+
   2*q('.714')-q('1.043')*q('.7'),q('3.51'))
gt('moderate panel gap',q('3.51')-q('1.473'),q('2.02'))
for i,(a,b) in enumerate([('3.07','1.115'),('2.698','1.236'),
                          ('2.477','1.3245'),('2.227','1.3645')]):
    a,b=q(a),q(b)
    gt('R1801 pair '+str(i),a*a+b*b-q('.1296')-a*a/(q('1.18')+b/2),Q(4))
for x,b in [('.9','.8'),('1.22','.95'),('1.41','.99'),('.77','.7')]:
    x=q(x)
    sup=x-x**3/6+x**5/120
    gt('sine upper at '+str(x),q(b),sup)
gt('high-panel nearest Y',q('.7')*(q('3.27')-q('.883')*q('1.2')),q('1.043'))
beta,d=q('.883'),q('.1735')
gt('high-panel decreasing in eta',beta*(q('2.227')-q('1.2')*beta),
   2*d*q('1.2')*(q('1.5819')+q('1.44')*d))
gt('coefficient of h in S estimate',q('2.2226'),
   piup/rtlo+q('.0001')*rthi+q('.001'))
gt('positive high-panel L at endpoint',
   q('1.83174')-q('2.2226')*q('.715')-Q(3,17)*q('.715')**2)
c=plus(square([q('1.1674'),Q(2),-q('.5895')]),
       square([q('1.83174'),-q('2.2226'),-Q(3,17)]))
for j,b in enumerate(['4.718','-3.475','6.917','-1.574','0']):
    gt('high-panel polynomial coefficient '+str(j),c[j],q(b))
gt('high-panel reduced quadratic',q('6.917')-q('1.574')*q('.715'),q('5.79'))
gt('high-panel minimum',q('4.718')-q('3.475')**2/(4*q('5.79')),q('4.19'))
gt('low-panel radial slope',Q(2)-q('1.111')*q('.715'),q('1.2'))
gt('low-panel minimum',Q(4)+q('.568516')-q('.0208')*q('.715'),q('4.55'))
gt('turn large-h projection',q('1.58')+q('.4')*rtlo,q('2.14'))
gt('turn c bound',q('.738')**2*(Q(2)-q('.4')**2),Q(1))
gt('height coefficient',q('2.156'),q('1.571')/rtlo+q('1.044'))
gt('turn D coefficient',q('3.244'),q('.738')*q('1.473')+q('2.156'))
gt('turn endpoint vertical separation',
   q('1.5819')-q('3.244')*q('.4')-q('.4')**2)
c=plus(square([q('1.58'),q('1.414')]),
       square([q('1.5819'),-q('3.244'),Q(-1)]))
for j,b in enumerate(['4.998','-5.796','9.359','0','0']):
    gt('turn polynomial coefficient '+str(j),c[j],q(b))
gt('turn quadratic minimum',q('4.998')-q('5.796')**2/(4*q('9.359')),q('4.1'))
gt('turn profile error accounted',q('4.1'),q('2.0201')**2)
gt('yaw allowance',q('2.02')-q('1.473')*q('.01'),Q(2))
for row in rows:
    print('BALL_RATIONAL',json.dumps(row,allow_nan=False))
Path('hard_ball_rationals.json').write_text(json.dumps(rows,allow_nan=False)+'\n')
