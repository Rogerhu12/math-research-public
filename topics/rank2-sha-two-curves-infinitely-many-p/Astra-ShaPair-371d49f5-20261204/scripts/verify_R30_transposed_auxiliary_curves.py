"""Exact arithmetic on the four C_ij and marked D_ij of R12."""
from fractions import Fraction as F
from math import gcd, isqrt, prod

def plus(P, Q, a2, a4, q):
    if P is None: return Q
    if Q is None: return P
    x, y = P
    u, v = Q
    if x == u and (y + v) % q == 0: return None
    slope = ((3*x*x+2*a2*x+a4)*pow(2*y,-1,q) if P==Q else (y-v)*pow(x-u,-1,q)) % q
    z = (slope*slope-a2-x-u) % q
    return z, (slope*(x-z)-y) % q

def residue(r,q):
    return (r.numerator * pow(r.denominator,-1,q)) % q

def isprime(n):
    return n>1 and all(n%j for j in range(2,1+isqrt(n)))

PA=[(F(56,5),F(77112,125)),(F(195,17),F(2151240,4913))]
QB=[(F(12),F(1980)),(F(30084,4201),F(-113041859683500,74140932601))]
odd_support=[[3,5,7,13,31,37,61,73,109,137],
     [3,5,7,13,19,23,37,73,109,137,157,743,997,1129,1427,2677,4201],
     [3,5,13,17,73,137,431,677,769,2027],
     [3,5,13,17,23,73,109,137,379,619,2731,4201,19273,2325289,8734883]]
curves=[]
for i,(u,P) in enumerate(PA):
    for j,(v,Q) in enumerate(QB):
        assert P**2 == (-u*u)**3 + 137**2*u*u
        assert Q**2 == (-v*v)**3 + 219**2*v*v
        r,s = 137/u**2,219/v**2
        z = r/s
        R,S = z.numerator,z.denominator
        g=gcd(R-S,R+S)
        A,B=abs(R-S)//g,(R+S)//g
        L=R/r
        X,W=L,L**2*P*Q/(u*v)**3
        assert W**2 == (X**2-R**2)*(X**2-S**2)
        U=2*(W+X**2)-R**2-S**2
        x,y=U/g**2,2*X*U/g**3
        assert y**2 == x*(x+A*A)*(x+B*B)
        bad=odd_support[2*i+j]
        support=A*B*(B*B-A*A)
        for q in [2]+bad:
            assert isprime(q) and support%q==0
            while support%q==0: support//=q
        assert support==1
        for ell in [11,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79]:
            if ell in bad or (x.denominator*y.denominator)%ell==0:
                continue
            point=(residue(x,ell),residue(y,ell))
            times8=point
            for _ in range(3):
                times8=plus(times8,times8,A*A+B*B,A*A*B*B,ell)
            if times8 is not None:
                break
        else:
            raise ValueError("No nontorsion witness found")
        neg=[q for q in bad if (A*B)%q==0 or q%4==1]
        w=(-1)**len(neg)
        curves.append((A,B,bad,(x,y)))
        if __name__=='__main__':
            print(f'C{i+1}{j+1}: A={A}, B={B}, D mod {ell}={point}, 8D={times8}, w={w:+}, N={16*prod(bad)}')

# Full two-descent on the first curve. A rational number has the displayed
# square class exactly when its quotient by the representative is a square.
def square_class_is(x, representative):
    ratio=F(x)/representative
    return (ratio>0 and isqrt(ratio.numerator)**2==ratio.numerator
            and isqrt(ratio.denominator)**2==ratio.denominator)

A,B,_,D=curves[0]
extra=(F(3033319551769,4624),F(7412857512295265485,314432))
assert D==(-44209201,-831840326016)
four=(A*B,A*B*(A+B))
for (x,y),(cx,cy) in [(D,(-1,-3)),(extra,(61*109,5*109)),
                      (four,(13*31*37*61*109,2*37*73*109))]:
    assert y*y==x*(x+A*A)*(x+B*B)
    assert square_class_is(x,cx) and square_class_is(x+A*A,cy)
# For the root T=(-A^2,0), the second Kummer symbol is f'(T).
assert square_class_is(-A*A,-1)
assert square_class_is((-A*A)*(B*B-A*A),-3*73*137)
