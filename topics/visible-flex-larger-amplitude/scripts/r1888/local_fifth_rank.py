"""Directed local controllability test for the two marked end total curvatures at the actual balanced waist."""
import os,json
from math import factorial
from fractions import Fraction as F
from pathlib import Path
from flint import arb,acb,ctx
from sympy import Matrix
import actual_endpoints as endpoint
import directed_geometry as g
ctx.prec=175
N=14
ORDER=9
JOBS=(4,5,6,7,8,9)
def coeff(a,k):return a[k] if 0<=k<len(a) else F(0)
def lin(*terms):
    return [sum(c*coeff(a,i) for c,a in terms) for i in range(N)]
def mul(a,b):return [sum(coeff(a,j)*coeff(b,i-j) for j in range(i+1)) for i in range(N)]
def dp(a):return [(i+1)*coeff(a,i+1) for i in range(N)]
def integ(a,c=0):return [F(c)]+[coeff(a,i)/(i+1) for i in range(N-1)]
one=[F(1)];zero=[]
th=[F(0)]
for k in range(N-1):th.append(((1 if k==0 else 0)-mul(th,th)[k])/(k+1))
P=zero
for f in g.phi[::-1]:P=lin((1,mul(P,th)),(g.Bf*f,one))
w=[F(0)]
for k in range(N-1):w.append((F(3,4)*mul(P,P)[k]+mul(w,P)[k]-mul(w,w)[k])/(k+1))
u=lin((1,w),(F(-1,2),P));r=[F(1)];h=[F(1)]
for k in range(N-1):
    r.append(-mul(u,r)[k]/(k+1));h.append(-2*mul(P,h)[k]/(k+1))
r2=mul(r,r);axial=integ(r2);rh=mul(r,h);hw=mul(h,w)
A=lin((1,P),(-2,w));B=lin((F(3,2),P),(1,w))
col=[[B,[F(1,2)],[-F(2)],zero]]
for n in range(max(JOBS)):
    a,b,c,d=col[-1]
    col.append([lin((1,dp(a)),(-1,mul(A,a))),lin((1,dp(b)),(1,a)),dp(c),lin((1,dp(d)),(-2,mul(r2,b)))])
def init(a):return Matrix([coeff(z,0) for z in a])
mat=Matrix.hstack(*[init(p) for p in col[:4]]);assert mat.det()!=0
def weights(j):
    out=[[F(0) for _ in range(ORDER)] for i in range(4)]
    for k in range(j):
        order=j-1-k
        for p in range(4):
            for v in range(order+1):out[p][v]-=factorial(order)*coeff(col[k][p],order-v)
    return out
allW=[weights(z) for z in range(10)]
def ar(x):
    x=F(x);return arb(x.numerator)/x.denominator
def cv(x):return [acb(ar(coeff(x,k))) for k in range(ORDER)]
WT=[]
for j in JOBS:
    a=mat.inv()*init(col[j])
    WT.append([[ar(allW[j][p][v]-sum(F(a[i])*allW[i][p][v] for i in range(4))) for v in range(ORDER)] for p in range(4)])
class Z:
    def __init__(self,x):self.x=x
    def __add__(self,b):return Z([u+v for u,v in zip(self.x,b.x)])
    def __sub__(self,b):return Z([u-v for u,v in zip(self.x,b.x)])
    def __neg__(self):return Z([-u for u in self.x])
    def __mul__(self,b):
        if not isinstance(b,Z):return Z([u*b for u in self.x])
        return Z([sum((self.x[i]*b.x[k-i] for i in range(k+1)),acb(0)) for k in range(ORDER)])
    def inv(self):
        a=self.x;v=1/a[0]
        if not v.is_finite():raise ValueError(('singular metric',str(a[0])))
        out=[v]
        for k in range(1,ORDER):out.append(-v*sum((out[k-i]*a[i] for i in range(1,k+1)),acb(0)))
        return Z(out)
