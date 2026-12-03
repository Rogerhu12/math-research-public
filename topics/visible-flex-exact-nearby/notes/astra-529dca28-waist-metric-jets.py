"""Exact independent symbolic audit of both radial metric-observation waist jets.

Requires SymPy (verified with 1.14.0). No original scientific fields are read.
"""
import sympy as S
s,x=S.symbols('s x')
d,e,f=S.symbols('d e f')
q=S.Function('q')(x);u=S.Function('u')(x)
a=1+d*s*s/2+e*s**3/6+f*s**4/24
qp,up,pp,tp=q,u,S.Integer(1),S.Integer(0)
def coeff(z,k):
    return S.expand(S.series(z,s,0,k+1).removeO()).coeff(s,k)
for k in range(3):
    w=S.diff(a,s)*pp-S.diff(tp,x)
    rhs=[(up*S.diff(qp,x)-qp*S.diff(up,x))/a-S.diff(a,s)*qp*up**2/a+S.diff(a,s)*S.diff(a,s,2)*qp**3,
         up*S.diff(up,x)/a-S.diff(a,s,2)*qp*S.diff(qp,x)-S.diff(a,s)*up*(1+up**2)/a+S.diff(a,s)*S.diff(a,s,2)*up*qp**2,
         (up**2/a-S.diff(a,s,2)*qp**2)*w,
         S.diff(pp,x)/a-2*up*w/a+S.diff(a,s)*tp/a]
    cs=[S.simplify(coeff(z,k))/(k+1) for z in rhs]
    qp+=cs[0]*s**(k+1);up+=cs[1]*s**(k+1);pp+=cs[2]*s**(k+1);tp+=cs[3]*s**(k+1)
    print('jet',k+1,flush=True)
w=S.diff(a,s)*pp-S.diff(tp,x)
A=(S.diff(pp,x)*up+S.diff(a,s)*tp*up-w*up**2)/(a*a*qp)
B=pp*(up**2/(a*qp)-S.diff(a,s,2)*qp)-tp*up/(a*qp)
C=-w*qp
E0=S.simplify(coeff(A,0)-coeff(B,1)+2*coeff(C,2))
E1=S.simplify(coeff(A,1)-2*coeff(B,2)+6*coeff(C,3))
expected0=d*(-q*S.diff(u,x)+S.diff(q,x)*u)-S.diff(u**3/q,x)
expected1=e*(-q*S.diff(u,x)+S.diff(q,x)*u)+d*(-4*q*u*S.diff(u,x,2)+2*S.diff(q,x)*u*S.diff(u,x)+3*S.diff(q,x,2)*u**2)+S.diff(-4*u**3*S.diff(u,x)/q+S.diff(q,x)*u**4/q**2,x)
r0=S.simplify(E0-expected0);r1=S.simplify(E1-expected1)
print('first_difference',r0,flush=True)
print('second_difference',r1,flush=True)
assert r0==0 and r1==0
