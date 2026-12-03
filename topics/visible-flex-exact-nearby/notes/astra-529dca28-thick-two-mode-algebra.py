"""Exact Gram/forcing and power-law node algebra for the thick two-mode waist."""
import sympy as S
r,F,V,W,W1,W2,p=S.symbols('r F V W W1 W2 p', nonzero=True)
V1=W1*(4*F/r-V)/W
def D(z):
    return S.diff(z,r)+V*S.diff(z,F)+V1*S.diff(z,V)+W1*S.diff(z,W)+W2*S.diff(z,W1)
U=W*(r*V-4*F)/3
assert S.simplify(D(U)+W*V)==0
Up=-W*V
P=-S.Rational(3,16)*Up**2-V**2/4
B=S.Rational(9,16)*U**2+F**2
J=-S.Rational(15,8)*U*Up-2*F*V-2*B/r
R=16*P+r*D(P)-D(J)
expected=-2*(1+W**2)*(F/r-V)**2+W1*(10*F**2*W/r+8*F**2/(r*W)-4*F*V*W-4*F*V/W+r*V**2/(2*W))
assert S.simplify(R-expected)==0
for sign in (-1,1):
    assert S.simplify(R.subs({W1:W/r,V:sign*2*F/r}))==0
assert S.simplify(R.subs(W1,0)+2*(1+W**2)*(F/r-V)**2)==0
h=(1-p)/2
om2=-4*p-h*h
b=-3*p-1
c=2*p*(p-7)
As=-2*(1-h)**2+p*(8-4*h+h*h/2)
Ac=(-2+p/2)*om2
Asc=4*(1-h)+p*(-4+h)
G=(As+Ac)/(2*c)+((c-4*om2)*(Ac-As)/2-b*om2*Asc)/((c-4*om2)**2+4*om2*b*b)
target=-(p*p+14*p+1)*(11*p*p-154*p-37)/(16*(p-7)*(33*p*p+22*p+5))
assert S.factor(G-target)==0
assert target.subs(p,-S.Rational(3,10)) < -S.Rational(19,100)
assert target.subs(p,-S.Rational(9,50)) > S.Rational(5,100)
k=(1-p)**2/(-4*p)
assert S.simplify(S.diff(k,p)-(1/p**2-1)/4)==0
assert S.Rational(5)*S.Rational(11,10)**2 < 1/S.Rational(14,100)
assert 4*(S.Rational(14,10)**2+S.Rational(4,10)**2)<S.Rational(292,100)**2
print('first-order Gram: exact')
print('complete fourth forcing: exact')
print('both pure-cone fourth forcings: zero')
print('constant-slope fourth forcing: exact')
print('power-law fourth node formula: exact')
print('opposite endpoint node signs: strict')
print('phase-ratio monotonicity: exact')
print('normal-ball and diameter scalar margins: strict')