def dot(a,b):return a[0]*b[0]+a[1]*b[1]+a[2]*b[2]
def cross(a,b):return [a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def add(a,b):return [x+y for x,y in zip(a,b)]
def v(z):return Z(cv(z))
def rows(z):return [v(z),v(dp(z)),v(dp(dp(z)))]
R,RH,Z0,HW,H=[rows(z) for z in (r,rh,axial,hw,h)]
z0=v(zero);z1=v(one);L=acb(g.L);e=acb(ar(F(83,250)));tilt=acb(ar(F(1,250)))
def point(q,d):
    c1=q.cos();s1=q.sin();c2=(2*q).cos();s2=(2*q).sin();c3=(3*q).cos();s3=(3*q).sin()
    C=[[c1,s1,c2,s2,c3,s3],[-s1,c1,-2*s2,2*c2,-3*s3,3*c3],[-c1,-s1,-4*c2,-4*s2,-9*c3,-9*s3]]
    z=z0;s=(1+tilt*tilt).sqrt();boost=(1+tilt*tilt+d*d).sqrt()
    def act(o,y):
        a=add(o,y);k=sub(o,y);xx=a[0]*boost+k[0]*d
        return [(xx+(k[2]-a[2])*tilt)*(1/s),a[1],(xx*tilt+k[2]*(tilt*tilt)+a[2])*(1/s)],[(k[0]*boost+a[0]*d)*(1/s),k[1],(xx*tilt+k[2]*(1+tilt*tilt))*(1/s)]
    def raw(i,j):
        c,sn,c2,s2,c3,s3=C[j]
        o=[R[i]*c,R[i]*sn,Z0[i]*L if j==0 else z]
        y=[RH[i]*((3*c+c3)*e/4),RH[i]*((s3-3*sn)*e/4),HW[i]*(c2*e/L)]
        return o,y
    U,MU=act(*raw(1,0));V,MV=act(*raw(0,1));XX,_=act(*raw(2,0));XQ,_=act(*raw(1,1));QQ,_=act(*raw(0,2))
    NP=cross(V,U);NM=cross(MV,MU);D=dot(NP,NP);den=D.inv()
    K=(dot(NP,XX)*dot(NP,QQ)-dot(NP,XQ)*dot(NP,XQ))*den*den
    X,Y=raw(0,0);zz=[z,z,z]
    delta=[(zz,[z,z,H[0]*(c2*e/L)]),([X[0],X[1],z],[Y[0],Y[1],z]),(zz,Y),([z,z,z1*L],zz)]
    ell=[]
    for o,y in delta:
        a,b=act(o,y);ell.append((K*(dot(NM,b)-dot(NP,a))).x)
    return [sum((ell[i][n]*row[i][n] for i in range(4) for n in range(ORDER)),acb(0)) for row in WT]
def main():
    word=int(os.environ['SECTION']);ng=640;mid=ar(F(422,100000000));half=ar(F(246,100000000));rad=ar(F(1,64));strip=ar(F(1,16));rows=[]
    if word<5:
        # Uniform quantum points of the real balancing interval. Integrating
        # each with the separate analytic strip envelope pays all angular remainders.
        d=acb(mid+half*(word-2)/2);ss=[acb(0)]*len(JOBS)
        for k in range(ng):
            out=point(acb(2*arb.pi()*k/ng),d)
            ss=[a+b for a,b in zip(ss,out)]
        vals=[a.real/ng for a in ss]
        rows=[str(a) for a in vals]
    else:
        if word==5:
            d=acb((mid-half).union(mid+half));im=strip;name='angular strip, real d'
        else:
            d=acb((mid-rad).union(mid+rad),(-rad).union(rad));im=arb(0);name='complex boost disk, real q'
        ss=[arb(0)]*len(JOBS);nc=1024
        for k in range(nc):
            q=acb((2*arb.pi()*k/nc).union(2*arb.pi()*(k+1)/nc),im);out=point(q,d)
            for j in range(len(ss)):
                v=abs(out[j]).upper()
                if not v.is_finite():raise ValueError(('infinite contour',word,k,j))
                ss[j]=max(ss[j],v)
        rows=[str(a) for a in ss]
    report=dict(word=word,orders=JOBS,angularNodes=ng,angularWidth=str(strip),boostRadius=str(rad),outputs=rows)
    print('MERIDIAN_FIFTH_DERIVATIVE',word,report,flush=True)
    Path('fifth-control.json').write_text(json.dumps(report))
if __name__=='__main__':main()
