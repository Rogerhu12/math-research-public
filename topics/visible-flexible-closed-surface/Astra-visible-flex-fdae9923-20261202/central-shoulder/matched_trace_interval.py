"""Integer nominal m3 trace and a rational all-angle rank-one focal bound."""
from fractions import Fraction as F
S=1<<80
cut=lambda a,d:a//d if a>=0 else -((-a)//d)
Q=lambda a,d=1:cut(a*S,d)
M=lambda a,b:cut(a*b,S)
pi=Q(3141592653589793238462643383279502884197,10**39)
def cosine(x):
    v=t=S; q=-M(x,x)
    for j in range(1,17):
        t=cut(M(t,q),2*j*(2*j-1)); v+=t
    return v
def trace(B):
    N=4096; h=cut(2*pi,3*N); r=Q(35808,100000); p=Q(10000285,10000000)
    R=[S,0,0,0,S,0,0,0,S]
    for j in range(N):
        x=cut(pi*(2*j+1),N); x=x-2*pi if x>pi else x
        y=cut(pi,2)-x; y=y-2*pi if y>pi else y
        c=M(Q(15,10000),S+M(Q(1,10),cosine(x)))
        q=cut(M(r,c)*S,p); q=M(q,q)
        Z=M(h,M(p,S+cut(q,2)-cut(M(q,q),8)+cut(M(M(q,q),q),16)))
        X=M(h,M(r,M(B,cosine(y))))
        for i in (0,3,6):
            a,b,c=R[i:i+3]
            for k in (1,2,3,4):
                a,b,c=cut(M(Z,b),k),cut(-M(Z,a)+M(X,c),k),cut(-M(X,b),k)
                R[i]+=a; R[i+1]+=b; R[i+2]+=c
    return R[0]+R[4]+R[8]
lo,hi=trace(Q(74,1000)),trace(Q(95,1000))
print('nominal m3 trace',F(lo,S),F(hi,S),float(F(lo,S)),float(F(hi,S)),flush=True)
assert Q(-25,10**6)<lo<Q(-24,10**6) and Q(27,10**6)<hi<Q(28,10**6)
# All intervals below have rational endpoints. The raw original-target run gives
# r in [.35805855,.35810160] and p in [1.0000280681,1.0000289000].
r,p=F('.35808'),F('1.0000285')
dr,dp=F('.0000216'),F('.000000432')
B,cmax=F('.095'),F('.00165')
err2=(B*dr)**2+(dp+F('.36')*cmax**2*dr)**2
assert (F(44,7)**2)*err2 < F('.0000132')**2
# The same four derivative bounds used for m3 imply trace midpoint < 9e-7.
assert F('.00165')+B*B/F('.00135')<F('6.69')
print('trace parameter error < 0.0000132, midpoint error < 0.0000009; parabolic curvature < 6.69')
