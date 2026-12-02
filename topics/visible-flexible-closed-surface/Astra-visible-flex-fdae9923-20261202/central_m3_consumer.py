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
    N=4096; h=cut(2*pi,3*N); r=Q(35808,100000); p=Q(10000275,10000000)
    R=[S,0,0,0,S,0,0,0,S]
    for j in range(N):
        x=cut(pi*(2*j+1),N); x=x-2*pi if x>pi else x
        y=cut(pi,2)-x; y=y-2*pi if y>pi else y
        c=M(Q(25,1000),S+M(Q(85,100),cosine(x)))
        q=cut(M(r,c)*S,p); q=M(q,q)
        Z=M(h,M(p,S+cut(q,2)-cut(M(q,q),8)+cut(M(M(q,q),q),16)))
        X=M(h,M(r,M(B,cosine(y))))
        for i in (0,3,6):
            a,b,c=R[i:i+3]
            for k in (1,2,3,4):
                a,b,c=cut(M(Z,b),k),cut(-M(Z,a)+M(X,c),k),cut(-M(X,b),k)
                R[i]+=a; R[i+1]+=b; R[i+2]+=c
    return R[0]+R[4]+R[8]
lo,hi=trace(Q(125,1000)),trace(Q(16,100))
print('nominal m3 trace',F(lo,S),F(hi,S),float(F(lo,S)),float(F(hi,S)),flush=True)
assert Q(-71,10**6)<lo<Q(-70,10**6) and Q(74,10**6)<hi<Q(75,10**6)
r,pL,pU=F('.35811'),F('1.000020'),F('1.000035')
c,e,d=F('.025'),F('.85'),F('.0963'); cmax=c*(1+e)
corLo=3*c*e*pL/(pU**2+(r*cmax)**2)
assert F('.16')-corLo<d and 3*c*e/pL<F('.125')
A=d*d-(c*e)**2; B=F(1,2)*c*e-2*c*c*e; C=F(1,2)*c-c*c-d*d
assert A>0 and B*B-4*A*C<0
print('focal .5 gap polynomial',A,B,C,'discriminant',B*B-4*A*C,flush=True)
print('nominal integer output; full target perturbation and integration remainder need their separate proof',flush=True)
