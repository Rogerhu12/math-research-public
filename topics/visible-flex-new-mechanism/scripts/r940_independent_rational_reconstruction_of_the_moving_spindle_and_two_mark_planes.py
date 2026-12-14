"""Interval-free rational comparisons using alternating bounds at exact arguments."""
from fractions import Fraction as Q
from math import factorial
from hashlib import sha256
from pathlib import Path

def q(s):return Q(str(s))
def odd(x,n):
    return sum((-1)**j*x**(2*j+1)/factorial(2*j+1) for j in range(n+1))
def even(x,n):
    return sum((-1)**j*x**(2*j)/factorial(2*j) for j in range(n+1))

def atan(x,n):return sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(n+1))
p1,p2=q('3.14159265'),q('3.14159266')
assert p1 < 16*atan(Q(1,5),9)-4*atan(Q(1,239),8)
assert 16*atan(Q(1,5),8)-4*atan(Q(1,239),9)<p2

a=q('.74')
v=q('1.35')
h=q('2.045')
s=q('1.87')
c=q('1.015')
d=q('.23424656')
assert (a*even(v,9))**2>d**2*(1-(a*odd(v,9))**2)
assert s*odd(c,9)>p2*q('.50564436')
assert odd(h,9)-a*odd(h/a,10)>q('.61649602')
assert 2*odd(h,9)>q('1.779')
assert a*odd(p2-h/a,10)<q('.294')*even(p2-h/a,9)
assert 2*a*p1>q('4.11')
assert q('1.48')+q('.50')<2

assert (s/q('1.878'))**256+(c/q('1.019'))**256 < q('.701')
assert q('2.045') < q('1.878')+q('.170') < q('2.055')
assert (q('.48')/q('.21'))**4>27
assert q('1.878')+q('.170')/(1+27+Q(27**2,2))<q('1.88')

core=(q('1.88'),q('1.02'))
wing=(q('2.055'),q('.48'))
for (S,V),(T,W),bound in [(core,core,'.21901701'),(core,wing,'.23408011'),(wing,wing,'.23402668')]:
    assert (a*odd((S+T)/(2*a),9))**2 *even(V,9)*even(W,9)>q(bound)**2
x=q('.527732')/q('.44')
assert q('.44')*odd(x,9)>q('.41')
assert q('.527732')<2*(v-core[1])

table=[1006,1022,1050,1091,1146,1217,1310,1429,1584,1791,2075,2485,3122,4241,6696,16343]
for j,b in enumerate(table,1):
    v=354-Q(177000,b)
    assert v>0 and v*v>177**2+Q(294*j,16)**2
assert Q(588*sum(table),16000000)==q('1.749594')
assert q('1.75')**2*101<q('1.779')**2*99
print("Checked spindle, analytic boundary and projection",sha256(Path(__file__).read_bytes()).hexdigest())
